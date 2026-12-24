# Zvartnots: who visits Armenia and why

Analysis of tourism in Armenia from 2006 to 2025 and the effect of COVID, the war in Ukraine and low cost flights.
Research project for the Business Intelligence and Data Visualization course (Fall 2026).

## Main findings
- Armenia got 2,263,642 tourists in 2025.
- Russia gave 54.5% of the growth from 2021 to 2023.
- Countries with new low cost flights grew faster from 2022 to 2025 (2.32 times vs 1.52 times, p = 0.011).
- A gravity model with distance, direct flights and visa free entry explains tourist numbers well (R² = 0.81).

## Tools
Python, pandas, NumPy, BeautifulSoup, SciPy, statsmodels, Plotly.

## Data
Armstat, Geostat, World Bank, mledoze/countries, Wikipedia and Wayback Machine (Wikipedia text is CC BY-SA).

## How to run
```
pip install -r requirements.txt
jupyter notebook Zvartnots_Project.ipynb
```
Choose **Run All**. Results are saved in `outputs/`.
