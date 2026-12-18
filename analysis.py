"""
Gapminder Dataset Analysis
--------------------------
Reads DATA.tsv, cleans it, computes statistics,
and exports chart data as JSON for the HTML report.
"""

import pandas as pd
import json
import os

# ── 1. LOAD ──────────────────────────────────────────────────────────────────
df = pd.read_csv("DATA.tsv", sep="\t")
print(f"Raw shape: {df.shape}")

# ── 2. CLEAN ─────────────────────────────────────────────────────────────────
# Fix continent: replace 'NA' string with NaN, then fill from a lookup
continent_map = {
    "Australia": "Oceania", "New Zealand": "Oceania",
    "Canada": "Americas", "United States": "Americas",
    "Cuba": "Americas", "Aruba": "Americas",
    "Bahamas": "Americas", "Barbados": "Americas",
    "Belize": "Americas", "Jamaica": "Americas",
    "Trinidad and Tobago": "Americas",
    "Armenia": "Asia", "Azerbaijan": "Asia",
}

df["continent"] = df["continent"].replace("NA", pd.NA)

# Fill missing continents using the lookup map
df["continent"] = df.apply(
    lambda r: continent_map.get(r["country"], r["continent"]) if pd.isna(r["continent"]) else r["continent"],
    axis=1
)

# Drop rows still missing continent (very few edge cases)
df = df.dropna(subset=["continent"])

# Remove duplicates
df = df.drop_duplicates()

# Ensure correct types
df["year"]      = df["year"].astype(int)
df["pop"]       = df["pop"].astype(float)
df["lifeExp"]   = df["lifeExp"].astype(float)
df["gdpPercap"] = df["gdpPercap"].astype(float)

print(f"Clean shape: {df.shape}")
print(f"Continents : {sorted(df['continent'].unique())}")
print(f"Year range : {df['year'].min()} – {df['year'].max()}")
print(f"Countries  : {df['country'].nunique()}")

# ── 3. BASIC STATISTICS ──────────────────────────────────────────────────────
stats = df[["lifeExp", "pop", "gdpPercap"]].describe().round(2)
print("\n-- Descriptive Statistics --")
print(stats)

# Save stats to JSON
stats_dict = stats.to_dict()
with open("output_stats.json", "w") as f:
    json.dump(stats_dict, f)

# ── 4. CHART DATA ────────────────────────────────────────────────────────────

charts = {}

# --- Chart 1: Average Life Expectancy by Continent (2007) ---
df_2007 = df[df["year"] == 2007]
lifeexp_2007 = (
    df_2007.groupby("continent")["lifeExp"]
    .mean()
    .round(1)
    .sort_values(ascending=False)
)
charts["lifeexp_by_continent_2007"] = {
    "categories": lifeexp_2007.index.tolist(),
    "values": lifeexp_2007.values.tolist(),
    "title": "Avg Life Expectancy by Continent (2007)"
}

# --- Chart 2: Global Avg Life Expectancy Over Time ---
yearly_life = (
    df.groupby("year")["lifeExp"]
    .mean()
    .round(2)
    .reset_index()
    .sort_values("year")
)
charts["global_life_trend"] = {
    "years": yearly_life["year"].tolist(),
    "values": yearly_life["lifeExp"].tolist(),
    "title": "Global Avg Life Expectancy Over Time"
}

# --- Chart 3: GDP per Capita by Continent (2007) ---
gdp_2007 = (
    df_2007.groupby("continent")["gdpPercap"]
    .mean()
    .round(0)
    .sort_values(ascending=False)
)
charts["gdp_by_continent_2007"] = {
    "categories": gdp_2007.index.tolist(),
    "values": gdp_2007.values.tolist(),
    "title": "Avg GDP per Capita by Continent (2007)"
}

# --- Chart 4: Population by Continent (2007) ---
pop_2007 = (
    df_2007.groupby("continent")["pop"]
    .sum()
    .sort_values(ascending=False)
)
charts["pop_by_continent_2007"] = {
    "labels": pop_2007.index.tolist(),
    "values": [round(v / 1e9, 3) for v in pop_2007.values.tolist()],
    "title": "Total Population by Continent (2007, billions)"
}

# --- Chart 5: GDP vs Life Expectancy scatter (2007, by continent) ---
scatter_data = {}
for continent, grp in df_2007.groupby("continent"):
    scatter_data[continent] = [
        {"x": round(row["gdpPercap"], 1),
         "y": round(row["lifeExp"], 2),
         "name": row["country"]}
        for _, row in grp.iterrows()
    ]
charts["scatter_gdp_life_2007"] = {
    "series": scatter_data,
    "title": "GDP per Capita vs Life Expectancy (2007)"
}

# --- Chart 6: Top 10 Countries by GDP per Capita (2007) ---
top10_gdp = (
    df_2007.nlargest(10, "gdpPercap")[["country", "gdpPercap"]]
    .round({"gdpPercap": 0})
)
charts["top10_gdp_2007"] = {
    "countries": top10_gdp["country"].tolist(),
    "values": top10_gdp["gdpPercap"].tolist(),
    "title": "Top 10 Countries by GDP per Capita (2007)"
}

# --- Chart 7: Life Expectancy trend per continent ---
trend_per_continent = {}
for cont, grp in df.groupby("continent"):
    yr_life = grp.groupby("year")["lifeExp"].mean().round(2).reset_index().sort_values("year")
    trend_per_continent[cont] = {
        "years": yr_life["year"].tolist(),
        "values": yr_life["lifeExp"].tolist()
    }
charts["life_trend_by_continent"] = {
    "data": trend_per_continent,
    "title": "Life Expectancy Trend by Continent"
}

# --- Chart 8: Population growth over time (global) ---
pop_trend = (
    df.groupby("year")["pop"]
    .sum()
    .reset_index()
    .sort_values("year")
)
charts["global_pop_trend"] = {
    "years": pop_trend["year"].tolist(),
    "values": [round(v / 1e9, 3) for v in pop_trend["pop"].tolist()],
    "title": "Global Population Over Time (billions)"
}

# Save all chart data
with open("output_charts.json", "w") as f:
    json.dump(charts, f)

# ── 5. SUMMARY CARDS ─────────────────────────────────────────────────────────
summary = {
    "total_records":   int(df.shape[0]),
    "total_countries": int(df["country"].nunique()),
    "total_continents":int(df["continent"].nunique()),
    "year_min":        int(df["year"].min()),
    "year_max":        int(df["year"].max()),
    "avg_life_exp_2007": round(float(df[df["year"]==2007]["lifeExp"].mean()), 1),
    "avg_gdp_2007":    round(float(df[df["year"]==2007]["gdpPercap"].mean()), 0),
    "total_pop_2007_billion": round(float(df[df["year"]==2007]["pop"].sum()) / 1e9, 2),
}
with open("output_summary.json", "w") as f:
    json.dump(summary, f)

print("\n-- Summary --")
for k, v in summary.items():
    print(f"  {k}: {v}")

print("\nDone -- output_stats.json, output_charts.json, output_summary.json written.")
