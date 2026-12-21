ROOM OCCUPANCY DETECTION USING ENVIRONMENTAL SENSORS
Group 8

1. PROJECT DESCRIPTION
We study whether five environmental sensor readings (temperature, relative
humidity, light, CO2 and humidity ratio) can tell an occupied office from an
empty one. The notebook covers data quality, exploratory analysis, a
hypothesis test, four classification models (Logistic Regression, K-Nearest
Neighbors, Decision Tree, Random Forest), their evaluation on two separate
test recordings, and a discussion of leakage, imbalance, bias and ethics.

2. GROUP MEMBERS
221015018  Mirsat Anka
221015035  Emir Ürü
221015021  Eren Deniz

3. DATASET
Name:     Occupancy Detection (UCI dataset 357)
Creator:  Luis M. Candanedo (2016)
Source:   UCI Machine Learning Repository
          https://archive.ics.uci.edu/dataset/357/occupancy+detection
Download: https://archive.ics.uci.edu/static/public/357/occupancy+detection.zip
DOI:      https://doi.org/10.24432/C5X01N
License:  CC BY 4.0

Project repository (public):
          https://github.com/erendnz1/room-occupancy-detection

dataset.csv combines the three original UCI files (datatraining, datatest,
datatest2) in time order. The column source_split records the original file of
each row. The unnamed row index of the UCI files is not used.

4. HOW TO RUN THE NOTEBOOK
a) Install Python 3.10 or newer (tested with Python 3.13).
b) Open a terminal in this folder.
c) Install the libraries:
     python -m pip install numpy pandas matplotlib seaborn scikit-learn jupyterlab ipykernel
d) Start Jupyter:
     python -m jupyter lab Group08_Project.ipynb
e) Choose "Kernel > Restart Kernel and Run All Cells".

Keep dataset.csv in the same folder as the notebook. No internet connection is
needed to run it. On Windows, messages about "joblib_memmapping_folder" may
appear in the terminal when Python closes; they do not affect the results.

5. REQUIRED PYTHON LIBRARIES (versions used)
numpy 2.5.5
pandas 3.1.2
matplotlib 3.11.2
seaborn 0.13.2
scikit-learn 1.9.1
jupyterlab 4.6.7
ipykernel 7.4.0

6. SUBMITTED FILES
Group08_Project.ipynb   Complete notebook with all code, explanations and outputs
Group08_Report.pdf      Written report
dataset.csv             Data used by the notebook (20,560 rows)
README.txt              This file
