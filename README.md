# Sea Level Predictor

A freeCodeCamp Data Analysis with Python project that uses linear regression to extrapolate global average sea level change to 2050, using the historical CSIRO data in `epa-sea-level.csv` (1880–2013).

## Run

```bash
pip install -r requirements.txt
python main.py
```

The script generates `sea_level_plot.png` and runs the original unit tests. The two trend lines are fitted to all available observations and observations from 2000 onward, respectively. These are simple linear extrapolations, not comprehensive climate forecasts.

Data and tests: [freeCodeCamp starter repository](https://github.com/freeCodeCamp/boilerplate-sea-level-predictor).
