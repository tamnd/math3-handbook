---
title: A town of ten thousand
---

An infection comes to a town of 10 000 people. One person is ill on day 0, and nobody is immune. An ill person stays infectious for a week on average and meets enough people to infect 2 others in that time, if all of them can catch it. After the illness a person is immune for good. The town and its infection are invented. How many people are infected before the epidemic ends?

## A first guess

One case makes 2 new cases while all are susceptible. When only the fraction $s$ of the town can still catch the infection, one case makes $2 s$ new cases on average. So the number of ill people grows while $s > 1/2$ and falls when $s < 1/2$. A first guess says that the epidemic ends when half of the town was infected, that is after 5 000 cases.

## What the model says

The model of this chapter follows three fractions of the town. The fraction $s(t)$ can still be infected, the fraction $i(t)$ is ill and infectious, and the fraction $r(t)$ has recovered. With the rates $\beta = 2/7$ and $\gamma = 1/7$ per day it reads
$$ s' = - \beta s i , \qquad i' = \beta s i - \gamma i , \qquad r' = \gamma i , $$
with $s(0) = 0.9999$, $i(0) = 0.0001$ and $r(0) = 0$. Here $1/\gamma = 7$ days is the mean time of the illness, and $R_0 = \beta/\gamma = 2$ is the number of cases that one case makes in a town without immunity, the [[basic-reproduction-number|basic reproduction number]]. @sec:sirm-final-size gives the reasons for these equations. The numbers below come from a numerical solution with the method of Runge and Kutta.

| Day | 0 | 20 | 40 | 60 | 80 | 100 | 120 | 150 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $s$ | 0.9999 | 0.9966 | 0.9444 | 0.5818 | 0.2781 | 0.2165 | 0.2056 | 0.2033 |
| $i$ | 0.0001 | 0.0017 | 0.0270 | 0.1474 | 0.0820 | 0.0184 | 0.0035 | 0.0003 |

@fig:sirm-town shows the three fractions. For a long time almost nothing happens. Then, in about seven weeks, most of the town falls ill. The fraction $s$ tends to $s_\infty = 0.20315$, so about 7 968 people are infected in the end. @thm:sirm-final-size shows that $s_\infty$ is the root of an equation with no time in it. On day 63.5 the number of ill people has its peak, about 1 535 people at the same time.

::: figure fig:sirm-town {fig=c23-sirm-town width=0.7}
The invented town with $R_0 = 2$ and $1/\gamma = 7$ days. The fractions $s$ (susceptible), $i$ (ill) and $r$ (recovered) against the time in days. The dashed line is $s = 1/2$. The curve $i$ has its peak at the time when $s$ crosses it.
:::

## Why the epidemic passes one half

The first guess is right about the turn. At the peak of $i$ we have $i' = 0$, so $\beta s = \gamma$ and $s = 1/2$. Half of the town has been infected at that moment. But the epidemic does not stop there. About 1 535 people are ill on day 63.5, and each of them still infects one person on average while $s$ is near $1/2$. The number of ill people falls slowly, and until it reaches 0 the infection goes on. After the peak, $s$ falls from $0.5$ to $0.2032$, so about 2 968 more people are infected. This excess over the threshold is the overshoot, which @sec:sirm-final-size defines.

The level $s = 1/2$ has a second meaning. Suppose that before day 0 half of the town was made immune. Then one case makes $2 \cdot 1/2 = 1$ new case on average, and the infection cannot grow. @sec:sirm-heterogeneity calls the number $1 - 1/R_0$ the herd immunity threshold. An epidemic passes this threshold and ends far above it, at $1 - s_\infty = 0.797$.

The chapter answers the questions that the town raises.

- Is the final size a property of the number $R_0$ only, or does it depend on the law of the time of the illness? @sec:sirm-final-size and @sec:sirm-kermack-mckendrick show that it depends only on the number.
- The growth rate at the start can be measured in the first weeks. How does it give $R_0$? @sec:sirm-growth-rate shows that the answer depends on the law of the time between two cases.
- What happens when births bring new susceptible people? @sec:sirm-endemic shows that the infection then settles at a fixed level.
- How do groups with different contacts, or people with different risks, change the answers? @sec:sirm-next-generation, @sec:sirm-groups and @sec:sirm-heterogeneity show this.

::: pitfall pit:sirm-turn-not-end (The turn is not the end)
The level $s = 1/R_0$ is the point where the number of ill people stops growing. It is not the point where the infection stops. An intervention that holds the infection near this level and then ends lets a new overshoot follow.
:::

::: check chk:sirm-opening
1. Take the town with $R_0 = 3$. At which value of $s$ does $i$ have its peak?
2. In the table, $s$ falls by $0.3626$ from day 40 to day 60. Use $s' = -\beta s i$ to explain why it falls so much faster then than from day 0 to day 20.
3. In the town, which fraction of all infections takes place after the peak?
:::
