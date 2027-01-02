---
title: Stochastic epidemics
---

Chapter 4 follows an epidemic with differential equations, and one start gives one number of cases. In a real town each infection is a matter of chance. An infected person who recovers before it meets anybody ends the epidemic at once. This chapter lets chance decide each contact and each recovery. Then the final size is a random number, and we ask for its law. In a large town the law splits into two parts. With a probability $q^m$ the epidemic stays small, and otherwise it infects a fraction close to the root $z$ of the final size equation of Chapter 4.

The tools are a few exact constructions and limit theorems. Sellke's construction writes the final size as the first crossing of two random staircases, and gives its exact law by a triangular system. A branching process describes the start, and gives the probability $q$ of a small outbreak, which depends on the whole law of the infectious time. A central limit theorem gives the size of the deviations of a large outbreak. Kurtz's theorem shows why the equations of Chapter 4 hold for large towns over a fixed time. Finally, an infection without lasting immunity dies out in every town, but the mean time grows exponentially with the size of the town. @fig:epst-extinction shows the probability of a major outbreak for two laws with the same $R_0$.

::: figure fig:epst-extinction {fig=c23-epst-extinction width=0.7}
The probability $1 - q$ of a major outbreak from one case, against $R_0$, for an exponential and for a constant infectious time. For the constant time $1 - q$ equals the final fraction $z$ of a major outbreak. Below $R_0 = 1$ both probabilities are 0.
:::

## Goals

After this chapter you can:

- define the standard stochastic epidemic, and prove that Sellke's construction of thresholds and pressure has its law;
- compute the exact law of the final size from a triangular system, and explain why it needs exact fractions;
- prove the threshold theorem: for $R_0 > 1$ a major outbreak has the probability $1 - q^m$ in the limit, and for $R_0 \le 1$ the final size stays bounded in probability;
- compute $q$ for the exponential and the constant laws, and prove that the constant law gives the largest chance of a major outbreak;
- prove a law of large numbers and a central limit theorem for the final size when the first cases are a positive fraction of the town;
- prove Kurtz's theorem for density-dependent Markov chains, with a bound of the order $n^{-1/2}$ on a fixed interval of time;
- compute the mean time to extinction of the SIS chain, and prove that it stays bounded for $\lambda < 1$ and grows exponentially in $n$ for $\lambda > 1$.

## Prerequisites

From Chapter 4 you need the [[sir-model|SIR model]], the [[final-size-equation|final size equation]] and the [[basic-reproduction-number|basic reproduction number]]. From P1 you need the [[exponential-distribution|exponential law]] and [[convergence-in-distribution|convergence in law]]. From P3 you need the [[kolmogorov-strong-law|strong law of large numbers]], [[martingale|martingales]], the [[optional-stopping-theorem|optional stopping theorem]] and [[doob-maximal-inequality|Doob's inequality]]. From P4 you need the [[poisson-point-process|Poisson process]], [[minimal-chain|minimal chains]] in continuous time with their martingales, and the [[branching-process|branching process]] with its [[extinction-probability|extinction probability]], its [[total-progeny|total progeny]] and the [[reed-frost-model|Reed-Frost model]]. From P2 you need the Glivenko-Cantelli theorem, and from N4 [[gronwall-inequality|Grönwall's inequality]].
