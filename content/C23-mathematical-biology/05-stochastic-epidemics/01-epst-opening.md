---
title: The same epidemic ten thousand times
---

An infected person comes to a town of 1 000 people, and nobody in the town is immune. The town and its infection are invented. As in @sec:sirm-opening, an infected person stays infectious for a random time, and the [[basic-reproduction-number|basic reproduction number]] is $R_0 = 2$. How many people of the town are infected before the epidemic ends? Chapter 4 gives one number. This chapter asks for the law of the number.

## The rules of the game

We take the mean infectious time as the unit of time. An infectious person stays infectious for a time with the exponential law of mean 1. During this time it meets each other person of the town at the rate $2/1000$, independently of all other meetings. A meeting with a susceptible person infects that person, who is then infectious in the same way. A meeting with a person who is infected or recovered has no effect. A recovered person is immune for good, and nobody enters or leaves the town.

At the start all 1 000 people are susceptible, so the first person meets susceptible people at the total rate $1000 \cdot 2/1000 = 2$, and it stays infectious for a mean time 1. So it infects 2 people on average, which is the meaning of $R_0 = 2$. @sec:epst-sellke states these rules as a definition.

A computer can play the game many times. The program of @sec:epst-sellke plays it $10\,000$ times, with the generator PCG of the Go library started from the seed $(1000, 2)$. It records the final number of infected people of the town in each run, without the first person.

## What the runs show

The results fall into two groups with nothing between them.

- In $5\,088$ runs the epidemic ends with at most 44 infected people. The mean of these runs is $1.010$.
- In $4\,912$ runs it ends with between 656 and 886 infected people. The mean of these runs is $795.9$.
- No run ends with a number between 45 and 655.

@fig:epst-histogram shows the $10\,000$ final sizes in bins of width 20. The first bin, from 0 to 19, holds $5\,076$ runs, and the next two bins hold 12 more. The large runs form a hump around 800.

::: figure fig:epst-histogram {fig=c23-epst-histogram width=0.8}
The final sizes of $10\,000$ runs of the epidemic in the invented town of 1 000 people, with $R_0 = 2$ and exponential infectious times, in bins of width 20. The bar at the left holds $5\,076$ runs. The dashed line is at $1000 z = 797$, where $z$ is the root of $1 - z = e^{-2 z}$.
:::

Chapter 4 sees only the hump. The [[sir-model|SIR model]] of @sec:sirm-final-size with $R_0 = 2$ and a small start gives the final fraction $z$ of infected people as the root in $(0, 1)$ of the [[final-size-equation|final size equation]] $1 - z = e^{-2 z}$, so $z = 0.7968$. This gives 797 people, close to the mean $795.9$ of the large runs. But the differential equation has no chance in it. It cannot say that in about one half of the runs the infection dies out at once.

## Why one half of the runs end early

At the start the infection depends on a few people, and chance decides. The first person meets susceptible people at the rate 2 and recovers at the rate 1. The first of these two events is a recovery with the probability $1/(1 + 2) = 1/3$. So with the probability $1/3$ the first person infects nobody, and the epidemic ends with 0 cases. Even after one or two new cases, all infected people may recover before they pass the infection on.

While few people are infected, nearly everybody they meet is susceptible, so each infected person starts its own small epidemic, independently of the others. The number of cases then grows like a branching process of P4, in which each person has a random number of children with the mean $R_0 = 2$. Such a process dies out with a probability $q < 1$, and @sec:epst-threshold shows that here $q = 1/R_0 = 1/2$. This is the share of the small runs. The observed share $0.5088$ differs from $1/2$ by $1.76$ standard errors, since one standard error is $\sqrt{0.25/10\,000} = 0.005$.

If the infection survives the first cases, it meets a town that is still almost fully susceptible. Then it grows until the count of cases is of the order of the size of the town, and the law of large numbers takes over. The final fraction is then near the root $z$ of the same equation as in Chapter 4.

## The questions of the chapter

The runs raise the questions that the chapter answers.

- What is the exact law of the final size in a town of $n$ people? @sec:epst-sellke gives a construction of the epidemic in which the final size is a simple function of independent numbers, and @sec:epst-exact-law computes its law.
- Why does the final size split into two groups as the town grows, and with which probabilities? @sec:epst-threshold proves this, and shows that the probability of a small outbreak depends on the law of the infectious time, while $z$ does not.
- How large are the deviations of a large outbreak from $n z$? @sec:epst-final-size-clt gives a normal law.
- Why does the equation of Chapter 4 describe a large epidemic over time? @sec:epst-kurtz proves a law of large numbers for Markov chains.
- What happens when recovered people can be infected again? @sec:epst-sis shows that the infection dies out in every town, but after a time that grows exponentially with the size of the town.

::: pitfall pit:epst-mean (The mean of all runs)
The mean of all $10\,000$ final sizes is $391.5$, and no run ends near it. A report that gives only this mean describes an epidemic that never happens. Give the probability of a large outbreak and the mean size of a large outbreak as two numbers.
:::

::: check chk:epst-opening
1. Why is the probability that the first person infects nobody equal to $1/3$? Which number replaces it if the first person is infectious for the fixed time 1?
2. The observed share of small runs is $0.5088$. How many standard errors is this away from $1/2$?
3. The mean of the large runs is $795.9$, and $1000 z = 796.8$. Why do you expect the two numbers to be close, and why need they not be equal?
:::
