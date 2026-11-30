from pathlib import Path
import json

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

root = Path(__file__).resolve().parent
data = pd.read_csv(root / "data/tourism.csv")
data["total_employees"] = data["saudi_employees"] + data["non_saudi_employees"]
data["hotel_change_pp"] = data["hotel_occupancy_pct"].diff()
data["employment_change_pct"] = data["total_employees"].pct_change() * 100

metrics = json.loads((root / "outputs/metrics.json").read_text())
hotel_change = (
    data["hotel_occupancy_pct"].iloc[-1] - data["hotel_occupancy_pct"].iloc[0]
)
employment_change = data["total_employees"].iloc[-1] - data["total_employees"].iloc[0]
assert abs(hotel_change - metrics["hotel_occupancy_change_pp"]) < 1e-9
assert employment_change == metrics["employment_change"]

fig, axes = plt.subplots(1, 2, figsize=(12, 4.5), layout="constrained")
for field, label, colour in [
    ("hotel_occupancy_pct", "Hotels", "#285a98"),
    ("apartment_occupancy_pct", "Apartments and other facilities", "#724b98"),
]:
    axes[0].plot(data["quarter"], data[field], marker="o", label=label, color=colour)
axes[0].set(title="Room occupancy", ylabel="Occupancy (%)", ylim=(0, 100))
axes[0].legend(frameon=False, fontsize=9)
axes[1].bar(data["quarter"], data["total_employees"], color="#285a98")
axes[1].set(
    title="Employment in tourism activities", ylabel="Employees", ylim=(0, 1100000)
)
axes[1].ticklabel_format(axis="y", style="plain")
for ax in axes:
    ax.tick_params(axis="x", rotation=30)
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", alpha=0.2)
    ax.set_axisbelow(True)
fig.suptitle("Saudi Arabia, Q1 2024 to Q1 2025", fontsize=14)
fig.savefig(root / "outputs/occupancy-employment.png", dpi=160)
data.to_csv(root / "outputs/pandas-check.csv", index=False)
print("Pandas endpoint changes agree with the main pipeline.")
