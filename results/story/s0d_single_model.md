# ONE Morgoth-free model — trained on report-train, tested on report-test

Segment-level, two heads, trained ONLY on report-train. EEG answer = top-20 mean of segment scores (a single clip = its segment). v1 = broadcast labels; v2 = MIL (top-k relabelling).

| test set | axis | model | AUROC | AP | % experts under ROC | % under PR |
|---|---|---|---|---|---|---|
| report-test | focal | v1 | 0.709 | 0.577 | – | – |
| report-test | focal | v2 | 0.706 | 0.580 | – | – |
| report-test | generalized | v1 | 0.714 | 0.400 | – | – |
| report-test | generalized | v2 | 0.701 | 0.390 | – | – |