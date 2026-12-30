#!/usr/bin/env python3
"""ONE Morgoth-free model, recording-level aggregation (#1b) — trained on report-train, tested on report-test.
Same single model idea as scripts/54, but instead of pooling segment SCORES (top-k mean), it uses a RICH
recording-level aggregation: each per-segment feature is aggregated over the recording as
{mean, p90, max, prevalence(z>1.5)}. A single clip (MoE) degrades gracefully (mean=p90=max=the value), so the
SAME model works segment-wise and recording-wise. Trained on report-train (patient-split).
  generalized head <- aggregated amount features
  focal head       <- aggregated localization features (peak / focality / asymmetry)
`aggregate`, `AMT0` and `FOC0` are reused by scripts/66 (the production focal head), 112 and
sandor100_external_validation (the external SAI-100 panel).
Writes results/story/s0e_recording_model.md
Run: PYTHONPATH=src MPLBACKEND=Agg python3 scripts/55_recording_model.py
"""
from __future__ import annotations
import os
import importlib.util
from pathlib import Path
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from morgoth_slowing.viz import palette
from sklearn.metrics import roc_curve, roc_auc_score, precision_recall_curve, average_precision_score

m54 = importlib.util.module_from_spec(importlib.util.spec_from_file_location("m54", "scripts/54_single_model_train_eval.py"))
importlib.util.spec_from_file_location("m54", "scripts/54_single_model_train_eval.py").loader.exec_module(m54)
shared = m54.shared; m45 = m54.m45
AMT0 = [f"amt_{ft}" for ft in m54.FEATS]
FOC0 = [f"{p}_{ft}" for ft in m54.FOC_F for p in ("peak", "foc", "asym")]
FIG = Path("figures/story"); RES = Path("results/story")
from morgoth_slowing.viz.palette import MORGOTH, OURS
C_MORG, C_OURS = MORGOTH, OURS
MOE_XL = os.environ.get("MOE_XL") or ("/private/tmp/claude-501/-Users-mwestover-GithubRepos-morgoth-slowing-growth-curves/"
          "543fcf0f-2e91-44f4-9ca9-c301964982e6/scratchpad/moe/Morgoth_test_list_MoE.xlsx")


def aggregate(S):
    """per recording: {mean,p90,max,prev} of each per-segment feature."""
    def f(g):
        d = {"age": g.age.iloc[0]}
        for c in AMT0 + FOC0:
            v = g[c].to_numpy(); v = v[np.isfinite(v)]
            if len(v):
                d[f"{c}_mean"] = v.mean(); d[f"{c}_p90"] = np.quantile(v, .9)
                d[f"{c}_max"] = v.max(); d[f"{c}_prev"] = float((v > 1.5).mean())
        return pd.Series(d)
    R = S.groupby("eeg_id").apply(f)
    meta = S.drop_duplicates("eeg_id").set_index("eeg_id")[["dataset", "split", "y_focal", "y_gen"]]
    return R.join(meta)


def moe_expert_consensus():
    """MoE Experts-sheet consensus. Loaded LAZILY: MoE was cut from the paper (see the dataset loop below),
    and its annotation workbook is not redistributable with the project, so eagerly reading it here made a
    figure the paper DOES use unreproducible for anyone without that one file."""
    if not Path(MOE_XL).exists():
        raise FileNotFoundError(
            f"MoE expert workbook not found at {MOE_XL}. It is only needed for the MoE evaluation arm, "
            "which is not part of the manuscript. Set MOE_XL to a local copy to re-enable it.")
    E = pd.read_excel(MOE_XL, sheet_name="Experts"); E["eeg_id"] = "MOE_" + E.file_name.astype(str)
    return E.set_index("eeg_id")


def main():
    FIG.mkdir(parents=True, exist_ok=True); RES.mkdir(parents=True, exist_ok=True)
    S = pd.read_parquet("data/derived/single_model_segfeats.parquet")
    R = aggregate(S)
    AMT = [f"{c}_{s}" for c in AMT0 for s in ("mean", "p90", "max", "prev")] + ["age"]
    FOC = [f"{c}_{s}" for c in FOC0 for s in ("mean", "p90", "max", "prev")] + ["age"]
    for c in AMT + FOC:
        if c not in R.columns:
            R[c] = np.nan
    tr = R[(R.dataset == "report") & (R.split == "train")]
    heads = {}
    for tag, cols, ylab in [("focal", FOC, "y_focal"), ("generalized", AMT, "y_gen")]:
        Xtr = tr[cols].fillna(tr[cols].median()); ytr = tr[ylab].astype(int)
        heads[tag] = m54.Head().fit(Xtr.values, ytr.values)
        R[f"score_{tag}"] = heads[tag].score(R[cols].fillna(tr[cols].median()).values)

    head = pd.read_parquet("data/derived/gate_eeg_level_rerun.parquet").drop_duplicates("eeg_id").set_index("eeg_id")
    E = None                                   # populated on demand; MoE is not part of the manuscript
    md = ["# ONE recording-level Morgoth-free model (aggregated features) — report-trained, tested on report-test\n",
          "Per-segment features aggregated per recording as {mean,p90,max,prev}; degrades to a single clip. "
          "Trained on report-train. MoE truth = canonical Experts-sheet consensus.\n",
          "| test set | axis | model | AUROC | AP | % under ROC | % under PR |", "|---|---|---|---|---|---|---|"]

    # report-test
    rt = R[(R.dataset == "report") & (R.split == "test")]
    for tag, ylab in [("focal", "y_focal"), ("generalized", "y_gen")]:
        y = rt[ylab].astype(int)
        md.append(f"| report-test | {tag} | ours | {roc_auc_score(y, rt[f'score_{tag}']):.3f} | "
                  f"{average_precision_score(y, rt[f'score_{tag}']):.3f} | – | – |")

    (RES / "s0e_recording_model.md").write_text("\n".join(str(x) for x in md))
    print("\n".join(str(x) for x in md)); print("\nwrote results/story/s0e_recording_model.md")


if __name__ == "__main__":
    main()
