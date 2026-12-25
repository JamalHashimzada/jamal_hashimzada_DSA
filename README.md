# Analyzing and Predicting Procrastination Behavior Using Daily Digital Habits

**I log my own days to find out why I procrastinate. My worst month wasn't the one full of exams. It was the quiet one after.**

![Procrastination score for every logged day, with the average of each month](figures/months.png)

*Every dot is one day. 1 is very productive, 10 means I put everything off.*

| You have | Look at |
|---|---|
| 1 minute | [Project Summary for ADHD](Project%20Summary%20for%20the%20ADHD.md): six pictures |
| 2 minutes | The guessing game below |
| 3 minutes | [Official Presentation for The Project](Official%20Presentation%20for%20The%20Project.pdf) |
| More | [Checkpoint 1: first look at the data](notebooks/procrastination%20analysis%20or%20EDA%20%28updated%29.ipynb), [Checkpoint 2: machine learning on the spring days](notebooks/Machine%20Learning.ipynb) and the [final analysis](notebooks/Final%20Analysis.ipynb) of the whole log |

## Guess first, then click

<details>
<summary><b>1. Did I study less on my ten worst days than on my ten best days?</b></summary>

**No.** It was about 2.7 hours on both. What changed was stress, from 5.8 to 7.6 out of 10.

![Study time is almost the same on the ten best and ten worst days, while stress is higher on the worst days](figures/best_vs_worst_days.png)

</details>

<details>
<summary><b>2. Which goes with procrastination the most: my phone, my sleep or my stress?</b></summary>

**Stress.** Social media, unfinished tasks and sleep passed the test too, but their links were weaker. Study time showed almost no link.

![Correlation of six habits with the procrastination score, inside the same month](figures/correlations.png)

I first noticed the stress link in the spring data. The autumn days alone point the same way, but they end up just short of the limit after correcting for six habits (p = 0.057).

</details>

<details>
<summary><b>3. Can a model guess my score better than I can by being lazy?</b></summary>

**Only just.** The model misses by 1.4 points on average. Guessing the average of my last seven days misses by 1.5, and in December it beat the model.

![Model predictions compared with the actual scores](figures/predictions.png)

I tested it day by day, always training only on earlier days. Always guessing my average so far misses by 1.9, a random forest by 1.5 and a decision tree by 1.6. The model needs the habits from the same day, so it can't forecast tomorrow.

</details>

## What happened in December

In November almost all my midterms were in two days, and I studied the most (3.8 hours a day). After that I rested too much. In December I had only one midterm, studied 2.3 hours a day and spent more time on social media. My score went from 4.0 in October to 6.1 and then 8.1.

This is my own explanation, and I didn't test it.

## Don't trust me too much

- **It's one person.** I rated both my stress and my procrastination, so a bad mood could raise both.
- **Stress may not be the cause.** Putting work off could be what makes a day stressful.

## The details

<details>
<summary><b>My four original hypotheses</b></summary>

| I procrastinate more when | Result | p (Holm) |
|---|---|---|
| I use more social media | passes | 0.002 |
| I sleep less | passes | 0.032 |
| it's the weekend | doesn't pass | 0.18 |
| I finish fewer of my planned tasks | doesn't pass | 0.18 |

</details>

<details>
<summary><b>The data</b></summary>

[data/procrastination_data.csv](data/procrastination_data.csv) has one row per day, in two parts: 3 March to 13 April 2026, and from 1 October 2026 on. I didn't track anything in between: I dropped the course, and there was no university from June to September. Inside each part there are no missing days.

| Column | Meaning |
|---|---|
| `sleep_hours`, `study_hours` | Hours slept and studied |
| `screen_time`, `social_media_time` | Hours of phone screen time and social media, from my phone's built-in tracker |
| `planned_tasks`, `completed_tasks` | Tasks planned and finished that day |
| `stress_level` | My own rating; higher means more stressed |
| `procrastination_score` | My own rating at the end of the day: 1 is very productive, 10 is procrastinated a lot |

I based the score on how much I delayed tasks and how distracted I was.

</details>

<details>
<summary><b>How I tested it</b></summary>

- **Same month only:** the raw score has strong memory from one day to the next (Ljung-Box p < 0.001), so days can't be treated as independent. Compared with its month's average, the memory is gone (p = 0.58). All tests below use that comparison.
- **Original hypotheses:** the four Checkpoint 1 hypotheses, one-tailed, with Holm's correction for four tests.
- **Six habits:** I shuffled the scores inside each month 10,000 times to see how often chance gives a correlation as strong as mine (Spearman), then applied Holm's correction.
- **Prediction:** ridge regression on five habits, always trained on the past and tested on the next day. A decision tree and a random forest got the same test, with settings fixed in advance.

Yesterday's stress says nothing clear about today's score. Stress also had only a weak link with unfinished tasks (0.20), which doesn't pass a correction.

</details>

<details>
<summary><b>All limits</b></summary>

This is one person, and the log has a gap of more than five months. I rated my own procrastination, so a bad mood could raise both my stress level and my score. The score also overlaps with unfinished tasks and social media because of how I defined it. I didn't record deadlines or exams in the log, and they could raise both stress and procrastination. My explanation for November and December comes from memory.

</details>

<details>
<summary><b>Run it yourself</b></summary>

```
pip install pandas numpy scipy scikit-learn statsmodels matplotlib seaborn jupyter
jupyter notebook "notebooks/Final Analysis.ipynb"
```

</details>

## To-Do List

- [x] Checkpoint 1 - data collection, EDA, hypothesis testing
- [x] Checkpoint 2 - machine learning
- [x] Final

AI was used.
