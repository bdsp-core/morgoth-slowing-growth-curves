"""Definitions shared by the LENS detector and the external-panel scripts (53, 54, 55, 64, 66, sandor100_*,
vanputten_panel_s7, recompute_human_ceiling_v6): the deviation features, the six localization regions, the
stage-matched norm grids, and the per-expert operating-point helpers used to place each reader on a model's
ROC / PR curve. Import with importlib (the scripts directory is not a package), e.g.
    shared = importlib.util.module_from_spec(importlib.util.spec_from_file_location("shared", "scripts/lens_shared.py"))
"""
from __future__ import annotations
import importlib.util, json, os
import numpy as np

m43 = importlib.util.module_from_spec(importlib.util.spec_from_file_location("m43", "scripts/43_segment_deviation.py"))
importlib.util.spec_from_file_location("m43", "scripts/43_segment_deviation.py").loader.exec_module(m43)

SM = "data/derived/segment_master"
FEATS = ["log_delta", "log_theta", "rel_delta", "log_DAR", "log_TAR", "rel_alpha"]
FOC_F = ["log_delta", "rel_delta", "log_TAR"]                         # focal-slowing indicators
LOC_REGIONS = ["anterior", "posterior", "L_temporal", "R_temporal", "L_parasagittal", "R_parasagittal"]
LOBES = m43.LOBES; ANT = m43.ANT; POS = m43.POS
REG_CH = {"anterior": ANT, "posterior": POS, **LOBES}
PAIRS = [("L_temporal", "R_temporal"), ("L_parasagittal", "R_parasagittal")]
STAGESET = os.environ.get("STAGESET", "W,N1,N2,N3,REM").split(",")
NORM = {tuple(k.split("|")): tuple(np.array(a) if i < 5 else a for i, a in enumerate(v))
        for k, v in json.load(open("data/derived/grid_norm.json")).items()}
ANORM = {tuple(k.split("~")): tuple(v) for k, v in json.load(open("data/derived/grid_anorm.json")).items()}


def expert_points(wide):
    """One operating point per reader: that reader's calls graded against the leave-one-out majority of the
    others. `wide` is recordings x readers (1/0/NaN)."""
    pts = {}
    for r in wide.columns:
        others = wide.drop(columns=r); me = wide[r]
        rows = me.notna() & others.notna().any(axis=1)
        if rows.sum() < 5:
            continue
        cons = (others.loc[rows].mean(axis=1) >= 0.5).astype(int); mv = me[rows].astype(int)
        tp = int(((mv == 1) & (cons == 1)).sum()); fp = int(((mv == 1) & (cons == 0)).sum())
        fn = int(((mv == 0) & (cons == 1)).sum()); tn = int(((mv == 0) & (cons == 0)).sum())
        if (tp + fn) == 0 or (fp + tn) == 0:
            continue
        pts[r] = {"fpr": fp/(fp+tn), "tpr": tp/(tp+fn), "recall": tp/(tp+fn),
                  "precision": (tp/(tp+fp)) if (tp+fp) else np.nan}
    return pts


def under_roc(fpr, tpr, pts):
    f = {r: float(np.interp(p["fpr"], fpr, tpr)) >= p["tpr"]-1e-9 for r, p in pts.items()}
    return (sum(f.values())/len(f) if f else np.nan), f


def under_pr(prec, rec, pts):
    o = np.argsort(rec); rs, ps = np.asarray(rec)[o], np.asarray(prec)[o]
    v = {r: p for r, p in pts.items() if np.isfinite(p["precision"])}
    f = {r: float(np.interp(p["recall"], rs, ps)) >= p["precision"]-1e-9 for r, p in v.items()}
    return (sum(f.values())/len(f) if f else np.nan), f
