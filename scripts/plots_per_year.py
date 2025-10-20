# file: scripts/plots_per_year.py
from datetime import date
from collections import defaultdict
import matplotlib.pyplot as plt

from earthquakes import get_data

def get_year(eq):
    return date.fromtimestamp(eq["properties"]["time"] / 1000).year

def get_magnitude(eq):
    return eq["properties"].get("mag")

def magnitudes_per_year(quakes):
    d = defaultdict(list)
    for q in quakes:
        m = get_magnitude(q)
        if m is not None:
            d[get_year(q)].append(m)
    return d

def counts_per_year(quakes):
    d = defaultdict(int)
    for q in quakes:
        d[get_year(q)] += 1
    return d

def plot_avg_mag(quakes, outfile):
    mp = magnitudes_per_year(quakes)
    years = sorted(mp.keys())
    avgs = [sum(mp[y]) / len(mp[y]) for y in years]
    plt.figure(figsize=(9,4.5))
    plt.plot(years, avgs, marker="o")
    plt.title("Average Earthquake Magnitude per Year")
    plt.xlabel("Year"); plt.ylabel("Average magnitude")
    plt.xticks(years, rotation=45); plt.grid(True, alpha=0.3); plt.tight_layout()
    plt.savefig(outfile, dpi=150)

def plot_counts(quakes, outfile):
    cp = counts_per_year(quakes)
    years = sorted(cp.keys())
    nums = [cp[y] for y in years]
    plt.figure(figsize=(9,4.5))
    plt.bar(years, nums)
    plt.title("Number of Earthquakes per Year")
    plt.xlabel("Year"); plt.ylabel("Count")
    plt.xticks(years, rotation=45); plt.tight_layout()
    plt.savefig(outfile, dpi=150)

if __name__ == "__main__":
    quakes = get_data()["features"]
    plot_counts(quakes, "plots/count_per_year.png")
    plt.clf()
    plot_avg_mag(quakes, "plots/avg_mag_per_year.png")
    print("Saved plots:\n - plots/count_per_year.png\n - plots/avg_mag_per_year.png")
