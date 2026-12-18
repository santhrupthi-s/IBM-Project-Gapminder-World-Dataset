# Gapminder World — Interactive Data Analysis Report

A complete end-to-end data analysis project built on the **Gapminder World dataset**.  
Python handles all data work (cleaning, statistics, distributions, correlations).  
The final output is a **self-contained interactive HTML report** with a 3-panel storytelling layout — no server required, opens in any browser.

---

## Project Structure

```
MY PROJECT/
├── DATA.tsv                  ← Raw Gapminder dataset (tab-separated)
├── DATA_clean.tsv            ← Cleaned dataset with imputed continent labels
├── analysis.py               ← Python script: cleaning, stats, chart data export
├── report.html               ← Interactive 8-chapter HTML report (open in browser)
├── output_stats.json         ← Descriptive statistics (auto-generated)
├── output_charts.json        ← Chart data series (auto-generated)
├── output_summary.json       ← Summary KPI cards (auto-generated)
└── output_distribution.json  ← Distribution data: histograms & box plots (auto-generated)
```

---

## Dataset

| Property | Value |
|---|---|
| Source | [Gapminder Foundation](https://www.gapminder.org) |
| File | `DATA.tsv` (tab-separated) |
| Raw rows | 3,313 |
| Clean rows | 3,313 (0 dropped) |
| Columns | 6 |
| Countries | 168 |
| Continents | 6 (Africa, Americas, Asia, Europe, FSU, Oceania) |
| Year range | 1950 – 2007 |

### Columns

| Column | Type | Description |
|---|---|---|
| `country` | Identifier | Country name — 168 unique values |
| `continent` | Categorical | 6 continents; 301 rows had missing labels (imputed) |
| `year` | Integer | Observation year — 1950 to 2007 |
| `lifeExp` | Continuous | Life expectancy at birth (years) |
| `pop` | Integer | Total population |
| `gdpPercap` | Continuous | GDP per capita in constant 2000 USD (PPP-adjusted) |

---

## How to Run

### 1 — Run the Python analysis

```bash
pip install pandas numpy
python analysis.py
```

This generates four JSON output files used by `report.html`.

### 2 — Open the report

```bash
# Just double-click report.html, or:
start report.html        # Windows
open report.html         # macOS
xdg-open report.html     # Linux
```

No web server or build step needed — the report is fully self-contained.

---

## Report Structure

The HTML report is organised as **8 sequential chapters**, navigable via the left panel.

| # | Chapter | What it covers |
|---|---|---|
| 1 | **About the Data** | Dataset overview, column type legend, colour-coded data preview table (50 rows, 7 visible) |
| 2 | **Data Cleaning** | Full quality audit (7 checks), before/after table for the one real issue found (301 missing continent labels), affected-country pills |
| 3 | **Distributions** | Histogram + box plot for each numeric column; continent & year coverage charts; skew / kurtosis analysis |
| 4 | **Correlation** | Pearson & Spearman heatmaps, GDP vs life expectancy scatter (all years + 2007 snapshot), population vs life expectancy scatter |
| 5 | **Life Expectancy** | Trend lines by continent (1952–2007), global average trend |
| 6 | **Wealth & GDP** | Top 10 countries, continent comparison bar chart |
| 7 | **Population** | Global growth curve, continent share pie chart |
| 8 | **Health vs Wealth** | Full scatter (GDP log scale × life expectancy, all 142 countries, 2007) |

### Layout

```
┌─ Top bar ─────────────────────────────────────────────────┐
│  Gapminder Data Story                     Chapter N / 8   │
├──────────────┬──────────────────────────┬─────────────────┤
│  LEFT  20%   │       CENTER  60%        │   RIGHT  20%    │
│  Navigation  │  Chapter title + charts  │  Story progress │
│  Chapters    │  Insight annotations     │  Key findings   │
│  Dataset KPIs│                          │  Continent pills│
│              │                          │  Data source    │
└──────────────┴──────────────────────────┴─────────────────┘
```

---

## Key Findings

- **Life expectancy rose ~26 years** globally between 1952 and 2007
- **GDP ↔ Life Expectancy**: strong log-linear relationship — Pearson r = 0.63, Spearman ρ = 0.88; r = 0.84 on the 2007 snapshot with log-GDP
- **Population is uncorrelated** with both life expectancy (r = −0.006) and GDP (r = −0.046)
- **`lifeExp`** is left-skewed (skew = −0.98); **`pop`** and **`gdpPercap`** are strongly right-skewed and log-normal
- **Qatar** tops 2007 GDP at $82,011; **Congo D.R.** is lowest at $241 — a 340× gap
- **Japan** has the highest life expectancy in 2007 at 82.6 years; **Swaziland** the lowest at 39.6 (HIV crisis)
- World population grew from **2.38 billion (1952) to 6.44 billion (2007)** — Asia holds 60%

---

## Tech Stack

| Layer | Technology |
|---|---|
| Data analysis | Python 3, pandas, numpy |
| Visualisation | [Apache ECharts 5](https://echarts.apache.org) (CDN) |
| Report | Vanilla HTML + CSS + JavaScript (no framework) |
| Charts | Bar, Line, Scatter, Box Plot, Heatmap, Pie/Donut |

---

## Data Cleaning Summary

One issue was found in the raw dataset:

| Check | Result |
|---|---|
| Missing values — `continent` | ⚠️ 301 rows across 26 countries had `NaN` |
| Missing values — all other columns | ✅ Zero |
| Duplicates | ✅ Zero |
| Invalid life expectancy | ✅ Zero |
| Negative / zero population | ✅ Zero |
| Negative GDP | ✅ Zero |
| Whitespace in strings | ✅ Zero |

**Fix applied:** Each of the 26 countries was assigned the correct continent via a lookup map.  
**Result:** All 3,313 rows retained — zero rows dropped.

---

## Screenshots

> Open `report.html` in your browser to view the interactive report.

---

## License

This project uses the [Gapminder dataset](https://www.gapminder.org/data/) which is made available under a [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/).

Analysis code and report are open for personal and educational use.

---

*Built with [IBM Bob](https://www.ibm.com/products/bob)*
