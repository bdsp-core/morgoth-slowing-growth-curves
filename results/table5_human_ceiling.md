# Table S2 — Inter-rater reliability and the human ceiling for slowing (SAI-100)

External panel: **100 EEGs**, each read by **11** of a pool of **14** electroencephalographers (SCORE-AI validation set). Calls are focal and generalized non-epileptiform abnormality (slowing). Majority = mean vote >= 0.5, recomputed from the individual reader columns, as in the SAI-100 detection figure.

## The ceiling (a property of the readers, not of our pipeline)

| axis | Fleiss kappa | positive by expert majority | average reader balanced accuracy vs peers (LOO) |
|---|---|---|---|
| focal slowing | **0.428** | 26/100 | 0.803 (14 readers) |
| generalized slowing | **0.470** | 24/100 | 0.785 (14 readers) |

SAI-100 has one reading per reader, so test-retest self-consistency is not measurable on this panel.

## Scores against the panel

AUROC against the expert majority; Spearman rho against the PROPORTION of readers who called slowing (conspicuity to trained readers). Non-circular: scored against reader votes, never report labels.

| axis | score | AUROC vs majority | Spearman rho vs reader proportion | p | n |
|---|---|---|---|---|---|
| focal | LENS | 0.930 | +0.761 | 4.2e-20 | 100 |
| focal | SCORE-AI | 0.878 | +0.687 | 3.1e-15 | 100 |
| focal | Morgoth gate | 0.976 | +0.666 | 4.0e-14 | 100 |
| generalized | LENS | 0.908 | +0.697 | 7.9e-16 | 100 |
| generalized | SCORE-AI | 0.931 | +0.758 | 7.1e-20 | 100 |
| generalized | Morgoth gate | 0.951 | +0.719 | 3.4e-17 | 100 |
