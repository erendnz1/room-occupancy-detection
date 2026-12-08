# Data Dictionary

Source: [UCI Occupancy Detection, dataset 357](https://archive.ics.uci.edu/dataset/357/occupancy+detection), DOI [10.24432/C5X01N](https://doi.org/10.24432/C5X01N).

| Variable | Role | Meaning | Unit / values |
| --- | --- | --- | --- |
| `date` | Time feature | Date and time of the sensor observation | Timestamp |
| `Temperature` | Sensor input | Room temperature | °C |
| `Humidity` | Sensor input | Relative humidity | % |
| `Light` | Sensor input | Light intensity | Lux |
| `CO2` | Sensor input | Carbon dioxide concentration | ppm |
| `HumidityRatio` | Sensor input | Humidity ratio derived from temperature and relative humidity | kg water vapor / kg air |
| `Occupancy` | Target | Whether the room was occupied | `0` = not occupied; `1` = occupied |
| `source_split` | Provenance metadata | Original UCI source file used for the row | `datatraining`, `datatest`, or `datatest2` |

Some packaged versions may include an additional record `id`. Treat it as an identifier, not as an environmental measurement or model input. Confirm the exact columns in each downloaded split before analysis.

The archive has three source files: `datatraining.txt`, `datatest.txt`, and `datatest2.txt`. The generated `dataset.csv` adds `source_split` to retain the original file identity. Use that field when evaluating models; do not replace the official splits with a random split.
