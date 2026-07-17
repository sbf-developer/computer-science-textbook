"""Create the vector figure used in Chapter 7.

The values are deliberately normalized examples, not benchmark measurements.
"""

from pathlib import Path
import csv

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


ROOT = Path(__file__).resolve().parents[1]
rows = []
with (ROOT / "data" / "complexity_samples.csv").open(newline="") as handle:
    rows.extend(csv.DictReader(handle))

n = [int(row["n"]) for row in rows]
series = {
    "linear": [int(row["linear"]) for row in rows],
    "n log n": [int(row["nlogn"]) for row in rows],
    "quadratic": [int(row["quadratic"]) for row in rows],
}

plt.style.use("seaborn-v0_8-whitegrid")
fig, ax = plt.subplots(figsize=(7.2, 3.9))
colors = {"linear": "#0E7490", "n log n": "#536273", "quadratic": "#182230"}
for label, values in series.items():
    ax.plot(n, values, marker="o", linewidth=2, markersize=4, label=label, color=colors[label])
ax.set_xscale("log", base=2)
ax.set_yscale("log", base=2)
ax.set_xlabel("input size n (logarithmic scale)")
ax.set_ylabel("normalized operation count")
ax.set_title("Asymptotic growth is a comparison, not a stopwatch")
ax.legend(frameon=False, ncols=3, loc="upper left")
fig.tight_layout()
fig.savefig(Path(__file__).with_name("complexity_plot.pdf"), bbox_inches="tight")
plt.close(fig)
