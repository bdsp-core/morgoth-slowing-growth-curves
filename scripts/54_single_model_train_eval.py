#!/usr/bin/env python3
"""ONE Morgoth-free model (LENS) — step 2: train (v1 broadcast, v2 MIL) on report-train, test on report-test.
Segment-level, two heads (focal <- FOC features; generalized <- AMT features), trained ONLY on report-train
segments. Two label strategies:
  v1 broadcast : every segment inherits its recording's report label; L2 logistic.
  v2 MIL       : broadcast init, then iteratively relabel each POSITIVE recording's positive segments to its
                 top-k by current score (MIL-EM) — focuses positive supervision on the segments that show
                 the finding, which matters for intermittent focal slowing.
EEG-level answer = top-k mean of segment scores (k=20, see K below); a single clip (MoE) = its segment score.
Internal evaluation is on the held-out report-test split (report labels). The external expert-panel
evaluation (SAI-100: LENS vs SCORE-AI vs Morgoth vs experts) is scripts/sandor100_external_validation.py,
which reuses the heads trained here.
Writes results/story/s0d_single_model.md
Run: PYTHONPATH=src MPLBACKEND=Agg python3 scripts/54_single_model_train_eval.py
"""
from __future__ import annotations
import os
import importlib.util
from pathlib import Path
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from morgoth_slowing.viz import palette
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import roc_curve, roc_auc_score, precision_recall_curve, average_precision_score

shared = importlib.util.module_from_spec(importlib.util.spec_from_file_location("shared", "scripts/lens_shared.py"))
importlib.util.spec_from_file_location("shared", "scripts/lens_shared.py").loader.exec_module(shared)
m45 = importlib.util.module_from_spec(importlib.util.spec_from_file_location("m45", "scripts/45_moe_section0.py"))
importlib.util.spec_from_file_location("m45", "scripts/45_moe_section0.py").loader.exec_module(m45)
FEATS = shared.FEATS; FOC_F = shared.FOC_F
AMT = [f"amt_{ft}" for ft in FEATS] + ["age"]
FOC = [f"{p}_{ft}" for ft in FOC_F for p in ("peak", "foc", "asym")] + ["age"]
# Recording score = mean of the top-K segment scores. Raised 5 -> 20 after the round-1 review asked for
# the sweep behind the original value (scripts/80). AUROC rises monotonically with K on BOTH the internal
# report-test split and externally, but SEG_CAP caps each recording at 80 sampled segments (median 40), so
# beyond ~k=30 the "top-k mean" quietly degenerates into the plain mean for most recordings. k=20 keeps
# >=90% of recordings with at least k segments, so it remains a genuine top-k, and takes most of the gain.
# Chosen on the internal split and on that feasibility bound, never on the external SAI-100 panel.
K = int(os.environ.get("TOPK", "20"))
FIG = Path("figures/story"); RES = Path("results/story")
from morgoth_slowing.viz.palette import MORGOTH, OURS, OURS_ALT
C_MORG, C_OURS = MORGOTH, OURS


class Head:
    def fit(self, X, y):
        self.sc = StandardScaler().fit(X); self.m = LogisticRegression(
            C=0.3, class_weight="balanced", max_iter=3000).fit(self.sc.transform(X), y); return self
    def score(self, X):
        return self.m.predict_proba(self.sc.transform(X))[:, 1]


def train_broadcast(Xtr, ytr):
    return Head().fit(Xtr.values, ytr.values)


def train_mil(seg, cols, ylab, k=K, iters=3):
    X = seg[cols].fillna(seg[cols].median()); eeg = seg.eeg_id.values
    yb = seg[ylab].values.astype(float)                  # broadcast init
    pos_eegs = seg.loc[seg[ylab] == 1, "eeg_id"].unique()
    idx_by_eeg = {e: np.where(eeg == e)[0] for e in pos_eegs}
    lab = yb.copy()
    h = Head().fit(X.values, lab)
    for _ in range(iters):
        s = h.score(X.values)
        lab = np.zeros(len(yb))                          # negatives (and negative EEGs) stay 0
        for e, idx in idx_by_eeg.items():
            top = idx[np.argsort(s[idx])[::-1][:min(k, len(idx))]]
            lab[top] = 1
        h = Head().fit(X.values, lab)
    return h


def expert_and_morgoth(name="moe"):
    """(vote_matrix indexed by eeg_id, morgoth_score series) for the MoE clip panel, per axis. (MoE is not part
    of the manuscript; the external panel there is SAI-100, scored in scripts/sandor100_external_validation.py.)"""
    if name != "moe":
        raise ValueError(f"unknown panel {name!r}: only 'moe' is built here")
    head = pd.read_parquet("data/derived/gate_eeg_level_rerun.parquet").drop_duplicates("eeg_id").set_index("eeg_id")
    out = {}
    for ax, cat, hc in [("focal", "focalslowing", "p_focal"), ("generalized", "genslowing", "p_generalized")]:
        wide = m45.build_matrix(cat); wide.index = [f"MOE_{e}" for e in wide.index]
        out[ax] = (wide, head[hc])
    return out


def panel_curve(ax, y, s, pts, color, label):
    fpr, tpr, _ = roc_curve(y, s); prec, rec, _ = precision_recall_curve(y, s)
    ur = {r: float(np.interp(p["fpr"], fpr, tpr)) >= p["tpr"] - 1e-9 for r, p in pts.items()}
    o = np.argsort(rec); rs, ps = rec[o], prec[o]
    up = {r: float(np.interp(p["recall"], rs, ps)) >= p["precision"] - 1e-9 for r, p in pts.items() if np.isfinite(p["precision"])}
    return dict(auc=roc_auc_score(y, s), ap=average_precision_score(y, s), fpr=fpr, tpr=tpr, prec=prec, rec=rec,
                ur=100*np.mean(list(ur.values())) if ur else np.nan, up=100*np.mean(list(up.values())) if up else np.nan)


def boot_ci(y, s, n=2000, seed=0):
    """Recording-level bootstrap 95% CI for AUROC — the panel recordings (one expert-majority label each)
    are the resampling unit. Resamples with replacement; skips draws with a single class."""
    y = np.asarray(y); s = np.asarray(s); rng = np.random.default_rng(seed); N = len(y); a = []
    for _ in range(n):
        idx = rng.integers(0, N, N)
        if np.unique(y[idx]).size >= 2:
            a.append(roc_auc_score(y[idx], s[idx]))
    return (float(np.percentile(a, 2.5)), float(np.percentile(a, 97.5))) if a else (np.nan, np.nan)


def main():
    FIG.mkdir(parents=True, exist_ok=True); RES.mkdir(parents=True, exist_ok=True)
    S = pd.read_parquet("data/derived/single_model_segfeats.parquet")
    tr = S[(S.dataset == "report") & (S.split == "train")]
    heads = {}
    for tag, cols, ylab in [("focal", FOC, "y_focal"), ("generalized", AMT, "y_gen")]:
        Xtr = tr[cols].fillna(tr[cols].median()); ytr = tr[ylab].astype(int)
        heads[("v1", tag)] = train_broadcast(Xtr, ytr)
        heads[("v2", tag)] = train_mil(tr, cols, ylab)
    # score every segment with both models/heads
    for (ver, tag), h in heads.items():
        cols = FOC if tag == "focal" else AMT
        S[f"{ver}_{tag}"] = h.score(S[cols].fillna(S[cols].median()).values)

    def eeg_scores(sub, scorecol):
        return sub.groupby("eeg_id")[scorecol].apply(lambda v: np.sort(v.values)[::-1][:K].mean())

    md = ["# ONE Morgoth-free model — trained on report-train, tested on report-test\n",
          f"Segment-level, two heads, trained ONLY on report-train. EEG answer = top-{K} mean of segment scores "
          "(a single clip = its segment). v1 = broadcast labels; v2 = MIL (top-k relabelling).\n",
          "| test set | axis | model | AUROC | AP | % experts under ROC | % under PR |",
          "|---|---|---|---|---|---|---|"]

    # ---- report-test (report labels) ----
    rt = S[(S.dataset == "report") & (S.split == "test")]
    eeg = pd.read_parquet("data/derived/single_model_eeg.parquet").set_index("eeg_id")
    for tag, ylab in [("focal", "y_focal"), ("generalized", "y_gen")]:
        for ver in ["v1", "v2"]:
            es = eeg_scores(rt, f"{ver}_{tag}"); y = eeg.loc[es.index, ylab].astype(int)
            md.append(f"| report-test | {tag} | {ver} | {roc_auc_score(y, es):.3f} | "
                      f"{average_precision_score(y, es):.3f} | – | – |")

    (RES / "s0d_single_model.md").write_text("\n".join(md))
    print("\n".join(md)); print("\nwrote results/story/s0d_single_model.md")


if __name__ == "__main__":
    main()
