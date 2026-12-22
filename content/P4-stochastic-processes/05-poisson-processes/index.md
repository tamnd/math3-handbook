---
title: Poisson processes
---

Clarke divided $144$ square kilometres of south London into $576$ squares of a quarter of a square kilometre each. He counted the flying bombs that hit each square [@clarke1946]. There were $537$ hits, so a square has $\lambda = 537/576 \approx 0.9323$ hits on average. The table compares the counts with $576 \, e^{-\lambda} \lambda^k / k!$, the numbers that the Poisson law of mean $\lambda$ predicts.

| hits $k$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ or more |
| --- | --- | --- | --- | --- | --- | --- |
| squares observed | $229$ | $211$ | $93$ | $35$ | $7$ | $1$ |
| squares predicted | $226.74$ | $211.39$ | $98.54$ | $30.62$ | $7.14$ | $1.57$ |

::: figure fig:ppp-opening {fig=p4-ppp-opening width=1.0}
The squares of south London with $k$ hits, observed by Clarke and predicted by the Poisson law of mean $0.9323$.
:::

One number, the mean, predicts six classes to within six squares (@fig:ppp-opening). The squares are a choice of Clarke, and the bombs know nothing of them. So a model should give a Poisson count in every region, not only in his squares. Is there a random set of points with this property, for a given mean in each region? Is there only one? This chapter answers yes to both questions, on the line, in the plane and on every Polish space.

## Goals

After this chapter you can:

- construct and simulate a Poisson point process with a given σ-finite intensity;
- restrict, merge, map, thin and mark Poisson processes, and find the new intensities;
- compute the mean, the variance and the characteristic function of a sum over the points;
- fit a rate that changes with time to dates of events;
- describe compound Poisson processes as Lévy processes, and compute a ruin probability;
- test Poisson counts on data, and say what the test leaves open.

## Prerequisites

From P1 you need the Poisson, exponential and gamma laws (Chapters 5 and 6), and from N6 σ-finite measures, image measures, the convergence theorems and Tonelli's theorem (Chapters 2, 4, 6 and 7). From P3 you need independence, the strong law, characteristic functions, kernels, stopped martingales and the Poisson process on the line (Chapters 3, 4, 6, 9, 10 and 12). Chapter 1 of this volume gives the finite-dimensional distributions of a process and independent families.
