# Standing against the individual experts, symmetric and with uncertainty (review comment 7)

**AUROC** is against the full expert majority (primary metric), with a recording-level bootstrap 95% CI.
**Under, as published**: an expert counts as under the model's ROC when that expert's point (graded against the leave-one-out majority of the other experts) lies on or below the model's ROC graded against the FULL majority. This must reproduce the SAI-100 detection figure and Figure S6.
**Under, symmetric**: the model's ROC is re-graded, for each expert, against that expert's own leave-one-out reference on the recordings that expert read. Bootstrap 95% CI re-derives every expert point and reference inside each of 2,000 replicates. This is relative standing, not a hypothesis test against any individual expert.

**Majority rule.** Here, as in the SAI-100 detection figure and Figure S6, a recording is positive when at least half of its readers call it positive (mean vote >= 0.5), so an exact tie counts as positive.

| panel | axis | model | n (pos) | AUROC [95% CI] | experts | under, as published | under, symmetric [95% CI] |
|---|---|---|---|---|---|---|---|
| SAI-100 | focal | LENS | 100 (26) | 0.930 [0.862, 0.979] | 14 | 64% (9/14) | 71% (10/14) [43%, 93%] |
| SAI-100 | focal | Morgoth | 100 (26) | 0.976 [0.928, 1.000] | 14 | 93% (13/14) | 93% (13/14) [71%, 100%] |
| SAI-100 | focal | SCORE-AI | 100 (26) | 0.878 [0.784, 0.953] | 14 | 29% (4/14) | 36% (5/14) [21%, 79%] |
| SAI-100 | focal | van Putten (asym_rel_theta) | 100 (26) | 0.834 [0.731, 0.919] | 14 | 14% (2/14) | 21% (3/14) [7%, 57%] |
| SAI-100 | generalized | LENS | 100 (24) | 0.908 [0.806, 0.979] | 14 | 50% (7/14) | 50% (7/14) [36%, 86%] |
| SAI-100 | generalized | Morgoth | 100 (24) | 0.951 [0.897, 0.991] | 14 | 71% (10/14) | 64% (9/14) [43%, 100%] |
| SAI-100 | generalized | SCORE-AI | 100 (24) | 0.931 [0.878, 0.973] | 14 | 57% (8/14) | 64% (9/14) [29%, 86%] |
| SAI-100 | generalized | van Putten (TAR) | 100 (24) | 0.895 [0.803, 0.966] | 14 | 43% (6/14) | 50% (7/14) [21%, 86%] |

## Paired AUROC differences (same bootstrap resample for both models)

| panel | axis | comparison | ΔAUROC [95% CI] | two-sided bootstrap p |
|---|---|---|---|---|
| SAI-100 | focal | LENS - SCORE-AI | +0.052 [-0.047, +0.155] | 0.30 |
| SAI-100 | focal | LENS - Morgoth | -0.045 [-0.117, +0.015] | 0.14 |
| SAI-100 | focal | LENS - van Putten (asym_rel_theta) | +0.097 [+0.009, +0.194] | 0.04 |
| SAI-100 | generalized | LENS - SCORE-AI | -0.023 [-0.130, +0.061] | 0.69 |
| SAI-100 | generalized | LENS - Morgoth | -0.043 [-0.160, +0.042] | 0.38 |
| SAI-100 | generalized | LENS - van Putten (TAR) | +0.014 [-0.115, +0.125] | 0.82 |
