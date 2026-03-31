import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# ============================================================
# Democracy & Human Development Index Explorer
# Data: EIU Democracy Index 2022 + UN Human Development Index 2022
# ============================================================

# --- DATA ---
# Format: [Country, Democracy Score (out of 10), HDI (out of 1), Region]
data = [
    ["Norway", 9.81, 0.961, "Europe"],
    ["Iceland", 9.52, 0.959, "Europe"],
    ["Sweden", 9.39, 0.947, "Europe"],
    ["Denmark", 9.28, 0.948, "Europe"],
    ["Finland", 9.29, 0.940, "Europe"],
    ["Switzerland", 9.14, 0.962, "Europe"],
    ["New Zealand", 9.61, 0.937, "Asia-Pacific"],
    ["Australia", 8.71, 0.951, "Asia-Pacific"],
    ["Canada", 8.69, 0.936, "Americas"],
    ["Ireland", 9.06, 0.945, "Europe"],
    ["Netherlands", 9.00, 0.941, "Europe"],
    ["Germany", 8.58, 0.942, "Europe"],
    ["UK", 8.54, 0.929, "Europe"],
    ["Austria", 8.30, 0.926, "Europe"],
    ["USA", 7.85, 0.926, "Americas"],
    ["Japan", 8.33, 0.920, "Asia-Pacific"],
    ["South Korea", 8.03, 0.925, "Asia-Pacific"],
    ["Spain", 8.13, 0.905, "Europe"],
    ["France", 7.99, 0.903, "Europe"],
    ["Italy", 7.69, 0.895, "Europe"],
    ["Portugal", 7.90, 0.866, "Europe"],
    ["Uruguay", 8.38, 0.809, "Americas"],
    ["Argentina", 6.90, 0.842, "Americas"],
    ["Brazil", 6.97, 0.754, "Americas"],
    ["South Africa", 7.05, 0.713, "Africa"],
    ["India", 7.04, 0.633, "Asia-Pacific"],
    ["Mexico", 5.95, 0.758, "Americas"],
    ["Colombia", 6.63, 0.752, "Americas"],
    ["Indonesia", 6.71, 0.705, "Asia-Pacific"],
    ["Ghana", 6.43, 0.632, "Africa"],
    ["Hungary", 6.64, 0.846, "Europe"],
    ["Turkey", 4.35, 0.838, "Europe"],
    ["Kenya", 5.05, 0.575, "Africa"],
    ["Nigeria", 4.23, 0.535, "Africa"],
    ["Pakistan", 4.13, 0.544, "Asia-Pacific"],
    ["Russia", 2.28, 0.822, "Europe"],
    ["China", 1.94, 0.768, "Asia-Pacific"],
    ["Iran", 2.20, 0.774, "Asia-Pacific"],
    ["Saudi Arabia", 1.08, 0.875, "Asia-Pacific"],
    ["UAE", 2.76, 0.911, "Asia-Pacific"],
    ["Singapore", 6.27, 0.939, "Asia-Pacific"],
    ["Egypt", 2.93, 0.731, "Africa"],
    ["Venezuela", 2.23, 0.691, "Americas"],
    ["Ethiopia", 3.47, 0.492, "Africa"],
    ["Chad", 1.55, 0.394, "Africa"],
    ["North Korea", 1.08, 0.733, "Asia-Pacific"],
]

# Split data into separate lists
countries = [row[0] for row in data]
democracy = [row[1] for row in data]
hdi = [row[2] for row in data]
regions = [row[3] for row in data]

# Assign a colour to each region
region_colours = {
    "Europe": "#4C72B0",
    "Americas": "#DD8452",
    "Asia-Pacific": "#55A868",
    "Africa": "#C44E52",
}
colours = [region_colours[r] for r in regions]

# ============================================================
# CHART 1: Scatter plot — Democracy Score vs HDI
# ============================================================
fig, ax = plt.subplots(figsize=(12, 8))

ax.scatter(
    democracy, hdi, c=colours, s=80, alpha=0.8, edgecolors="white", linewidths=0.5
)

# Label a selection of interesting countries
label_these = [
    "Norway",
    "Chad",
    "Saudi Arabia",
    "Singapore",
    "Russia",
    "USA",
    "UK",
    "China",
    "India",
    "North Korea",
    "UAE",
    "Venezuela",
]

for i, country in enumerate(countries):
    if country in label_these:
        ax.annotate(
            country,
            (democracy[i], hdi[i]),
            textcoords="offset points",
            xytext=(6, 3),
            fontsize=8,
        )

ax.set_xlabel(
    "Democracy Score (0–10)  |  Source: EIU Democracy Index 2022", fontsize=11
)
ax.set_ylabel("Human Development Index (0–1)  |  Source: UN HDI 2022", fontsize=11)
ax.set_title(
    "Democracy vs Human Development: Do More Democratic Countries Live Better?",
    fontsize=13,
    fontweight="bold",
)
ax.set_xlim(0, 10.5)
ax.set_ylim(0.3, 1.05)

# Add region legend
legend_patches = [mpatches.Patch(color=c, label=r) for r, c in region_colours.items()]
ax.legend(handles=legend_patches, title="Region", loc="lower right")

ax.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig("democracy_vs_hdi.png", dpi=150)
plt.show()
print("Chart 1 done!")

# ============================================================
# CHART 2: Bar chart — Average HDI by Regime Type
# ============================================================


# Categorise each country by their democracy score
def categorise(score):
    if score >= 8:
        return "Full Democracy"
    elif score >= 6:
        return "Flawed Democracy"
    elif score >= 4:
        return "Hybrid Regime"
    else:
        return "Authoritarian"


categories = ["Full Democracy", "Flawed Democracy", "Hybrid Regime", "Authoritarian"]
category_hdis = {cat: [] for cat in categories}

for i in range(len(countries)):
    cat = categorise(democracy[i])
    category_hdis[cat].append(hdi[i])

# Calculate average HDI for each category
avg_hdis = [sum(category_hdis[cat]) / len(category_hdis[cat]) for cat in categories]

fig2, ax2 = plt.subplots(figsize=(9, 6))
bar_colours = ["#4C72B0", "#55A868", "#DD8452", "#C44E52"]
bars = ax2.bar(categories, avg_hdis, color=bar_colours, edgecolor="white", width=0.5)

# Add the value on top of each bar
for bar, val in zip(bars, avg_hdis):
    ax2.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.005,
        f"{val:.3f}",
        ha="center",
        va="bottom",
        fontsize=10,
        fontweight="bold",
    )

ax2.set_ylabel("Average HDI Score (0–1)", fontsize=11)
ax2.set_title(
    "Average Human Development by Regime Type", fontsize=13, fontweight="bold"
)
ax2.set_ylim(0, 1.1)
ax2.grid(True, axis="y", linestyle="--", alpha=0.4)

plt.tight_layout()
plt.savefig("hdi_by_regime.png", dpi=150)
plt.show()
print("Chart 2 done!")

print("\nAll done! Both charts saved as PNG files.")
