# Contributing

## Branches

- `main` contains reviewed work that is ready to submit.
- `develop` is the shared integration branch.
- `feature/eren-data-analysis` is for data acquisition, exploratory analysis, and preprocessing.
- `feature/emir-modeling` is for classification models and tuning.
- `feature/mirsat-evaluation` is for evaluation, model comparison, and interpretation.

Create changes on the branch assigned to the task. Open a pull request to `develop`, describe the change, and include screenshots or notebook outputs when they clarify a result. Do not merge unreviewed work directly into `main`.

## Notebook conventions

- Write notebook explanations, titles, tables, and chart labels in English.
- Put a short Markdown explanation before each major code section.
- Preserve UCI's original train and test files. Fit preprocessing only on training data.
- Record dataset provenance and cite UCI and the original paper.
- Restart the kernel and run the full notebook before proposing it for the final submission.

## Data and generated files

Run `python scripts/download_dataset.py` to obtain the original files. Keep downloaded source files under `data/raw/uci_occupancy/`; do not commit raw data, generated charts, model artifacts, or notebook checkpoints unless the team agrees they are needed for the hand-in.
