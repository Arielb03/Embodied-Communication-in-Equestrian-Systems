import pandas as pd
import matplotlib.pyplot as plt

# Public data: supporting file S2 of PLOS ONE article 0324753 (doi 10.1371/journal.pone.0324753)
FILE = "journal.pone.0324753.s002.xlsx"

# 1. Read the sheet that compares horse and rider timing
data = pd.read_excel(FILE, sheet_name="HorseJockeyTimeOffsets")

# 2. Give the three riding positions short names
names = {
    "RT - StanceTDiff sitting": "Rising trot,\nsitting phase",
    "RT - StanceTDiff rising": "Rising trot,\nrising phase",
    "TP - StanceTDiff": "Two-point\nseat",
}
data["position"] = data["StanceTDiffStyle"].map(names)

# 3. A negative offset means the rider is later than the horse, so flip the sign
data["lag"] = -data["StanceTDiff_JockeyPelvis"]

# 4. Average the 6 trials of each horse in each position
order = list(names.values())
table = data.pivot_table(index="Horse", columns="position", values="lag", aggfunc="mean")[order]
print(table.round(2))
print(table.mean().round(2))

# 5. One marker shape per horse, and a black diamond for the mean
plt.rcParams.update({"font.family": "serif", "font.size": 11})
fig, ax = plt.subplots(figsize=(6.5, 4.5))
for horse, marker in zip(table.index, ["o", "s", "^", "v", "P", "X"]):
    ax.plot(order, table.loc[horse], color="0.7", linewidth=1.2, marker=marker, markersize=7,
            markerfacecolor="white", markeredgecolor="#1f3a5f", markeredgewidth=1.3, label=f"Horse {horse}")
ax.plot(order, table.mean(), color="black", linewidth=2, marker="D", markersize=8, label="Mean", zorder=5)
ax.axhline(0, color="0.7", linewidth=0.8, linestyle=":")
ax.set_ylabel("Rider pelvis lag (% of stride time)")
ax.margins(x=0.12)
ax.spines[["top", "right"]].set_visible(False)
ax.legend(loc="center left", bbox_to_anchor=(1.0, 0.5), frameon=False)
plt.savefig("horse_rider_lag.png", dpi=300, bbox_inches="tight")
plt.show()
