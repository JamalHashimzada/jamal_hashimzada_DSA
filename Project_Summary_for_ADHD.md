# Project Summary for ADHD

Most people who procrastinate have a theory about why. Too much phone, not enough sleep, no discipline. I wanted to check mine, so for six weeks I kept a log of my own days and then used it for my DSA 210 project. This is the short version, without the statistics.

![Every day's procrastination score compared with my average, with the worst day on 14 March and the best on 8 April](figures/summary_days.png)

## How it worked

I wrote down how long I slept and studied, how much time went to my phone, what I planned to do, what I really did, and how stressed I was. At the end of the day I gave myself a procrastination score. Low meant I was productive. High meant most things had been moved to tomorrow.

It's a strange kind of experiment, because the scientist and the lab rat are the same person. I was also a generous judge. On my best day of the whole project I finished one task out of three and gave myself a perfect score.

## My to-do lists were too optimistic

I planned almost twice as much as I finished, and there wasn't a single day in the log when I got through the whole list.

So even my good days look like failures on paper. The person who writes my lists is very ambitious, and he never has to do any of it.

## The phone won, but only just

![125 hours on social media and 105 hours studying](figures/summary_hours.png)

Social media got more of my time than studying did.

It would be easy to stop here and blame the phone. My days with more social media did tend to be worse. One of my tests found a link and a stricter one couldn't confirm it, so I'd call it a maybe. Part of it is also my own fault, because being distracted was one of the things I looked at when I scored the day.

## Bad days weren't lazy days

![Study time is almost the same on the best and worst days, while stress is higher on the worst days](figures/summary_best_worst.png)

This is the most surprising part of the project. I took my best days and my worst days and put them next to each other. I had studied for about the same time on both.

What changed was stress. On the worst days it was clearly higher, and it followed my score more closely than any other habit in the log.

I also slept a bit less on the bad days, but with only six weeks of data I can't be sure that it means something.

## A bad day didn't ruin the next one

I also checked if procrastination carries over, so that one lost day pulls the next one down with it. I found no sign of that. A terrible day told me nothing about how tomorrow would go, and neither did a great one.

## The mistake in my first version

In my first notebook the computer read some of my dates the American way, with the month first. The 4th of March became the 3rd of April, and nearly half of the log ended up on the wrong day. Nothing crashed and the charts looked fine.

It mattered when I compared weekends with weekdays, because almost half of the "weekend" days weren't weekends. With the dates fixed, my weekends do look worse than my weekdays, though I'd need a longer log to be certain.

## Teaching a computer to judge me

![The model's guess and my real score for each of the last 21 days](figures/summary_model.png)

At the end I trained a small model to guess my score from my sleep, studying, phone time and stress that day. It only learned from days that had already happened. The longer the line in the chart, the more it got me wrong. Overall it did better than guessing my average every time.

I also tried two more complicated models. Both did worse than the simple one, and one of them did worse than guessing my average.

It needs the numbers for the whole day first, so by the time it tells me I procrastinated, I already know.

## What I still don't know

I can't say that stress makes me procrastinate. It could easily be the other way round, because a list of unfinished work is stressful too. Maybe they feed each other. It's also only me and only six weeks, so your bad days may look completely different.

If I did it again, I would write down deadlines and exams. A big exam could explain a stressful day and a wasted one at the same time, and my log has no idea when I had one.

The full tests are in the [final analysis](notebooks/final_analysis.ipynb), and the [README](README.md) explains the data.
