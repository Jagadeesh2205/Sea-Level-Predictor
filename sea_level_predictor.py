from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress


def draw_plot():
    df = pd.read_csv(Path(__file__).with_name('epa-sea-level.csv'))
    year = df['Year']
    sea_level = df['CSIRO Adjusted Sea Level']

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.scatter(year, sea_level, s=18, color='steelblue', label='Observed sea level')

    fit_all = linregress(year, sea_level)
    years_all = np.arange(year.min(), 2051)
    ax.plot(years_all, fit_all.intercept + fit_all.slope * years_all,
            color='darkorange', label='Trend from 1880')

    recent = df.loc[year >= 2000]
    fit_recent = linregress(recent['Year'], recent['CSIRO Adjusted Sea Level'])
    years_recent = np.arange(2000, 2051)
    ax.plot(years_recent, fit_recent.intercept + fit_recent.slope * years_recent,
            color='green', label='Trend from 2000')

    ax.set_xlabel('Year')
    ax.set_ylabel('Sea Level (inches)')
    ax.set_title('Rise in Sea Level')
    ax.set_xticks(np.arange(1850, 2076, 25))
    ax.legend()
    fig.tight_layout()
    plt.savefig('sea_level_plot.png')
    return plt.gca()
