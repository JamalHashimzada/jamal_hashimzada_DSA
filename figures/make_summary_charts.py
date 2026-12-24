"""Draws the four charts used in 42_Days_of_Procrastination.md. Run it from the repository root."""
import logging

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

RED, BLUE, INK, GREY = "#e8391d", "#1f49c9", "#16161a", "#6b6b73"
logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)
plt.rcParams.update({"font.family": ["Fira Sans", "DejaVu Sans"], "font.size": 17, "text.color": INK,
                     "savefig.dpi": 180, "savefig.facecolor": "white"})

df = pd.read_csv("data/procrastination_data.csv")
df["date"] = pd.to_datetime(df["date"], format="%d-%m-%y")
score = df["procrastination_score"]


def blank(width, height):
    fig = plt.figure(figsize=(width, height))
    ax = fig.add_axes([0.02, 0.02, 0.96, 0.96])
    ax.axis("off")
    return fig, ax


# 1. Every day, above or below my average
average = score.mean()
fig, ax = blank(11, 6)
ax.bar(df.index, score - average, width=0.78, color=[RED if s > average else BLUE for s in score])
ax.plot([-0.6, 41.6], [0, 0], color=INK, lw=1.5)
ax.text(-0.5, 5.6, "Worse than my average", fontsize=23, fontweight="bold")
ax.text(-0.5, -4.75, "Better than my average", fontsize=23, fontweight="bold")
ax.annotate("14 March: 10 out of 10.\nStress was 10 out of 10 too.", (11.5, 4.5), (14, 4.15),
            va="center", linespacing=1.35, arrowprops={"arrowstyle": "-", "color": INK, "lw": 1.2})
ax.text(35.2, -4.0, "8 April: a perfect 1.\nI finished 1 task out of 3.", ha="right", va="center", linespacing=1.35)
ax.text(-0.5, -5.55, "One bar per day, 3 March to 13 April 2026. "
        f"The line is my average score, {average:.1f}.", color=GREY, fontsize=15)
ax.set_xlim(-0.8, 41.8)
ax.set_ylim(-5.8, 6.2)
fig.savefig("figures/summary_days.png")

# 2. Hours on social media and hours studying
fig, ax = blank(11, 2.6)
for y, name, value, colour in [(1, "Social media", df["social_media_time"].sum(), RED),
                               (0, "Studying", df["study_hours"].sum(), BLUE)]:
    ax.barh(y, value, height=0.42, color=colour)
    ax.text(0, y + 0.3, name, va="bottom", fontsize=18)
    ax.text(value + 1.5, y, f"{value:.0f} h", va="center", fontsize=26, fontweight="bold")
ax.set_xlim(0, 142)
ax.set_ylim(-0.3, 1.7)
fig.savefig("figures/summary_hours.png")

# 3. The ten best days against the ten worst days
ranked = df.sort_values("procrastination_score")
best, worst = ranked.head(10), ranked.tail(10)
fig, axes = plt.subplots(1, 2, figsize=(11, 3.7))
fig.subplots_adjust(left=0.02, right=0.98, top=0.86, bottom=0.14, wspace=0.12)
for ax, column, name, unit, colour in [(axes[0], "study_hours", "Hours studied", " h", BLUE),
                                       (axes[1], "stress_level", "Stress", "", RED)]:
    low, high = best[column].mean(), worst[column].mean()
    ax.plot([0, 1], [low, high], color=colour, lw=7, marker="o", ms=17, solid_capstyle="round")
    lift = df[column].max() * 0.075
    for x, value in [(0, low), (1, high)]:
        ax.text(x, value + lift, f"{value:.1f}{unit}", ha="center", fontsize=28, fontweight="bold")
        ax.text(x, -df[column].max() * 0.04, "10 best days" if x == 0 else "10 worst days",
                ha="center", va="top", color=GREY)
    ax.plot([-0.25, 1.25], [0, 0], color=INK, lw=1.5)
    ax.set_xlim(-0.3, 1.3)
    ax.set_ylim(0, df[column].max() * 0.92)
    ax.axis("off")
    ax.set_title(name, loc="left", x=0.03, fontsize=23, fontweight="bold")
fig.savefig("figures/summary_best_worst.png")

# 4. The model's guess and the real score (same model as in notebooks/final_analysis.ipynb)
habits = ["sleep_hours", "study_hours", "screen_time", "social_media_time", "stress_level"]
days = list(range(21, len(df)))
guess = [make_pipeline(StandardScaler(), Ridge(alpha=1.0)).fit(df[habits][:d], score[:d])
         .predict(df[habits][d:d + 1])[0] for d in days]
real = score[21:].tolist()
fig, ax = blank(11, 4.8)
ax.vlines(days, guess, real, color="#b9b9c2", lw=3)
ax.scatter(days, guess, s=130, color=BLUE, zorder=3)
ax.scatter(days, real, s=130, color=RED, zorder=3)
for level in (1, 5, 10):
    ax.axhline(level, xmin=0.045, color="#dcdce2", lw=1, zorder=0)
    ax.text(19.7, level, str(level), va="center", ha="right", color=GREY, fontsize=15)
ax.scatter([20.2, 25.2], [11.4, 11.4], s=130, color=[RED, BLUE])
ax.text(20.6, 11.4, "My real score", va="center", fontsize=20, fontweight="bold")
ax.text(25.6, 11.4, "The model's guess", va="center", fontsize=20, fontweight="bold")
ax.text(20, -0.2, "24 March to 13 April 2026. 10 is the most procrastination.", color=GREY, fontsize=15)
ax.set_xlim(19, 41.6)
ax.set_ylim(-0.6, 12)
fig.savefig("figures/summary_model.png")
print("mean error", round(sum(abs(g - r) for g, r in zip(guess, real)) / len(real), 2))
worst = max(zip(days, guess, real), key=lambda t: abs(t[1] - t[2]))
print("biggest miss", df["date"][worst[0]].date(), "guess", round(worst[1], 1), "real", worst[2])
