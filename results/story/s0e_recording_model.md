# ONE recording-level Morgoth-free model (aggregated features) — report-trained, tested on report-test

Per-segment features aggregated per recording as {mean,p90,max,prev}; degrades to a single clip. Trained on report-train. MoE truth = canonical Experts-sheet consensus.

| test set | axis | model | AUROC | AP | % under ROC | % under PR |
|---|---|---|---|---|---|---|
| report-test | focal | ours | 0.737 | 0.628 | – | – |
| report-test | generalized | ours | 0.717 | 0.391 | – | – |