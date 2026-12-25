# Analyzing and Predicting Procrastination Behavior Using Daily Digital Habits

**On my ten worst days for procrastination I studied about 2.7 hours. On my ten best days, also about 2.7. Study time didn't change, but my average stress level went from 5.8 to 7.6.**

![Study time is almost the same on the ten best and ten worst days, while stress is higher on the worst days](figures/best_vs_worst_days.png)

This is my DSA 210 project. Basically I wanted to see if things like sleep, social media and studying go together with how much I procrastinate. I tracked myself every day from 3 March to 13 April and again from 1 October to 25 December 2026, 128 days in total, and gave myself a procrastination score each day.

- **[Presentation](Presentation.pdf)**: eight slides, opens here on GitHub
- [Project Summary for ADHD](Project_Summary_for_ADHD.md): the whole project in a few minutes, no statistics needed
- [Final analysis](notebooks/final_analysis.ipynb): corrected tests, prediction and limits
- [Checkpoint 1 notebook](<notebooks/procrastination analysis or EDA (updated).ipynb>): first look at the data and my original hypotheses

## What I found

**My score doubled during the autumn.** It was 4.0 on average in October, 6.1 in November and 8.1 in December. In November almost all my midterms were in two days, and I studied the most (3.8 hours a day). After that I rested too much. In December I had only one midterm, studied 2.3 hours a day and spent more time on social media. This is my own explanation, and I didn't test it.

Because the months are so different, I compare each day only with other days from the same month. Otherwise anything else that changed between October and December would look like a cause.

![Procrastination score for every logged day, with the average of each month](figures/months.png)

**Stress has the strongest link with the score.** I compared six habits in the same way. Stress came first, and social media, unfinished tasks and sleep passed the test too. Study time showed almost no link. I first noticed the stress link in the spring data. The autumn days alone point the same way, but they end up just short of the limit after correcting for six habits (p = 0.057).

![Correlation of six habits with the procrastination score, inside the same month](figures/correlations.png)

**More social media and less sleep go with a higher score.** These were my first two hypotheses, and both pass after correcting for multiple tests (p = 0.002 and p = 0.032). Weekends and my task completion rate don't pass (p = 0.18 for both).

**The habits help to estimate the score, but only a little.** I trained a model only on earlier days and tested it on the last 107. It was off by 1.4 points on average, compared with 1.9 for always guessing my average so far. But guessing the average of my last seven days is almost as good (1.5), and in December it was better than the model. A random forest (1.5) and a decision tree (1.6) did worse than the simpler model. The model needs the habits from the same day, so it can't forecast tomorrow.

![Model predictions compared with the actual scores](figures/predictions.png)

**I can't say that stress causes procrastination.** Yesterday's stress says nothing clear about today's score, and putting work off could be what makes a day stressful. Stress also had only a weak link with unfinished tasks (0.20), which doesn't pass a correction.

## The data

[data/procrastination_data.csv](data/procrastination_data.csv) has one row per day, in two parts: 3 March to 13 April 2026 (42 days) and 1 October to 25 December 2026 (86 days). I didn't track anything in between: I dropped the course, and there was no university from June to September. Inside each part there are no missing days.

| Column | Meaning |
|---|---|
| `sleep_hours`, `study_hours` | Hours slept and studied |
| `screen_time`, `social_media_time` | Hours of phone screen time and social media, from my phone's built-in tracker |
| `planned_tasks`, `completed_tasks` | Tasks planned and finished that day |
| `stress_level` | My own rating; higher means more stressed |
| `procrastination_score` | My own rating at the end of the day: 1 is very productive, 10 is procrastinated a lot |

I based the score on how much I delayed tasks and how distracted I was.

## How I tested it

- **Same month only:** the raw score has strong memory from one day to the next (Ljung-Box p < 0.001), so days can't be treated as independent. Compared with its month's average, the memory is gone (p = 0.58). All tests below use that comparison.
- **Original hypotheses:** the four Checkpoint 1 hypotheses, one-tailed, with Holm's correction for four tests.
- **Six habits:** I shuffled the scores inside each month 10,000 times to see how often chance gives a correlation as strong as mine (Spearman), then applied Holm's correction.
- **Prediction:** ridge regression on five habits, always trained on the past and tested on the next day. A decision tree and a random forest got the same test, with settings fixed in advance.

## Limits

This is one person, and the log has a gap of more than five months. I rated my own procrastination, so a bad mood could raise both my stress level and my score. The score also overlaps with unfinished tasks and social media because of how I defined it. I didn't record deadlines or exams in the log, and they could raise both stress and procrastination. My explanation for November and December comes from memory.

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
