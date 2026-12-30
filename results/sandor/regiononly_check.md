# Honest-wrinkle check — de-confounded focal head: region-only vs finer vs combined (corrected labels)

Same de-confounded focal-specific target (scripts/66), three feature sets, on the external SAI-100 panel (expert-vote CORRECTED labels), 25/98 focal+.

| de-confounded head | SAI-100 AUROC [95% CI] / % under |
|---|---|
| region-only | 0.938 [0.88, 0.98] / 64% |
| finer per-channel | 0.898 [0.80, 0.97] / 43% |
| COMBINED (deployed) | 0.933 [0.86, 0.98] / 71% |

**Reference (SAI-100, corrected):** Morgoth gate 0.974 / 93% under; SCORE-AI 0.878 / 29% under; amount-confounded any-focal region head (scripts/55) 0.946 / 79% under.

**Read.** COMBINED has the highest experts-under on SAI-100 (71% vs 64% region-only); the finer features add high-specificity behaviour in combination. The 0.946/79% region head wins on SAI-100 only by leaning on overall slowing amount (amount-confound), not on focality. Production head = COMBINED de-confounded (scripts/66).

*Revision 2026-12-30: a second evaluation column (a panel not part of the published study) was removed from this table. The SAI-100 values are unchanged from the original run; re-running needs the full training-cohort `segment_master` (training tier), not the published results tier.*
