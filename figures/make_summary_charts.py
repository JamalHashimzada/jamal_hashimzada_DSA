"""Draws the four charts used in Project_Summary_for_ADHD.md. Run it from the repository root."""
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
autumn = int((df["date"] < "2026-10-01").sum())  # position of the first autumn day
GAP = 4  # empty space between the two parts of the log
place = [i + GAP * (i >= autumn) for i in df.index]
fig, ax = blank(11, 6)
ax.bar(place, score - average, width=0.8, color=[RED if s > average else BLUE for s in score])
ax.plot([-1, autumn - 0.4], [0, 0], color=INK, lw=1.5)
ax.plot([autumn + GAP - 0.6, place[-1] + 0.6], [0, 0], color=INK, lw=1.5)
ax.text(-1, 5.5, "Worse than my average", fontsize=23, fontweight="bold")
ax.text(-1, -5.45, "Better than my average", fontsize=23, fontweight="bold")
for number, name in [(3, "March"), (4, "April"), (10, "Oct"), (11, "Nov"), (12, "Dec")]:
    days = [p for p, month in zip(place, df["date"].dt.month) if month == number]
    ax.text(sum(days) / len(days), -6.25, name, ha="center", color=GREY, fontsize=15)
ax.text(autumn + GAP / 2 - 0.5, 0, "no\nlog", ha="center", va="center", color=GREY, fontsize=12)
ax.text(-1, -7, "One bar per day, 3 March to 13 April and 1 October to 25 December 2026. "
        f"The line is my average score, {average:.1f}.", color=GREY, fontsize=14)
ax.set_xlim(-1.5, place[-1] + 1.5)
ax.set_ylim(-7.3, 6.2)
fig.savefig("figures/summary_days.png")

# 2. Hours on social media and hours studying
fig, ax = blank(11, 2.6)
for y, name, value, colour in [(1, "Social media", df["social_media_time"].sum(), RED),
                               (0, "Studying", df["study_hours"].sum(), BLUE)]:
    ax.barh(y, value, height=0.42, color=colour)
    ax.text(0, y + 0.3, name, va="bottom", fontsize=18)
    ax.text(value + 5, y, f"{value:.0f} h", va="center", fontsize=26, fontweight="bold")
ax.set_xlim(0, 460)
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
        ax.text(x, value + lift, f"{value + 1e-9:.1f}{unit}", ha="center", fontsize=28, fontweight="bold")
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
where = [d + GAP * (d >= autumn) for d in days]
fig, ax = blank(11, 4.8)
ax.vlines(where, guess, real, color="#b9b9c2", lw=2)
ax.scatter(where, guess, s=34, color=BLUE, zorder=3)
ax.scatter(where, real, s=34, color=RED, zorder=3)
for level in (1, 5, 10):
    ax.plot([19.5, where[-1] + 1], [level, level], color="#dcdce2", lw=1, zorder=0)
    ax.text(18.5, level, str(level), va="center", ha="right", color=GREY, fontsize=15)
ax.scatter([20.5, 46.5], [11.4, 11.4], s=130, color=[RED, BLUE])
ax.text(22.5, 11.4, "My real score", va="center", fontsize=20, fontweight="bold")
ax.text(48.5, 11.4, "The model's guess", va="center", fontsize=20, fontweight="bold")
ax.text(19.5, -0.4, "24 March to 13 April, then 1 October to 25 December 2026. 10 is the most procrastination.",
        color=GREY, fontsize=15)
ax.set_xlim(15, where[-1] + 1.5)
ax.set_ylim(-0.8, 12)
fig.savefig("figures/summary_model.png")
print("mean error", round(sum(abs(g - r) for g, r in zip(guess, real)) / len(real), 2))
worst = max(zip(days, guess, real), key=lambda t: abs(t[1] - t[2]))
print("biggest miss", df["date"][worst[0]].date(), "guess", round(worst[1], 1), "real", worst[2])
