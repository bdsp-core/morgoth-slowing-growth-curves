"""The 'honest wrinkle' check: does the DE-CONFOUNDED focal target on 6-REGION features alone (dropping the finer
per-channel features that were shown to fit the mislabelled SAI-100 focal column -- epileptiform, not slowing) beat the deployed COMBINED head against
the CORRECTED expert-vote labels? Trains region-only / finer-only / combined with the same de-confounded target
(scripts/66) and evaluates on Sandor_100 / SAI-100 (corrected expert vote), with recording-level bootstrap CIs. Informational — the production head is COMBINED (scripts/66); this quantifies the
cost/benefit of the finer features once the label bug is removed.

Run: PYTHONPATH=src MPLBACKEND=Agg KMP_DUPLICATE_LIB_OK=TRUE python3 scripts/sandor100_regiononly_check.py
"""
from __future__ import annotations
import os, importlib.util
from pathlib import Path
import numpy as np, pandas as pd

m66 = importlib.util.module_from_spec(importlib.util.spec_from_file_location("m66", "scripts/66_focal_combined.py"))
importlib.util.spec_from_file_location("m66", "scripts/66_focal_combined.py").loader.exec_module(m66)
m55, m54, shared = m66.m55, m66.m54, m66.shared
SM, FOC_R = m66.SM, m66.FOC_R


def under_ci(y, s, wide):
    pts = shared.expert_points(wide); ok = np.isfinite(s) & np.isfinite(y)
    cur = m54.panel_curve(None, y[ok], np.asarray(s)[ok], pts, "#000", "x")
    lo, hi = m54.boot_ci(y[ok], np.asarray(s)[ok])
    return cur["auc"], lo, hi, cur["ur"]


def main():
    # ---- training cohort: de-confounded focal-specific target (identical to scripts/66) ----
    lab = pd.read_parquet("data/derived/recording_labels_sap.parquet").drop_duplicates("eeg_id")
    d = lab[(lab.clean_pair == True) & lab.age.notna()].copy()                                    # noqa: E712
    foc = d.slowing_focal.fillna(False); gen = d.slowing_gen_pathologic.fillna(False); cn = d.clean_normal.fillna(False)
    d = d[(foc | cn | (gen & ~foc)) & (~d.eeg_id.astype(str).str.startswith("MOE_"))].copy()
    d["y"] = foc[d.index].astype(int).values
    d = d[[os.path.exists(f"{SM}/eeg_id={i}") for i in d.eeg_id]]
    tr = pd.concat([d[d.y == 1].sample(min(3000, int((d.y == 1).sum())), random_state=0),
                    d[d.y == 0].sample(min(3000, int((d.y == 0).sum())), random_state=0)])
    print(f"training {len(tr)} report recordings (de-confounded focal-specific target)", flush=True)
    Rtr = m66.combined(list(zip(tr.eeg_id, tr.age))).join(tr.set_index("eeg_id").y).dropna(subset=["y"])
    REG = [c for c in FOC_R if c in Rtr.columns]; FIN = [c for c in Rtr.columns if c not in REG + ["y"]]
    ALL = REG + FIN

    # ---- Sandor_100 (external) with CORRECTED 14-expert-vote labels ----
    SB_DIR = Path(m66._resolve_sandor_dir()); MR = SB_DIR / "Morgoth_results"
    demo = pd.read_excel(SB_DIR / "validation_study_excel_export.xlsx", sheet_name="Demographics")
    sage = {str(r[demo.columns[0]]).strip(): float(r["age_years"]) for _, r in demo.iterrows()}
    sbn = lambda nm: int(nm.split("=")[1].split("_")[1])
    sb = [(o.name.split("=")[1], sage.get(f"ID{sbn(o.name):03d}", np.nan)) for o in sorted(Path(SM).glob("eeg_id=SB_*"))]
    Rsb = m66.combined(sb); Rsb["key"] = [f"ID{int(i.split('_')[1]):03d}" for i in Rsb.index]
    ff = pd.read_excel(MR / "FocalSlowingOutput_Morgoth_ScoreAI_experts.xlsx"); ff["key"] = ff.file_name.astype(str).str.strip()
    Rsb = Rsb.merge(ff, on="key")
    wsb = Rsb.set_index("key")[[c for c in ff.columns if c.startswith("expert_")]].apply(pd.to_numeric, errors="coerce")
    ysb = (wsb.mean(axis=1).values >= 0.5).astype(int)                                            # CORRECTED label

    print(f"\nSandor(corrected): {int(ysb.sum())}/{len(ysb)} focal+\n")
    md = ["# Honest-wrinkle check — de-confounded focal head: region-only vs finer vs combined (corrected labels)\n",
          f"Same de-confounded focal-specific target (scripts/66), three feature sets, on the external SAI-100 "
          f"panel (expert-vote CORRECTED labels), {int(ysb.sum())}/{len(ysb)} focal+.\n",
          "| de-confounded head | SAI-100 AUROC [95% CI] / % under |", "|---|---|"]
    for name, cs in [("region-only", REG), ("finer per-channel", FIN), ("COMBINED (deployed)", ALL)]:
        med = Rtr[cs].median(); h = m54.Head().fit(Rtr[cs].fillna(med).values, Rtr.y.astype(int).values)
        aS, loS, hiS, uS = under_ci(ysb, h.score(Rsb[cs].fillna(med).values), wsb)
        print(f"{name:20} | AUROC {aS:.3f} [{loS:.2f},{hiS:.2f}]  {uS:2.0f}% under")
        md.append(f"| {name} | {aS:.3f} [{loS:.2f}, {hiS:.2f}] / {uS:.0f}% |")
    out = Path("results/sandor"); out.mkdir(parents=True, exist_ok=True)
    (out / "regiononly_check.md").write_text("\n".join(md))
    print("wrote results/sandor/regiononly_check.md")


if __name__ == "__main__":
    main()
