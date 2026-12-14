# Room Occupancy Detection Using Environmental Sensors

A three-person course project that studies whether environmental sensor readings can identify an occupied room. The project uses the UCI Machine Learning Repository's Occupancy Detection dataset and treats occupancy as a binary target (`0 = not occupied`, `1 = occupied`).

## Team

| Member | Main responsibility | Student ID |
| --- | --- | --- |
| Eren | Dataset, exploratory analysis, and preprocessing | 221015021 |
| Emir | Classification models | 221015035 |
| Mirsat | Evaluation, comparison, and interpretation | 221015018 |

## Dataset

- Source: [UCI Occupancy Detection](https://archive.ics.uci.edu/dataset/357/occupancy+detection), dataset 357
- Download: [UCI dataset ZIP](https://archive.ics.uci.edu/static/public/357/occupancy+detection.zip)
- DOI: [10.24432/C5X01N](https://doi.org/10.24432/C5X01N)
- The archive provides `datatraining.txt`, `datatest.txt`, and `datatest2.txt`. Keep these official source splits available for evaluation; do not erase their labels with a random split.
- The five sensor inputs are temperature, relative humidity, light, CO2, and humidity ratio. `date` is available for time-based analysis, and `Occupancy` is the target.
- The dataset is distributed under CC BY 4.0. Cite the source and paper in any report or presentation.

Dataset citation: Candanedo, L. (2016). *Occupancy Detection*. UCI Machine Learning Repository. https://doi.org/10.24432/C5X01N.

Original study: Candanedo, L. M., & Feldheim, V. (2016). Accurate occupancy detection of an office room from light, temperature, humidity and CO2 measurements using statistical learning models. *Energy and Buildings, 112*, 28–39. https://doi.org/10.1016/j.enbuild.2015.11.071.

## Quick start (Windows PowerShell)

Install Python 3.10 or newer, then run these commands from the repository root:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
jupyter lab notebooks\01_initial_data_inspection.ipynb
```

If neither `py` nor `python` is on your PATH but Anaconda is installed in the default Windows location, create the environment with `& "$env:USERPROFILE\anaconda3\python.exe" -m venv .venv`. Adjust the executable path if Anaconda is installed elsewhere. The notebook reads the included `dataset.csv`. To rebuild it from the original UCI files, run `python scripts/download_dataset.py` followed by `python scripts/build_dataset_csv.py` from the repository root.

## Project layout

```text
data/
  raw/uci_occupancy/     Downloaded source files (not committed)
  processed/             Derived files for the final submission
notebooks/
  01_initial_data_inspection.ipynb
  02_modeling.ipynb
  03_evaluation.ipynb
reports/figures/         Exported figures for the report
scripts/
  download_dataset.py
  build_dataset_csv.py
submission/
  Group08_RoomOccupancyDetection/   Course hand-in: notebook, report, dataset, README
```

The [analysis notebook](notebooks/01_initial_data_inspection.ipynb) covers data quality, five exploratory figures, a block bootstrap analysis of the difference in mean light, and preprocessing. Run all cells to create the five-sensor input tables (`X`), occupancy labels (`y`), and inputs standardized using the training file (`X_scaled`). Each dictionary has separate entries for `datatraining`, `datatest`, and `datatest2`. For model tuning, use raw `X` with preprocessing fitted within each training fold. Model tuning is in [02_modeling](notebooks/02_modeling.ipynb) and evaluation in [03_evaluation](notebooks/03_evaluation.ipynb). The single notebook handed in for the course is in [submission](submission/Group08_RoomOccupancyDetection/).

## Branch workflow

- `main`: reviewed, submission-ready work.
- `develop`: shared integration branch.
- `feature/eren-data-analysis`: dataset, EDA, and preprocessing work.
- `feature/emir-modeling`: classifier development and tuning.
- `feature/mirsat-evaluation`: metrics, comparison, and result interpretation.

Work on the assigned feature branch and open a pull request into `develop`. Merge the completed, reviewed project from `develop` into `main` before submission.

## Requirements

See [`requirements.txt`](requirements.txt). Raw downloaded data is excluded from Git; run the download script to recreate it.
