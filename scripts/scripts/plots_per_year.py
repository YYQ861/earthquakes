from datetime import date
from collections import defaultdict
from pathlib import Path
import json
import matplotlib.pyplot as plt

def get_data(path: str | Path | None = None):
    """Retrieve the data (USGS GeoJSON-like)."""
    candidates = [
        path,
        "data/earthquakes.geojson",
        "data/earthquakes.json",
        "earthquakes.geojson",
        "earthquakes.json",
    ]
    for p in candidates:
        if not p:
            continue
        p = Path(p)
        if p.exists():
            with p.open("r", encoding="utf-8") as f:
                return json.load(f)
    raise FileNotFoundError(
        "Earthquake data not found. Pass the correct path to get_data(path) "
        "or place file at one of the default locations."
    )

def get_year(earthquake):
    ts_ms = earthquake["properties"]["time"]
    return date.fromtimestamp(ts_ms / 1000).year

def get_magnitude(earthquake):
    return earthquake["properties"].get("mag")

def get_magnitudes_per_year(earthquakes):
    per_year = defaultdict(list)
    for eq in earthquakes:
        mag = get_magnitude(eq)
        if mag is not None:
            per_year[get_year(eq)].append(mag)
    return dict(per_year)

def get_counts_per_year(earthquakes):
    counts = defaultdict(int)
    for eq in earthquakes:
        counts[get_year(eq)] += 1
    return dict(counts)

def _as_sorted_xy(d):
    years = sorted(d.keys())
    return years, [d[y] for y in years]

def plot_average_magnitude_per_year(earthquakes, save_to: str | Path | None = None):
    mags_per_year = get_magnitudes_per_year(earthquakes)
    avg_per_year = {y: (sum(vs) / len(vs)) for y, vs in mags_per_year.items() if vs}
    years, avgs = _as_sorted_xy(avg_per_year)
    plt.figure(figsize=(9, 4.5))
    plt.plot(years, avgs, marker="o")
    plt.title("Average Earthquake Magnitude per Year")
    plt.xlabel("Year"); plt.ylabel("Average magnitude")
    plt.xticks(years, rotation=45); plt.grid(True, alpha=0.3); plt.tight_layout()
    if save_to:
        Path(save_to).parent.mkdir(parents=True, exist_ok=True)
        plt.savefig(save_to, dpi=150)

def plot_number_per_year(earthquakes, save_to: str | Path | None = None):
    counts = get_counts_per_year(earthquakes)
    years, nums = _as_sorted_xy(counts)
    plt.figure(figsize=(9, 4.5))
    plt.bar(years, nums)
    plt.title("Number of Earthquakes per Year")
    plt.xlabel("Year"); plt.ylabel("Count")
    plt.xticks(years, rotation=45); plt.tight_layout()
    if save_to:
        Path(save_to).parent.mkdir(parents=True, exist_ok=True)
        plt.savefig(save_to, dpi=150)

if __name__ == "__main__":
    quakes = get_data()["features"]
    plot_number_per_year(quakes, save_to="plots/count_per_year.png")
    plt.clf()
    plot_average_magnitude_per_year(quakes, save_to="plots/avg_mag_per_year.png")
    print("Saved plots:\n - plots/count_per_year.png\n - plots/avg_mag_per_year.png")
