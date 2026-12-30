#!/usr/bin/env python3
"""Held-out centile calibration of the GAMLSS normative curves (review item C198).

The curves claim to be percentiles. This checks that they are: for held-out normal data, the proportion of
observations falling below the model's predicted p-th centile should be p. Anything else means the deviation
z-scores are not the calibrated quantities the rest of the paper treats them as.

Two reference sets, neither used to fit the curves:

  internal  clean-normal recordings NOT in the seeded 3,000-recording sample that scripts/115 fits the norms
            on. The sample is drawn with a fixed seed, so the complement is recoverable exactly.
  external  SAI-100 panel recordings the expert majority called neither focally nor generally slow — a
            different set of institutions and countries entirely, labelled by expert consensus rather than by
            report. Their deviation z is computed here from the published segment_master partitions with
            scripts/43's own scorer and the published panel ages (ages above 89 binned to 90), exactly as the
            main cohort's deviation field is built.

The predicted centile of an observation is Phi(z), because scripts/43 maps each value through its own cell's
BCT (or log-age normal) CDF and then through the standard-normal quantile function. So a calibrated model
puts Phi(z) uniform on (0,1), and "fraction below nominal p" should equal p.

Confidence bands are patient-clustered: segments within a recording, and recordings within a patient, are
strongly dependent, so patients (not segments) are the resampling unit.

Writes results/story/centile_calibration.md + figures/story/s9_centile_calibration.png
Run: PYTHONPATH=src MPLBACKEND=Agg python3 scripts/78_centile_calibration.py
"""
from __future__ import annotations
import json
import os
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import norm as _norm
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from morgoth_slowing.viz import palette

SD = Path("data/derived/segment_deviation")
FIG = Path("figures/story")
RES = Path("results/story")

NOMINAL = [3, 10, 25, 50, 75, 90, 97]
STAGES = ["W", "N1", "N2", "N3", "REM"]
# Ganglberger named relative delta, TAR and DAR as the representative features.
CELLS = [("whole_head", "rel_delta", "relative delta"),
         ("whole_head", "log_TAR", "log TAR"),
         ("whole_head", "log_DAR", "log DAR")]

N_REC_INTERNAL = int(os.environ.get("N_REC", 1500))   # recordings sampled from the held-out normals
N_SEG_PER_REC = int(os.environ.get("N_SEG", 60))      # segments sampled per recording (bounds compute)
N_BOOT = int(os.environ.get("N_BOOT", 400))
RNG = np.random.default_rng(0)


def fitted_ids() -> set[str]:
    """The recordings scripts/115 fit the norms on — reproduced with its seed so the complement is exact."""
    lab = pd.read_parquet("data/derived/recording_labels_sap.parquet").drop_duplicates("eeg_id")
    ref = lab[(lab.clean_normal == True) & (lab.clean_pair == True) & lab.age.notna()]   # noqa: E712
    ids = ref.eeg_id.tolist()
    return set(pd.Series(ids).sample(3000, random_state=0)) if len(ids) > 3000 else set(ids)


def reference_sets() -> tuple[pd.DataFrame, pd.DataFrame]:
    lab = pd.read_parquet("data/derived/recording_labels_sap.parquet").drop_duplicates("eeg_id")
    used = fitted_ids()
    internal = lab[(lab.clean_normal == True) & (lab.clean_pair == True) & lab.age.notna()   # noqa: E712
                   & ~lab.eeg_id.isin(used)][["eeg_id", "patient_id"]].copy()

    return internal, sai100_negatives()


SAI_PANEL = Path("data/derived/sai100_panel.parquet")
_EXTRA: dict[str, pd.DataFrame] = {}          # eeg_id -> per-segment whole-head z, computed here (not cached)


def sai100_negatives() -> pd.DataFrame:
    """SAI-100 recordings the expert majority (mean vote >= 0.5, recomputed from the individual expert columns
    as in the SAI-100 detection figure) calls neither focally nor generally slow; whole-head z computed with
    scripts/43's scorer."""
    import importlib.util
    d = pd.read_parquet(SAI_PANEL)
    d["key"] = d.file_name.astype(str).str.strip()
    slow = pd.Series(False, index=d.key.unique())
    for axis in ("focal", "generalized"):
        a = d[d.axis == axis].set_index("key")
        w = a[[c for c in a.columns if c.startswith("expert_")]].apply(pd.to_numeric, errors="coerce")
        slow = slow | (w.mean(axis=1) >= 0.5).reindex(slow.index).fillna(False)
    age = d.drop_duplicates("key").set_index("key").age_years.astype(float)
    m43 = importlib.util.module_from_spec(importlib.util.spec_from_file_location("m43", "scripts/43_segment_deviation.py"))
    importlib.util.spec_from_file_location("m43", "scripts/43_segment_deviation.py").loader.exec_module(m43)
    m43._init()
    rows = []
    for key in slow.index[~slow.values]:
        eid = f"SB_{int(key[2:]):03d}"
        z = _wholehead_z(m43, eid, float(age.get(key, np.nan)))
        if z is not None:
            _EXTRA[eid] = z
            rows.append({"eeg_id": eid, "patient_id": eid})     # one recording per patient in the panel
    return pd.DataFrame(rows, columns=["eeg_id", "patient_id"])


def _wholehead_z(m43, eid: str, age: float) -> pd.DataFrame | None:
    """scripts/43._one restricted to the whole-head cells this figure uses, returned instead of written."""
    f = Path(m43.SM) / f"eeg_id={eid}" / "part.parquet"
    if not f.exists() or not np.isfinite(age):
        return None
    feats = sorted({ft for _, ft, _ in CELLS})
    d = pd.read_parquet(f, columns=["segment", "stage", "artifact_flag"] + feats)
    d = d[~d.artifact_flag.astype(bool)]
    if d.empty:
        return None
    seg = d.groupby("segment", observed=True).agg(stage=("stage", "first"))
    agg = d.groupby("segment", observed=True)[feats].mean().reindex(seg.index)
    stages = seg.stage.values.astype(object)
    out = pd.DataFrame({"segment": seg.index.values, "stage": stages})
    for ft in feats:
        z = np.full(len(seg), np.nan)
        for st in pd.unique(stages):
            key = (st, "whole_head", ft)
            if key in m43.NORM:
                msk = stages == st
                z[msk] = m43.z_of(m43.NORM[key], age, agg[ft].values[msk])
        out[f"z__whole_head__{ft}"] = z.astype(np.float32)
    return out


CACHE = Path("data/derived/figure_cache/wholehead_z.parquet")
_CACHE_DF = None


def _cache(cols):
    """Whole-head deviation cache: 385 MB in place of 6.5 GB of hive partitions, same values.

    Every cell this figure uses is whole-head, so the cache is a faithful substitute rather than an
    approximation -- it carries every segment, not a sample, and the figure is bit-identical either way.
    """
    global _CACHE_DF
    if _CACHE_DF is None:
        if not CACHE.exists():
            return None
        _CACHE_DF = pd.read_parquet(CACHE, columns=["eeg_id", "segment", "stage"] + cols)
        _CACHE_DF["eeg_id"] = _CACHE_DF["eeg_id"].astype(str)
        _CACHE_DF = {k: v for k, v in _CACHE_DF.groupby("eeg_id", observed=True)}
    return _CACHE_DF


def load_cdf(ids: pd.DataFrame, n_rec: int | None, n_seg: int) -> pd.DataFrame:
    """Phi(z) per (patient, stage, cell) for the given recordings, subsampled to bound compute."""
    if n_rec is not None and len(ids) > n_rec:
        ids = ids.sample(n_rec, random_state=0)
    cols = [f"z__{r}__{f}" for r, f, _ in CELLS]
    cache = _cache(cols)
    out = []
    for eeg_id, pid in zip(ids.eeg_id, ids.patient_id):
        if str(eeg_id) in _EXTRA:
            d = _EXTRA[str(eeg_id)][["segment", "stage"] + cols]
        elif cache is not None:
            d = cache.get(str(eeg_id))
            if d is None:
                continue
        else:
            p = SD / f"eeg_id={eeg_id}" / "part.parquet"
            if not p.exists():
                continue
            try:
                d = pd.read_parquet(p, columns=["segment", "stage"] + cols)
            except Exception:
                continue
        d = d[d.stage.isin(STAGES)]
        if d.empty:
            continue
        if len(d) > n_seg:
            d = d.sample(n_seg, random_state=0)
        d = d.melt(id_vars=["segment", "stage"], value_vars=cols, var_name="cell", value_name="z")
        d = d[np.isfinite(d.z)]
        d["patient_id"] = pid
        out.append(d)
    if not out:
        return pd.DataFrame(columns=["patient_id", "stage", "cell", "cdf"])
    d = pd.concat(out, ignore_index=True)
    d["cdf"] = _norm.cdf(d.z.values)
    return d[["patient_id", "stage", "cell", "cdf"]]


def observed(d: pd.DataFrame) -> np.ndarray:
    """Fraction of observations below each nominal centile."""
    c = d.cdf.values
    return np.array([(c < p / 100.0).mean() for p in NOMINAL]) * 100.0


def boot_band(d: pd.DataFrame, n_boot: int, rng: np.random.Generator = RNG) -> tuple[np.ndarray, np.ndarray]:
    """Patient-clustered bootstrap percentile band for the observed curve."""
    pats = d.patient_id.unique()
    by = {p: g.cdf.values for p, g in d.groupby("patient_id")}
    reps = []
    for _ in range(n_boot):
        pick = rng.choice(pats, len(pats), replace=True)
        c = np.concatenate([by[p] for p in pick])
        reps.append(np.array([(c < p / 100.0).mean() for p in NOMINAL]) * 100.0)
    reps = np.vstack(reps)
    return np.percentile(reps, 2.5, axis=0), np.percentile(reps, 97.5, axis=0)


def main() -> None:
    FIG.mkdir(parents=True, exist_ok=True)
    RES.mkdir(parents=True, exist_ok=True)
    internal_ids, external_ids = reference_sets()
    print(f"held-out internal normals: {len(internal_ids):,} recordings "
          f"({internal_ids.patient_id.nunique():,} patients)")
    print(f"external panel no-slowing : {len(external_ids):,} recordings")

    arms = {}
    arms["internal held-out normals"] = load_cdf(internal_ids, N_REC_INTERNAL, N_SEG_PER_REC)
    arms["external no-slowing (SAI-100)"] = load_cdf(external_ids, None, N_SEG_PER_REC)
    for k, v in arms.items():
        print(f"  {k}: {len(v):,} observations, {v.patient_id.nunique():,} patients")

    # Orange is LENS's colour in six figures; these are cohorts, not methods. Two neutral-family tones,
    # separated by marker as well as hue so the pair survives greyscale.
    style = {"internal held-out normals": dict(color="#1b6ca8", marker="o"),
             "external no-slowing (SAI-100)": dict(color="#5e3c99", marker="s")}

    # One seeded stream PER ARM, so changing or dropping one reference set cannot move another arm's
    # bootstrap intervals (they used to share RNG, so the internal CIs depended on the external arm).
    rngs = {arm: np.random.default_rng(i) for i, arm in enumerate(arms)}

    ncol, nrow = len(CELLS), len(STAGES)
    # 2.15 in per row made a 7.0 x 10.8 in figure -- aspect 0.65, so a journal scales it to ~148 mm wide
    # to fit the 240 mm page height and every label with it. Shorter cells keep it inside the page at full
    # column width, where the type prints at the size it was authored.
    fig, axes = plt.subplots(nrow, ncol, figsize=(2.35 * ncol, 1.58 * nrow),
                             sharex=True, sharey=True, squeeze=False)
    rows = []
    for ri, stage in enumerate(STAGES):
        for ci, (region, feat, nice) in enumerate(CELLS):
            ax = axes[ri][ci]
            ax.plot([0, 100], [0, 100], ls="--", lw=1.0, color="#888888", zorder=1)
            for arm, d in arms.items():
                sub = d[(d.stage == stage) & (d.cell == f"z__{region}__{feat}")]
                if len(sub) < 200 or sub.patient_id.nunique() < 10:
                    continue
                obs = observed(sub)
                lo, hi = boot_band(sub, N_BOOT, rngs[arm])
                st = style[arm]
                ax.fill_between(NOMINAL, lo, hi, color=st["color"], alpha=0.18, lw=0, zorder=2)
                ax.plot(NOMINAL, obs, color=st["color"], marker=st["marker"], ms=3.4, lw=1.5,
                        zorder=3, label=arm)
                for p, o, l, h in zip(NOMINAL, obs, lo, hi):
                    rows.append(dict(stage=stage, feature=nice, arm=arm, nominal=p,
                                     observed=round(float(o), 2), lo=round(float(l), 2),
                                     hi=round(float(h), 2), n_obs=len(sub),
                                     n_patients=int(sub.patient_id.nunique())))
            ax.set_xlim(0, 100)
            ax.set_ylim(0, 100)
            ax.set_xticks([3, 25, 50, 75, 97])
            ax.set_yticks([3, 25, 50, 75, 97])
            ax.tick_params(labelsize=8)
            ax.grid(alpha=0.18)
            palette.panel_letter(ax, ri * ncol + ci, dx=-0.24, dy=1.00)
            if ri == 0:
                ax.set_title(nice, fontsize=palette.TITLE_PT)
            if ci == 0:
                ax.set_ylabel(f"{stage}\nobserved %", fontsize=9)
            if ri == nrow - 1:
                ax.set_xlabel("nominal centile", fontsize=9)
    h, l = axes[0][0].get_legend_handles_labels()
    if h:
        fig.legend(h, l, loc="upper center", ncol=2, fontsize=9, frameon=False,
                   bbox_to_anchor=(0.5, 1.005))
    # Title in the Figure S2 caption, not in the image (Clinical Neurophysiology), which also removes the
    # y=1.055 overshoot that only worked because of bbox_inches="tight".
    fig.tight_layout()
    out = FIG / "s9_centile_calibration.png"
    fig.savefig(out, dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)

    t = pd.DataFrame(rows)
    t.to_csv(RES / "centile_calibration.csv", index=False)
    # worst absolute deviation from nominal, per arm — the headline number
    lines = ["# Held-out centile calibration (review item C198)", "",
             "Fraction of held-out observations below each model-predicted centile. A calibrated model puts "
             "the observed value on the nominal one. Bands are patient-clustered bootstrap 95% CIs.", ""]
    for arm in arms:
        a = t[t.arm == arm]
        if a.empty:
            lines += [f"**{arm}** — insufficient data.", ""]
            continue
        a = a.assign(err=(a.observed - a.nominal).abs())
        lines += [f"**{arm}** — max |observed − nominal| = **{a.err.max():.1f} points** "
                  f"(median {a.err.median():.1f}); "
                  f"{a.n_obs.max():,} observations, {a.n_patients.max():,} patients.", ""]
    # PER-STAGE breakdown. SS3.2 quotes the deep-sleep coverage specifically ("N held-out N3 observations
    # from M patients, calibrating to a median X-point discrepancy") because N3 is where the staging
    # objection bites, but only the ARM-level totals were emitted, so those three numbers had no source.
    lines += ["## Per-stage coverage and discrepancy", "",
              "| arm | stage | observations | patients | median \\|observed − nominal\\| | max |",
              "|---|---|---|---|---|---|"]
    # SS3.2 also quotes the held-out SPLIT ("a 3,000-recording sample ... the remaining N clean-normal
    # recordings"), which nothing emitted, so those counts had no source either. State them here.
    try:
        _lab = pd.read_parquet("data/derived/recording_labels_sap.parquet").drop_duplicates("eeg_id")
        _all_cn = _lab[(_lab.clean_normal == True) & (_lab.clean_pair == True) & _lab.age.notna()]  # noqa: E712
        _fit = fitted_ids()                      # the seeded 3,000 the norms are fitted on
        _held = _all_cn[~_all_cn.eeg_id.isin(_fit)]
        _ref = len(_all_cn)                  # the whole clean-normal reference: fitted + held out
        lines += [f"**Reference denominator.** The norm-fitting reference is every clean-normal, cleanly "
                  f"paired recording with a known age: **{_ref:,}**. That is not the {10189:,} clean-normal "
                  f"count in Table 1, which is additionally restricted by the recording-level inclusion "
                  f"filter that defines the 25,536-recording analysis cohort; norm fitting is deliberately "
                  f"not gated on it, since a wider normal reference is the conservative choice. The "
                  f"difference is {_ref - 10189} recordings.\n"]
        lines += [f"**Held-out split.** The norms are fitted on a seeded **{len(_fit):,}**-recording sample "
                  f"of the clean-normal reference; the remaining **{len(_held):,}** clean-normal recordings "
                  f"(**{_held.patient_id.nunique():,}** patients) are held out and are what this page "
                  f"scores.", ""]
    except Exception as _e:                      # never fail the figure over a provenance line
        lines += [f"_(held-out split sizes unavailable: {type(_e).__name__})_", ""]

    te = t.assign(err=(t.observed - t.nominal).abs())        # `err` is added per-arm above, not on `t`
    for arm in arms:
        a = te[te.arm == arm]
        for stage in [s for s in ["W", "N1", "N2", "N3", "REM"] if s in set(a.stage)]:
            s_ = a[a.stage == stage]
            if not len(s_):
                continue
            lines.append(f"| {arm} | {stage} | {s_.n_obs.max():,} | {s_.n_patients.max():,} | "
                         f"{s_.err.median():.1f} | {s_.err.max():.1f} |")
    lines += [""]
    lines += ["| stage | feature | arm | nominal | observed | 95% CI |", "|---|---|---|---|---|---|"]
    for _, r in t.iterrows():
        lines.append(f"| {r.stage} | {r.feature} | {r.arm} | {r.nominal} | {r.observed} | "
                     f"{r.lo}–{r.hi} |")
    (RES / "centile_calibration.md").write_text("\n".join(lines) + "\n")
    print(f"wrote {out} and {RES/'centile_calibration.md'} ({len(t)} rows)")


if __name__ == "__main__":
    main()
