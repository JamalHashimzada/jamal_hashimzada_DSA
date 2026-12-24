# Analyzing and Predicting Procrastination Behavior Using Daily Digital Habits

**On my ten worst days for procrastination I studied 2.7 hours. On my ten best days, 2.6. Study time barely changed, but my average stress level went from 5.3 to 7.1.**

![Study time is almost the same on the ten best and ten worst days, while stress is higher on the worst days](figures/best_vs_worst_days.png)

This is my DSA 210 project. Basically I wanted to see if things like sleep, social media and studying go together with how much I procrastinate. I tracked myself every day for six weeks, from 3 March to 13 April 2026, and gave myself a procrastination score each day.

- **[Presentation](Presentation.pdf)**: eight slides, opens here on GitHub
- [Project Summary for ADHD](Project_Summary_for_ADHD.md): the whole project in a few minutes, no statistics needed
- [Final analysis](notebooks/final_analysis.ipynb): corrected tests, prediction and limits
- [Checkpoint 1 notebook](<notebooks/procrastination analysis or EDA (updated).ipynb>): first look at the data and my original hypotheses

## What I found

**More social media goes with a higher score.** This was my first hypothesis, and the only one of my four Checkpoint 1 tests that passes after correcting for multiple tests (p = 0.027). It does not pass a stricter test that allows a link in either direction, so I don't count it as strong evidence.

**Stress has the strongest link with the score.** Stress was one of the habits in my proposal, but I had no formal hypothesis for it in Checkpoint 1, so this part is exploratory. I compared six habits in the same way. Stress and unfinished tasks passed. Study time showed almost no link.

![Correlation of six habits with the procrastination score](figures/correlations.png)

**Sleep and weekends are open questions.** Shorter nights and weekends both go with higher scores, but neither passes the correction (p = 0.068 for both).

**The habits help to estimate the score.** I trained a model only on earlier days and tested it on the last 21. It was off by 1.2 points on average, compared with 1.7 for always guessing the average so far. It came closer than that guess on 17 of the 21 days. I also tried a random forest (1.6) and a decision tree (1.9), and both did worse than this simpler model. The model needs the habits from the same day, so it can't forecast tomorrow.

![Model predictions compared with the actual scores](figures/predictions.png)

**I can't say that stress causes procrastination.** Yesterday's stress says nothing clear about today's score, and putting work off could be what makes a day stressful. Stress also had only a weak link with unfinished tasks (0.14, with an interval that includes zero).

## The data

[data/procrastination_data.csv](data/procrastination_data.csv) has one row per day for 42 days, with no missing days.

| Column | Meaning |
|---|---|
| `sleep_hours`, `study_hours` | Hours slept and studied |
| `screen_time`, `social_media_time` | Hours of phone screen time and social media (Instagram), from my phone's built-in tracker |
| `planned_tasks`, `completed_tasks` | Tasks planned and finished that day |
| `stress_level` | My own rating; higher means more stressed |
| `procrastination_score` | My own rating at the end of the day: 1 is very productive, 10 is procrastinated a lot |

I based the score on how much I delayed tasks and how distracted I was.

## How I tested it

- **Original hypotheses:** Pearson and Spearman correlations and a t-test, with Holm's correction for four tests.
- **Six habits:** I shuffled the scores across the days 10,000 times to see how often chance gives a correlation as strong as mine (Spearman), then applied Holm's correction.
- **Independence:** a Ljung-Box test found no sign of memory from one day to the next (p = 0.85).
- **Prediction:** ridge regression on five habits, always trained on the past and tested on the next day. A decision tree and a random forest got the same test, with settings fixed in advance.

## Limits

This is one person over 42 days. A sample this small finds strong links and can miss weaker ones. I rated my own procrastination, so a bad mood could raise both my stress level and my score. The score also overlaps with unfinished tasks and social media because of how I defined it. I didn't record deadlines or exams, which could raise both stress and procrastination. I ran the stress test after I had already seen its correlation in Checkpoint 1, so that result needs a new log to confirm it.

## Run it yourself

```
pip install pandas numpy scipy scikit-learn statsmodels matplotlib seaborn jupyter
jupyter notebook notebooks/final_analysis.ipynb
```

## To-Do List

- [x] Checkpoint 1 - data collection, EDA, hypothesis testing
- [x] Checkpoint 2 - machine learning
- [x] Final

AI was used.
