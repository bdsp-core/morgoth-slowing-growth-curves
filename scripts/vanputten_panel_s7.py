"""Figure S6 — the FAIR van Putten benchmark: hand-crafted qEEG indices vs LENS vs the Morgoth gate on the
external SAI-100 expert panel (expert-majority labels), for FOCAL and GENERALIZED slowing.

The report-cohort benchmark (scripts/recompute_vanputten_fullcov.py, Table S1) scores everything against NOISY
single-report labels, where every detector is label-noise-capped (~0.73). The fair three-way comparison is on
a multiply-read panel, where that ceiling is removed -- and it is what this figure shows.

LENS scoring is the SAME production code path as Figure 2 (sandor100_external_validation: generalized =
scripts/54 MIL top-k pool; focal = scripts/66 de-confounded combined head), so the LENS AUROCs here equal the
Figure 2 numbers by construction. Ground truth = the expert-vote majority recomputed from the individual expert
columns, as in Figure 2. van Putten arm = the BEST index per axis, recomputed on the panel recordings from their
segment_master partitions with the same segment-median aggregation as channel_stage_features
(fleet_analysis_adapter): generalized = strongest whole-head slowing ratio (DAR/TAR/DTR/low-freq/rel-delta);
focal = strongest interhemispheric asymmetry (|L-R|/(L+R) over the temporal + parasagittal regions, per band) --
the r-sBSI analog. The best index is selected, and oriented, on the panel itself, which favours the comparator.
Morgoth = the gate's prediction (`M_pred`) in the published SAI-100 panel table.

Writes figures/figs/vanputten_panel_s7.png + results/vanputten_panel_s7.md
Run: PYTHONPATH=src MPLBACKEND=Agg KMP_DUPLICATE_LIB_OK=TRUE python3 scripts/vanputten_panel_s7.py
"""
from __future__ import annotations
import importlib.util
from pathlib import Path
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from morgoth_slowing.viz import palette  # noqa: F401  (shared Tufte style)
from morgoth_slowing.viz.palette import OURS, MORGOTH, VANPUTTEN
from morgoth_slowing.features.recording import CH_NAMES, _AGG
from sklearn.metrics import roc_auc_score

sv = importlib.util.module_from_spec(importlib.util.spec_from_file_location("sv", "scripts/sandor100_external_validation.py"))
importlib.util.spec_from_file_location("sv", "scripts/sandor100_external_validation.py").loader.exec_module(sv)
m54 = sv.m54
shared = m54.shared

FIG = Path("figures/figs"); RES = Path("results")
GEN_RATIOS = ["DAR", "TAR", "DTR", "low_freq_rel", "rel_delta"]     # whole-head diffuse-slowing ratios
ASYM_BANDS = ["rel_delta", "rel_theta"]                             # interhemispheric asymmetry (BSI analog)
CHAN_REGION = {CH_NAMES[i]: reg for reg, ch in _AGG.items() if reg != "whole_head" for i in ch}
VP_FEATS = ["rel_delta", "rel_theta", "rel_alpha", "DAR", "TAR", "DTR", "low_freq_rel"]
_SCORES = {}


def _key(eid):
    """SB_007 -> ID007, the study pseudonym the SAI-100 panel table is keyed on."""
    return f"ID{int(str(eid).split('_')[1]):03d}"


def panel(axis):
    """(expert vote matrix, Morgoth gate score), both indexed by study pseudonym, for one axis."""
    d = sv._panel(axis)
    d["key"] = d.file_name.astype(str).str.strip()
    d = d.set_index("key")
    wide = d[[c for c in d.columns if c.startswith("expert_")]].apply(pd.to_numeric, errors="coerce")
    return wide, d["M_pred"].astype(float)


def lens_panel_scores():
    """LENS generalized + focal on SAI-100 -- sandor100_external_validation's code path, so equal to Figure 2."""
    if "lens" not in _SCORES:
        gen, foc, foc_med, amt_med = sv.train_heads()
        sc = sv.score_sandor(gen, foc, foc_med, amt_med).set_index("key")      # refuses a partial SAI-100 set
        _SCORES["lens"] = {"generalized": sc.ours_generalized, "focal": sc.ours_focal}
    return _SCORES["lens"]


def _region_stage(f):
    """One recording -> segment-median features per (region, stage), exactly as fleet_analysis_adapter.agg_one
    builds channel_stage_features for the main cohort (artifact-free segments; whole head + clinical regions)."""
    df = pd.read_parquet(f)
    df = df[df.artifact_flag == False]                                                       # noqa: E712
    if df.empty:
        return None
    for r, l in [("DAR", "log_DAR"), ("TAR", "log_TAR"), ("DTR", "log_DTR")]:
        if l in df:
            df[r] = np.exp(df[l])
    df["region_clin"] = df.channel.map(CHAN_REGION)
    parts = []
    dd = df.dropna(subset=["region_clin"])
    g = dd.groupby(["region_clin", "stage"], observed=True); m = g[VP_FEATS].median(); m["n_seg"] = g.size()
    parts.append(m.reset_index().rename(columns={"region_clin": "region"}))
    g = df.groupby("stage", observed=True); m = g[VP_FEATS].median(); m["n_seg"] = g.size()
    m = m.reset_index(); m["region"] = "whole_head"; parts.append(m)
    out = pd.concat(parts, ignore_index=True)
    out["key"] = _key(f.parent.name.split("=")[1])
    return out


def _wmean(g, col):
    w = g["n_seg"].to_numpy(float); v = g[col].to_numpy(float)
    m = np.isfinite(v) & np.isfinite(w) & (w > 0)
    return float(np.average(v[m], weights=w[m])) if m.any() else np.nan


def vanputten_panel_indices():
    """Best whole-head slowing ratio (generalized) and best interhemispheric asymmetry (focal), per recording,
    recomputed from the SAI-100 segment_master partitions."""
    sv._require_all_partitions()
    OF = pd.concat([r for f in sorted(sv.SM.glob("eeg_id=SB_*/part.parquet"))
                    if (r := _region_stage(f)) is not None], ignore_index=True)
    wh = OF[OF.region == "whole_head"]
    gen = {c: wh.groupby("key").apply(lambda g, c=c: _wmean(g, c)) for c in GEN_RATIOS}

    def region_band(region, col):
        return OF[OF.region == region].groupby("key").apply(lambda g, c=col: _wmean(g, c))
    foc = {}
    for c in ASYM_BANDS:
        Lt, Rt = region_band("L_temporal", c), region_band("R_temporal", c)
        Lp, Rp = region_band("L_parasagittal", c), region_band("R_parasagittal", c)
        at = (Lt - Rt).abs() / (Lt + Rt); ap = (Lp - Rp).abs() / (Lp + Rp)
        foc[f"asym_{c}"] = pd.concat([at, ap], axis=1).mean(axis=1)
    return gen, foc


def _oriented_auc(y, s):
    ok = np.isfinite(s) & np.isfinite(y)
    if ok.sum() < 3 or len(np.unique(y[ok])) < 2:
        return np.nan, s
    a = roc_auc_score(y[ok], s[ok])
    return (a, s) if a >= 0.5 else (1 - a, -s)          # auto-orient: larger index -> more abnormal


def best_index(cands: dict, y, idx):
    best, bs, ba = None, None, -1
    for name, ser in cands.items():
        s = ser.reindex(idx).to_numpy(float)
        a, so = _oriented_auc(y, s)
        if np.isfinite(a) and a > ba:
            best, bs, ba = name, so, a
    return best, bs, ba


def main():
    FIG.mkdir(parents=True, exist_ok=True); RES.mkdir(parents=True, exist_ok=True)
    lens = lens_panel_scores()
    vp_gen, vp_foc = vanputten_panel_indices()
    vp_by_axis = {"generalized": vp_gen, "focal": vp_foc}

    # Square ROC axes need vertical room: at 2.96 in the two panels collapsed to narrow squares and the
    # legends overflowed across them. Taller canvas + two-line legend labels, as in the SAI-100 detection figure.
    fig, axes = plt.subplots(1, 2, figsize=(7.1, 3.95)); md = ["# Figure S6 — van Putten vs LENS vs Morgoth on the "
        "external SAI-100 expert panel (fair benchmark; expert-majority labels)\n",
        "LENS = production code path (gen: scripts/54 MIL top-k; focal: scripts/66), identical to Figure 2. "
        "van Putten = best index per axis recomputed on the panel. Recording-level bootstrap 95% CIs.\n",
        "| axis | method | AUROC [95% CI] | % experts under ROC |", "|---|---|---|---|"]
    for axi, (ax, axis) in enumerate(zip(axes, ["focal", "generalized"])):
        wide, morg = panel(axis)
        idx = wide.index
        y_all = (wide.mean(axis=1).to_numpy() >= 0.5).astype(int)
        vp_name, vp_s, _ = best_index(vp_by_axis[axis], y_all, idx)
        raw = {"vp": vp_s, "lens": lens[axis].reindex(idx).to_numpy(float), "morg": morg.reindex(idx).to_numpy(float)}
        # evaluate ALL methods on the SAME recordings (finite for every method + label) — a fair common denominator
        common = np.isfinite(y_all)
        for s in raw.values():
            common &= np.isfinite(s)
        y = y_all[common]
        pts = shared.expert_points(wide.loc[common])
        methods = [(f"best van Putten index ({vp_name})", raw["vp"][common], VANPUTTEN),
                   ("LENS", raw["lens"][common], OURS),
                   ("Morgoth", raw["morg"][common], MORGOTH)]
        ax.plot([0, 1], [0, 1], "--", color="#ccc", lw=1)
        for name, s, c in methods:
            cur = m54.panel_curve(None, y, s, pts, c, name)
            lo, hi = m54.boot_ci(y, s)
            short = name.split(" (")[0]
            ax.plot(cur["fpr"], cur["tpr"], color=c, lw=2.4,
                    label=f"{short}  {cur['auc']:.2f} [{lo:.2f}\u2013{hi:.2f}]\n"
                          f"{round(cur['ur']*len(pts)/100)}/{len(pts)} experts under")
            md.append(f"| {axis} | {name} | {cur['auc']:.3f} [{lo:.3f}, {hi:.3f}] | {cur['ur']:.0f}% |")
        idx = idx[common]
        for p in pts.values():
            ax.plot(p["fpr"], p["tpr"], "o", ms=5, mfc="#999", mec="k", mew=.3, alpha=.75)
        ax.plot([], [], "o", mfc="#999", mec="k", label=f"{len(pts)} experts")
        palette.style_roc(ax)                      # shared with Figures 2, 3 and S7
        palette.panel_letter(ax, axi)
        ax.set_title(f"{axis.upper()} slowing\nn={len(idx)}, {int(y.sum())} positive", fontsize=palette.TITLE_PT)
        ax.legend(frameon=False, fontsize=palette.LEGEND_PT, loc="lower right", handlelength=1.0,
                  borderaxespad=0.2, labelspacing=0.35, handletextpad=0.5)
    # Title in the Figure S6 caption, not in the image (Clinical Neurophysiology).
    fig.tight_layout()
    fig.savefig(FIG / "vanputten_panel_s7.png", dpi=300, bbox_inches="tight"); plt.close(fig)

    # The MARGINS the Discussion quotes, emitted here rather than computed by hand in the prose. Every
    # number the manuscript states has to be findable in results/ -- scripts/certify_reproducibility.py
    # check C enforces exactly that, and it is what stops a margin drifting when a model is refit.
    def _auc(axis, name_frac):
        for row in md:
            c = [x.strip() for x in row.split("|")]
            if len(c) > 4 and c[1] == axis and name_frac in c[2]:
                return float(c[3].split(" [")[0])
        return float("nan")
    md += ["", "## Margins quoted in the manuscript (LENS minus comparator, same panel and labels)", "",
           "| axis | LENS − best van Putten | LENS − Morgoth gate |", "|---|---|---|"]
    for axis in ("focal", "generalized"):
        lens = _auc(axis, "LENS"); vp = _auc(axis, "van Putten"); mg = _auc(axis, "Morgoth")
        md.append(f"| {axis} | {lens - vp:+.3f} | {lens - mg:+.3f} |")
    (RES / "vanputten_panel_s7.md").write_text("\n".join(md))
    print("\n".join(md)); print("\nwrote figures/figs/vanputten_panel_s7.png + results/vanputten_panel_s7.md")


if __name__ == "__main__":
    main()
