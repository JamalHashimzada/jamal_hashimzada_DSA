# Project Summary for ADHD

Most people who procrastinate have a theory about why. Too much phone, not enough sleep, no discipline. I wanted to check mine, so I kept a daily log of my own days and then used it for my DSA 210 project. This is the short version, without the statistics.

![Every day's procrastination score compared with my average. Most October days are better than average and almost every December day is worse](figures/summary_days.png)

## How it worked

I wrote down how long I slept and studied, how much time went to my phone, what I planned to do, what I really did, and how stressed I was. I did this for six weeks in spring and stopped when I dropped the course. There was no university from June to September, so I started again on 1 October and kept going until 25 December. At the end of each day I gave myself a procrastination score. Low meant I was productive. High meant most things had been moved to tomorrow.

It's a strange kind of experiment, because the scientist and the lab rat are the same person. I was also a generous judge. On 8 April I finished one task out of three and gave myself a perfect score.

## Then December happened

October was my best month. November was worse, and in December almost every day was worse than my average. My score doubled in less than three months.

I think I know why. In November almost all my midterms landed in two days, which was crazy. I was stressed all month, but I also studied more than in any other month. After that I rested, and I rested too much. December had only one midterm, so nothing was pushing me. I studied about an hour and a half less per day than in November and spent more time on social media.

That's my own explanation. I can't prove it, because I didn't write my exams down in the log.

It also makes the rest harder to check. If I compared a day in October with a day in December, everything that changed in between would look guilty. So in my tests I only compared days from the same month.

## My to-do lists were too optimistic

I planned almost twice as much as I finished, and there wasn't a single day in the log when I got through the whole list.

So even my good days look like failures on paper. The person who writes my lists is very ambitious, and he never has to do any of it.

## The phone won, but only just

![406 hours on social media and 348 hours studying](figures/summary_hours.png)

Social media got more of my time than studying did.

It would be easy to stop here and blame the phone. My days with more social media did tend to be worse, and with the longer log that link passed both of my tests. But it's weaker than the one with stress. Part of it is also my own fault, because being distracted was one of the things I looked at when I scored the day.

## Bad days weren't lazy days

![Study time is almost the same on the best and worst days, while stress is higher on the worst days](figures/summary_best_worst.png)

This is the most surprising part of the project. I took my best days and my worst days and put them next to each other. I had studied for about the same time on both.

What changed was stress. On the worst days it was clearly higher, and inside a month it followed my score more closely than any other habit in the log.

I also slept less on the bad days, about 45 minutes on average. In my first six weeks I couldn't be sure that it meant something. With the longer log it passed the test.

## A bad day didn't ruin the next one

I also checked if procrastination carries over, so that one lost day pulls the next one down with it. I found no sign of that. Inside a month, a terrible day didn't make the next one worse.

Bad stretches are real though. December shows that the level can move for weeks.

## The mistake in my first version

In my first notebook the computer read some of my dates the American way, with the month first. The 4th of March became the 3rd of April, and nearly half of the log ended up on the wrong day. Nothing crashed and the charts looked fine.

It mattered when I compared weekends with weekdays, because almost half of the "weekend" days weren't weekends. With the dates fixed, my weekends looked worse than my weekdays, but I wrote that I'd need a longer log to be certain. Now I have one, and the difference is too small to count.

## Teaching a computer to judge me

![The model's guess and my real score for each of the last 107 days](figures/summary_model.png)

At the end I trained a small model to guess my score from my sleep, studying, phone time and stress that day. It only learned from days that had already happened. The longer the line in the chart, the more it got me wrong. Overall it did better than guessing my average every time.

Then I tried a much lazier trick, which was to guess the average of my last seven days. That was almost as good, and in December it beat the model. I also tried two more complicated models, and both did worse than the simple one.

It needs the numbers for the whole day first, so by the time it tells me I procrastinated, I already know.

## What I still don't know

I can't say that stress makes me procrastinate. It could easily be the other way round, because a list of unfinished work is stressful too. Maybe they feed each other. It's also only me, so your bad days may look completely different.

If I did it again, I would write down deadlines and exams. A big exam could explain a stressful day and a wasted one at the same time. I remember when my midterms were, but my log has no idea.

The full tests are in the [final analysis](notebooks/final_analysis.ipynb), and the [README](README.md) explains the data.
