---
title: Growth of a single population
---

In 1920 two scientists drew a curve through three census counts of the United States and read off a limit to the growth of the country. Fifty years later the census passed their limit. This chapter asks what such a curve can and cannot tell you. It takes one species in one place, and it lets the rate of growth depend on the size of the population, on the season, on the past, or on chance.

Each model of the chapter has one number or one curve that decides its fate. For the logistic equation it is the carrying capacity $K$. For a harvest it is the largest yield $rK/4$. For an insect outbreak it is a fold curve with a cusp. For a population with separate generations it is the growth rate $r = 2$, and for a population with a delay it is the product $r\tau$. For a population of a few individuals it is the ratio of the death rate to the birth rate (@fig:popu-census shows the first of these numbers).

::: figure fig:popu-census {fig=c23-popu-census width=0.8}
The census counts of the United States from 1790 to 1990, in millions, and the logistic curve through the counts of 1790, 1850 and 1910. The dashed line is the limit $K = 197.27$ of the curve. Counts from [@census2002, page A-1].
:::

## Goals

After this chapter you can:

- fit a logistic curve to three counts, and say what its limit means and what it leaves out;
- prove that a per capita growth rate that falls with the size gives a stable carrying capacity, and handle an Allee threshold;
- compare a fixed quota with a fixed effort in a fishery, and compute how fast a fishery with too large a quota collapses;
- find the fold curve and the cusp of the spruce budworm model, and explain an outbreak as a jump between two equilibria;
- prove that a logistic population in a periodic environment has one periodic solution that attracts all others;
- prove global stability for the Ricker map up to $r = 2$ and for Hutchinson's delay equation up to $r\tau = 1$;
- compute the probability that a small population dies out, and its mean time to extinction.

## Prerequisites

From N4 you need the [[phase-line|phase line]] of an [[autonomous-equation|autonomous equation]] (Section 1.5) and the existence of solutions with Picard and Lindelöf. From N10 you need the [[flip-bifurcation|flip bifurcation]] of a map. From P4 you need the [[continuous-time-markov-chain|continuous-time Markov chain]], its explosion and its [[kolmogorov-backward-equation|backward equation]] (Chapter 6), and from P1 the gambler's ruin. The [[logistic-equation|logistic equation]] of N1 is the first example.
