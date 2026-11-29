"""Plot the before-and-after intervals in the archived conformal experiment."""

import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


ROOT = Path(__file__).resolve().parents[2]
with (ROOT / "Outputs/intermediate/review_response_conformal.csv").open(
        encoding="utf-8-sig", newline="") as file:
    results = {row["variant"]: row for row in csv.DictReader(file)}

figure, axes = plt.subplots(1, 2, figsize=(6.7, 2.7), layout="constrained")
for axis, field, scale, title, limit, digits in (
    (axes[0], "PICP_90", 100, "(a) Empirical coverage (%)", 105, 1),
    (axes[1], "MPW", 1, "(b) Mean interval width (t/ha)", 1.02, 3),
):
    values = [float(results[key][field]) * scale for key in ("raw", "conformal")]
    bars = axis.bar(("Uncalibrated", "Conformal"), values,
                    color=("#667E8B", "#156777"), width=0.55, zorder=3)
    axis.bar_label(bars, fmt=f"%.{digits}f", padding=3, fontsize=8)
    axis.set_ylim(0, limit)
    axis.set_title(title, fontsize=10, loc="left")
    axis.grid(axis="y", color="#E0E4E6", zorder=0)
    axis.spines[["top", "right"]].set_visible(False)
    axis.tick_params(labelsize=8)
axes[0].axhline(90, color="#63666A", linestyle="--", linewidth=0.85)
figure.savefig(ROOT / "Outputs/figures/main/fig07_qrf_uncertainty.png", dpi=600)
plt.close(figure)
