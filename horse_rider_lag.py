import pandas as pd
import matplotlib.pyplot as plt

# Public data: supporting file S2 of PLOS ONE article 0324753 (doi 10.1371/journal.pone.0324753)
FILE = "journal.pone.0324753.s002.xlsx"

# 1. Read the sheet that compares horse and rider timing
data = pd.read_excel(FILE, sheet_name="HorseJockeyTimeOffsets")

# 2. Give the three riding positions short names
names = {
    "RT - StanceTDiff sitting": "Sitting phase\n(rising trot)",
    "RT - StanceTDiff rising": "Rising phase\n(rising trot)",
    "TP - StanceTDiff": "Two-point\nseat",
}
data["position"] = data["StanceTDiffStyle"].map(names)

# 3. A negative offset means the rider is later than the horse, so flip the sign
data["lag"] = -data["StanceTDiff_JockeyPelvis"]

# 4. Average the 6 trials of each horse in each position
order = list(names.values())
by_horse = data.pivot_table(index="Horse", columns="position", values="lag", aggfunc="mean")[order]
print(by_horse.round(2))
print(by_horse.mean().round(2))

# 5. Draw one gray line per horse and one blue line for the mean
plt.rcParams["font.family"] = "sans-serif"
fig, ax = plt.subplots(figsize=(7.5, 5), dpi=200)
x = [0, 1, 2]
for i, (horse, row) in enumerate(by_horse.iterrows()):
    ax.plot(x, row, color="#b5b4ae", lw=1.3, marker="o", ms=5, label="Individual horse (n = 6)" if i == 0 else None)
mean = by_horse.mean()
ax.plot(x, mean, color="#2a78d6", lw=2.5, marker="o", ms=9, mec="white", mew=1.5, label="Mean of six horses", zorder=5)
for xi, v, dx, dy in zip(x, mean, (-0.09, 0.07, 0.09), (0, 0.27, 0)):
    ax.text(xi + dx, v + dy, f"{v:.1f}%", ha="right" if dx < 0 else "left", va="center", fontsize=11, fontweight="bold", color="#1f1f1d")
ax.axhline(0, color="#8a8984", lw=0.8)
ax.set_xticks(x, order, fontsize=10.5)
ax.set_xlim(-0.4, 2.45)
ax.set_ylim(-1, 7)
ax.set_ylabel("Rider pelvis lag behind horse at stance\n(% of stride time)", fontsize=10.5)
ax.grid(axis="y", color="#e6e5e0", lw=0.7)
ax.set_axisbelow(True)
for side in ("top", "right", "bottom"):
    ax.spines[side].set_visible(False)
ax.spines["left"].set_color("#c9c8c2")
ax.tick_params(length=0, colors="#4a4a46")
ax.legend(frameon=False, loc="upper left", fontsize=9.5)
fig.suptitle("Rider timing depends on riding position", x=0.03, y=0.975, ha="left", fontsize=14, fontweight="bold")
fig.text(0.03, 0.015, "Data: supporting file S2, doi 10.1371/journal.pone.0324753. Six horses, one jockey, trot only.", fontsize=8, color="#6b6a65")
fig.tight_layout(rect=(0, 0.04, 1, 0.97))
fig.savefig("horse_rider_lag.png")
