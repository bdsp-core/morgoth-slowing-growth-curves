# Recording-level top-k aggregation sweep

A recording's score is the mean of its top-k segment scores. The model is trained once; k is varied only at aggregation, so every row uses the identical fitted model.

**generalized** — best on report-test at k=50 (AUROC 0.7052); k=20 gives 0.7010 (Δ -0.0041).

**focal** — best on report-test at k=50 (AUROC 0.7163); k=20 gives 0.7061 (Δ -0.0102).

| axis | k | AUROC report-test |
|---|---|---|
| focal | 1 | 0.6547 |
| focal | 2 | 0.6746 |
| focal | 3 | 0.6826 |
| focal | 5 | 0.6904 |
| focal | 8 | 0.6972 |
| focal | 10 | 0.6996 |
| focal | 15 | 0.7036 |
| focal | 20 | 0.7061 |
| focal | 30 | 0.7094 |
| focal | 50 | 0.7163 |
| generalized | 1 | 0.6734 |
| generalized | 2 | 0.6825 |
| generalized | 3 | 0.6878 |
| generalized | 5 | 0.6924 |
| generalized | 8 | 0.6958 |
| generalized | 10 | 0.6974 |
| generalized | 15 | 0.7003 |
| generalized | 20 | 0.7010 |
| generalized | 30 | 0.7001 |
| generalized | 50 | 0.7052 |
