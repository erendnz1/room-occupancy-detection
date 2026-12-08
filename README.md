# Room Occupancy Detection Using Environmental Sensors

A three-person course project that studies whether environmental sensor readings can identify an occupied room. The project uses the UCI Machine Learning Repository's Occupancy Detection dataset and treats occupancy as a binary target (`0 = not occupied`, `1 = occupied`).

## Team

| Member | Main responsibility | Student ID |
| --- | --- | --- |
| Eren | Dataset, exploratory analysis, and preprocessing | To be added |
| Emir | Classification models | To be added |
| Mirsat | Evaluation, comparison, and interpretation | To be added |

Student IDs will be added before the final course submission.

## Dataset

- Source: [UCI Occupancy Detection](https://archive.ics.uci.edu/dataset/357/occupancy+detection), dataset 357
- Download: [UCI dataset ZIP](https://archive.ics.uci.edu/static/public/357/occupancy+detection.zip)
- DOI: [10.24432/C5X01N](https://doi.org/10.24432/C5X01N)
- The archive provides `datatraining.txt`, `datatest.txt`, and `datatest2.txt`. Keep these official source splits available for evaluation; do not erase their labels with a random split.
- The five sensor inputs are temperature, relative humidity, light, CO2, and humidity ratio. `date` is available for time-based analysis, and `Occupancy` is the target.
- The dataset is distributed under CC BY 4.0. Cite the source and paper in any report or presentation.

Suggested citation: Candanedo, L. M., & Feldheim, V. (2016). Accurate occupancy detection of an office room from light, temperature, humidity and CO2 measurements using statistical learning models. *Energy and Buildings, 112*, 28–39. UCI Machine Learning Repository. https://doi.org/10.24432/C5X01N.

## Quick start (Windows PowerShell)

Install Python 3.10 or newer, then run these commands from the repository root:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python scripts\download_dataset.py
python scripts\build_dataset_csv.py
jupyter lab notebooks\01_initial_data_inspection.ipynb
```

If neither `py` nor `python` is on your PATH but Anaconda is installed in the default Windows location, create the environment with `& "$env:USERPROFILE\anaconda3\python.exe" -m venv .venv`. Adjust the executable path if Anaconda is installed elsewhere. The notebook also downloads and extracts the dataset automatically when its three source files are missing.

## Project layout

```text
data/
  raw/uci_occupancy/     Downloaded source files (not committed)
  processed/             Derived files for the final submission
notebooks/
  01_initial_data_inspection.ipynb
reports/figures/         Exported figures for the report
scripts/
  download_dataset.py
```

The first notebook covers dataset loading and initial inspection. `scripts/build_dataset_csv.py` creates the submission-ready `dataset.csv` with a `source_split` column so the UCI files can be combined without losing their original labels. EDA, the hypothesis test, preprocessing, model training, evaluation, and final English interpretation will be added in later project work. The final course hand-in also requires a completed notebook, report PDF, `dataset.csv`, and a README containing all member IDs.

## Branch workflow

- `main`: reviewed, submission-ready work.
- `develop`: shared integration branch.
- `feature/eren-data-analysis`: dataset, EDA, and preprocessing work.
- `feature/emir-modeling`: classifier development and tuning.
- `feature/mirsat-evaluation`: metrics, comparison, and result interpretation.

Work on the assigned feature branch and open a pull request into `develop`. Merge the completed, reviewed project from `develop` into `main` before submission.

## Requirements

See [`requirements.txt`](requirements.txt). Raw downloaded data is excluded from Git; run the download script to recreate it.
