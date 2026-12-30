# Figure S6 — van Putten vs LENS vs Morgoth on the external SAI-100 expert panel (fair benchmark; expert-majority labels)

LENS = production code path (gen: scripts/54 MIL top-k; focal: scripts/66), identical to Figure 2. van Putten = best index per axis recomputed on the panel. Recording-level bootstrap 95% CIs.

| axis | method | AUROC [95% CI] | % experts under ROC |
|---|---|---|---|
| focal | best van Putten index (asym_rel_theta) | 0.834 [0.731, 0.919] | 14% |
| focal | LENS | 0.930 [0.862, 0.979] | 64% |
| focal | Morgoth | 0.976 [0.928, 1.000] | 93% |
| generalized | best van Putten index (TAR) | 0.895 [0.803, 0.966] | 43% |
| generalized | LENS | 0.908 [0.806, 0.979] | 50% |
| generalized | Morgoth | 0.951 [0.897, 0.991] | 71% |

## Margins quoted in the manuscript (LENS minus comparator, same panel and labels)

| axis | LENS − best van Putten | LENS − Morgoth gate |
|---|---|---|
| focal | +0.096 | -0.046 |
| generalized | +0.013 | -0.043 |