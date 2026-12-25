"""Draws the six cards used in Project Summary for the ADHD.md. Run it from the repository root."""
import calendar
import logging

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import FancyBboxPatch
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

RED, BLUE, INK, CREAM, YELLOW, WHITE = "#e8391d", "#1f49c9", "#16161a", "#fff1d6", "#ffc93c", "#ffffff"
logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)
plt.rcParams["font.family"] = ["Fira Sans", "DejaVu Sans"]

df = pd.read_csv("data/procrastination_data.csv")
df["date"] = pd.to_datetime(df["date"], format="%d-%m-%y")
score = df["procrastination_score"]


def card(number, background, ink):
    # a 120 x 60 drawing area that fills the whole picture
    fig = plt.figure(figsize=(12, 6), facecolor=background)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 120); ax.set_ylim(0, 60); ax.axis("off")
    ax.text(115, 54, f"{number}/6", ha="right", va="center", color=ink, fontsize=17, alpha=0.7)

    def write(x, y, text, size, colour=ink, weight="bold", **options):
        ax.text(x, y, text, color=colour, fontsize=size, fontweight=weight, va=options.pop("va", "center"), **options)

    def box(x, y, width, height, colour, edge="none", radius=1.2, **options):
        ax.add_patch(FancyBboxPatch((x, y), width, height, boxstyle=f"round,pad=0,rounding_size={radius}",
                                    facecolor=colour, edgecolor=edge, linewidth=3, **options))

    def save():
        fig.savefig(f"figures/card_{number}.png", dpi=130, facecolor=background)
        plt.close(fig)

    return ax, write, box, save


def one_decimal(value):
    return f"{value + 1e-9:.1f}"


ranked = df.sort_values("procrastination_score")
best, worst = ranked.head(10), ranked.tail(10)

# 1. The to-do list
ax, write, box, save = card(1, YELLOW, INK)
done = round(10 * df["completed_tasks"].sum() / df["planned_tasks"].sum())
write(6, 40, "I plan 10 things.", 46)
write(6, 27, f"I finish {done}.", 46, RED)
write(6, 11, "I have never finished\na whole list. Not once.", 21, weight="normal", linespacing=1.3)
assert (df["completed_tasks"] < df["planned_tasks"]).all()
box(72, 5, 32, 50, WHITE)
for i in range(10):
    y = 49.5 - i * 4.6
    box(75.5, y - 1.4, 2.8, 2.8, BLUE if i < done else WHITE, INK, 0.4)
    if i < done:
        ax.plot([76.1, 76.8, 77.8], [y, y - 0.7, y + 0.8], color=WHITE, lw=3)
    ax.plot([81, 81 + [17, 12, 19, 14, 16, 18, 11, 17, 13, 15][i]], [y, y], lw=8, solid_capstyle="round",
            color="#c9c9cf" if i < done else INK)
save()

# 2. Social media and studying, per day
ax, write, box, save = card(2, INK, WHITE)
write(6, 50, "On an average day, my phone wins.", 36)
for y, name, value, colour in [(27, "Social media", df["social_media_time"].mean(), RED),
                               (7, "Studying", df["study_hours"].mean(), YELLOW)]:
    write(6, y + 13.2, name, 21, weight="normal")
    box(6, y, value * 26, 10, colour)
    write(6 + value * 26 + 2, y + 5, f"{one_decimal(value)} h", 38)
save()

# 3. Study time on the best and the worst days
ax, write, box, save = card(3, CREAM, INK)
write(6, 50, "Were my worst days lazy days?", 38)
write(6, 37, "Nope.", 60, RED)
for x, name, group, colour in [(6, "10 best days", best, BLUE), (63, "10 worst days", worst, RED)]:
    box(x, 6, 51, 22, colour)
    write(x + 4, 17, f"{one_decimal(group['study_hours'].mean())} h", 54, WHITE)
    write(x + 47, 17, f"studying\non my\n{name}", 17, WHITE, "normal", ha="right", linespacing=1.3)
save()

# 4. Stress on the best and the worst days
ax, write, box, save = card(4, RED, WHITE)
write(6, 48, "They were\nstressful days.", 44, va="center", linespacing=1.05)
for y, name, group in [(22, "10 best days", best), (7, "10 worst days", worst)]:
    level = group["stress_level"].mean()
    write(6, y + 4, name, 20, weight="normal")
    for i in range(10):
        ax.add_patch(plt.Circle((37 + i * 6.3, y + 4), 2.6, color=WHITE, alpha=0.25, lw=0))
        part = np.clip(level - i, 0, 1)
        if part > 0:
            full = plt.Circle((37 + i * 6.3, y + 4), 2.6, color=WHITE, lw=0)
            ax.add_patch(full)
            full.set_clip_path(plt.Rectangle((34.4 + i * 6.3, y), 5.2 * part, 8, transform=ax.transData))
    write(115, y + 4, one_decimal(level), 40, ha="right")
save()

# 5. Three months, one square per day
ax, write, box, save = card(5, INK, WHITE)
write(6, 51, "Which month had almost all my exams?", 36)
heat = LinearSegmentedColormap.from_list("score", [BLUE, "#8fa6ee", CREAM, "#f79a72", RED])
by_date = df.set_index("date")["procrastination_score"]
for x, number, name in [(6, 10, "October"), (44, 11, "November"), (82, 12, "December")]:
    write(x, 41, name, 23)
    first, length = calendar.monthrange(2026, number)
    for day in range(1, length + 1):
        row, column = divmod(first + day - 1, 7)
        value = by_date.get(pd.Timestamp(2026, number, day))
        if value is not None:
            box(x + column * 4.6, 33 - row * 4.6, 4, 4, heat((value - 1) / 9), radius=0.5)
        else:
            box(x + column * 4.6, 33 - row * 4.6, 4, 4, "#2c2c33", radius=0.5)
write(6, 4.5, "One square is one day.", 16, weight="normal")
box(75, 3, 3, 3, BLUE, radius=0.5); write(79.5, 4.5, "got things done", 16, weight="normal")
box(98, 3, 3, 3, RED, radius=0.5); write(102.5, 4.5, "put it all off", 16, weight="normal")
save()

# 6. The model against the average of the last seven days (same model as in notebooks/Final Analysis.ipynb)
habits = ["sleep_hours", "study_hours", "screen_time", "social_media_time", "stress_level"]
days = range(21, len(df))
model_miss = np.mean([abs(make_pipeline(StandardScaler(), Ridge(alpha=1.0)).fit(df[habits][:d], score[:d])
                          .predict(df[habits][d:d + 1])[0] - score[d]) for d in days])
lazy_miss = np.mean([abs(score[d - 7:d].mean() - score[d]) for d in days])
ax, write, box, save = card(6, BLUE, WHITE)
write(6, 45, "I taught a computer\nto guess my score.", 40, linespacing=1.1)
for x, name, miss, colour, ink in [(6, "Computer", model_miss, WHITE, BLUE),
                                   (63, "Me, guessing last\nweek's average", lazy_miss, YELLOW, INK)]:
    box(x, 6, 51, 24, colour)
    write(x + 4, 18, name, 21, ink, linespacing=1.2)
    write(x + 47, 20, one_decimal(miss), 48, ink, ha="right")
    write(x + 47, 10.5, "points off", 15, ink, "normal", ha="right")
save()
print("tasks finished out of 10:", done, "| model", round(model_miss, 2), "| last 7 days", round(lazy_miss, 2))
