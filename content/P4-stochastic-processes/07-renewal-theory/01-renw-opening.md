---
title: Replacing light bulbs
---

A lamp burns day and night. When its bulb fails, a new one is put in at once. The lifetimes of the bulbs are independent and have one law, with a mean of 2 thousand hours. How many bulbs does the lamp need in ten years, that is in $87.6$ thousand hours? And if you look at the lamp on some day, how old is the bulb that burns there, and how long will it still burn?

We measure the time in thousands of hours, and we give the lifetimes the [[gamma-distribution|gamma law]] with the shape $2$ and the rate $1$ (P1, @def:gamma-law). Its density is $x e^{-x}$ and its mean is $2$. @fig:renw-opening shows one simulated lamp. A program ran 200000 such lamps for ten years, from the seed 1, and took means:

| at the time $87.6$ | mean over the lamps |
| --- | --- |
| number of failures | $43.56$ |
| age of the burning bulb | $1.494$ |
| time until it fails | $1.501$ |

The first number is close to $87.6 / 2 = 43.8$, but not equal to it. The other two look wrong. The whole life of the bulb that we find has a mean of about $3$, but the bulbs have a mean life of $2$.

A long life covers more of the time line than a short one, so a look at a fixed time finds a long life more often. P3 met this inspection paradox for the Poisson process (P3, @prop:mkv-inspection), where the lifetimes are exponential. This chapter finds the numbers for every law of the lifetimes.

## Earthquakes as renewals

Any event that comes back with i.i.d. gaps gives the same mathematics. The returns of a Markov chain to a state are such events (@prop:cmc-excursions-iid).

The catalogue of the USGS has 457 earthquakes of magnitude 7 or more in the world from 1990 to 2019 [@usgs2026]. The mean of the 456 gaps is $23.79$ days. If the gaps were exponential, their standard deviation would be equal to the mean, but it is $25.73$ days. Also $36$ gaps are shorter than one day, where the exponential law with this mean expects $18.8$. So a Poisson process is not an exact model of these times: some strong earthquakes come in pairs close together.

A process with i.i.d. gaps of a general law is a larger model. If the gaps are not exponential, the time since the last event matters for the future.

P3 proved that the number of events up to $t$, over $t$, tends to $1/\mu$ for gaps of the mean $\mu$ (P3, @prop:slaw-renewal). We now ask for its mean, for the age and the time to the next event, and for the cost per unit of time if each gap has a cost.

::: check chk:renw-opening
1. A bus comes every 10 minutes exactly. You arrive at a uniform time. What is the mean of the gap that you hit, and what is your mean wait?
2. A second line has gaps of 5 and 15 minutes in turn. You arrive at a uniform time in a period of 20 minutes. Find the mean gap that you hit and your mean wait.
3. The table gives $43.56$ failures on average. Multiply this number by the mean life. Why is the result smaller than $87.6$?
:::
