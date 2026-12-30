#!/usr/bin/env python3
"""Human ceiling for slowing on the external SAI-100 panel (Table S2).

SAI-100 is 100 routine scalp EEGs from the SCORE-AI validation study, each read by 11 electroencephalographers
from a pool of 14 (adult and paediatric recordings were read by the readers qualified for them). The published,
de-identified panel table (data/derived/sai100_panel.parquet) carries every reader's call for focal and
generalized non-epileptiform abnormality (slowing), plus the SCORE-AI and Morgoth-gate predictions.

Reports:
  * the ceiling -- between-rater Fleiss kappa per axis (a property of the readers; our pipeline cannot move it).
    Fleiss kappa needs the same number of readers per recording, which holds here (11 per EEG), though the
    readers themselves differ between adult and paediatric recordings, as Fleiss allows;
  * the average reader's balanced accuracy against the leave-one-out majority of the other readers;
  * each score (LENS, SCORE-AI, the Morgoth gate) against the panel: AUROC against the expert majority and
    Spearman rho against the PROPORTION of readers who called slowing (conspicuity to trained readers).

Ground truth = the expert-vote majority recomputed from the individual expert columns (mean vote >= 0.5), as in
the SAI-100 detection figure (sandor100_external_validation). LENS = that figure's production code path.
SAI-100 has one reading per reader, so test-retest self-consistency cannot be measured here.

Writes results/table5_human_ceiling.md
Run: PYTHONPATH=src MPLBACKEND=Agg KMP_DUPLICATE_LIB_OK=TRUE python3 scripts/recompute_human_ceiling_v6.py
"""
import importlib.util
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import spearmanr
from sklearn.metrics import roc_auc_score, balanced_accuracy_score

OUT = Path("results/table5_human_ceiling.md")


def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    return m


def fleiss_kappa(counts):
    """counts: (n_items, 2) yes/no counts per item. Standard Fleiss kappa."""
    n = counts.sum(axis=1)
    keep = n > 1
    counts, n = counts[keep], n[keep]
    p_i = ((counts * (counts - 1)).sum(axis=1)) / (n * (n - 1))
    P_bar = p_i.mean()
    p_j = counts.sum(axis=0) / counts.sum()
    P_e = (p_j ** 2).sum()
    return (P_bar - P_e) / (1 - P_e) if (1 - P_e) > 0 else np.nan


def votes(sv, axis):
    """Recordings x readers (1/0/NaN), indexed by study pseudonym, plus the Morgoth and SCORE-AI scores."""
    d = sv._panel(axis)
    d["key"] = d.file_name.astype(str).str.strip()
    d = d.set_index("key")
    wide = d[[c for c in d.columns if c.startswith("expert_")]].apply(pd.to_numeric, errors="coerce")
    return (wide > 0).astype(float).where(wide.notna()), d["M_pred"].astype(float), d["S_pred"].astype(float)


def average_reader(wide):
    """Mean balanced accuracy of each reader against the leave-one-out majority of the others."""
    accs = []
    for r in wide.columns:
        me = wide[r]; others = wide.drop(columns=r)
        rows = me.notna() & others.notna().any(axis=1)
        maj = (others.loc[rows].mean(axis=1) >= 0.5).astype(int); mv = me[rows].astype(int)
        if maj.nunique() < 2 or mv.nunique() < 2:
            continue
        accs.append(balanced_accuracy_score(maj, mv))
    return float(np.mean(accs)), len(accs)


def main():
    sv = _load("sv", "scripts/sandor100_external_validation.py")
    gen, foc, foc_med, amt_med = sv.train_heads()
    lens = sv.score_sandor(gen, foc, foc_med, amt_med).set_index("key")      # refuses a partial SAI-100 set

    ceil, conspic = [], []
    for axis in ("focal", "generalized"):
        wide, morg, sai = votes(sv, axis)
        n_read = wide.notna().sum(axis=1)
        yes = wide.sum(axis=1)
        k = fleiss_kappa(np.c_[yes, n_read - yes])
        frac = yes / n_read
        y = (frac >= 0.5).astype(int)
        acc, n_acc = average_reader(wide)
        ceil.append(dict(axis=axis, kappa=k, readers_per_eeg=f"{int(n_read.min())}-{int(n_read.max())}"
                         if n_read.min() != n_read.max() else str(int(n_read.min())),
                         pool=wide.shape[1], pos=int(y.sum()), n=len(y), avg_bacc=acc, n_readers_bacc=n_acc))
        for name, s in [("LENS", lens[f"ours_{axis}"].reindex(wide.index)), ("SCORE-AI", sai), ("Morgoth gate", morg)]:
            s = s.reindex(wide.index).astype(float)
            m = s.notna()
            a = roc_auc_score(y[m], s[m])
            rho, p = spearmanr(s[m], frac[m])
            conspic.append(dict(axis=axis, score=name, auroc=a, rho=rho, p=p, n=int(m.sum())))
        print(f"{axis:12s} Fleiss kappa {k:.3f} | majority-positive {int(y.sum())}/{len(y)} | "
              f"average reader balanced accuracy {acc:.3f} (n={n_acc})")

    C = pd.DataFrame(ceil); S = pd.DataFrame(conspic)
    for r in S.itertuples():
        print(f"  {r.axis:12s} {r.score:13s} AUROC {r.auroc:.3f}  Spearman rho vs reader proportion {r.rho:+.3f} (p={r.p:.1e})")

    L = ["# Table S2 — Inter-rater reliability and the human ceiling for slowing (SAI-100)", "",
         f"External panel: **{int(C.n.iloc[0])} EEGs**, each read by **{C.readers_per_eeg.iloc[0]}** of a pool of "
         f"**{int(C.pool.iloc[0])}** electroencephalographers (SCORE-AI validation set). Calls are focal and "
         "generalized non-epileptiform abnormality (slowing). Majority = mean vote >= 0.5, recomputed from the "
         "individual reader columns, as in the SAI-100 detection figure.", "",
         "## The ceiling (a property of the readers, not of our pipeline)", "",
         "| axis | Fleiss kappa | positive by expert majority | average reader balanced accuracy vs peers (LOO) |",
         "|---|---|---|---|"]
    for r in C.itertuples():
        L.append(f"| {r.axis} slowing | **{r.kappa:.3f}** | {r.pos}/{r.n} | {r.avg_bacc:.3f} ({r.n_readers_bacc} readers) |")
    L += ["", "SAI-100 has one reading per reader, so test-retest self-consistency is not measurable on this panel.", "",
          "## Scores against the panel", "",
          "AUROC against the expert majority; Spearman rho against the PROPORTION of readers who called slowing "
          "(conspicuity to trained readers). Non-circular: scored against reader votes, never report labels.", "",
          "| axis | score | AUROC vs majority | Spearman rho vs reader proportion | p | n |", "|---|---|---|---|---|---|"]
    for r in S.itertuples():
        L.append(f"| {r.axis} | {r.score} | {r.auroc:.3f} | {r.rho:+.3f} | {r.p:.1e} | {r.n} |")
    OUT.write_text("\n".join(L) + "\n")
    print(f"\nwrote {OUT}")


if __name__ == "__main__":
    main()
