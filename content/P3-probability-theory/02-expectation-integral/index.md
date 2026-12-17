---
title: Expectation as an integral and the convergence theorems
---

Let $U$ be uniform on $(0, 1)$ and put $X_n = n \, \mathbf{1}\{U < 1/n\}$. For each $n$ the mean is $\mathbb{E}[X_n] = n \cdot \frac1n = 1$. For each fixed $U > 0$, $X_n = 0$ as soon as $n > 1/U$, so $X_n \to 0$ almost surely. The limit has the mean $0$, and the means of the $X_n$ stay at $1$. @fig:pexp-opening shows where the mass goes. Each $X_n$ is a block of area $1$ that gets taller and thinner, and in a simulation the fraction of points with $X_n > 0$ falls like $1/n$ while the sample mean stays near $1$.

::: figure fig:pexp-opening {fig=p3-pexp-opening width=1.0 panels=2}
The spikes $X_n = n \, \mathbf{1}\{U < 1/n\}$. (a) As functions on the sample space $(0, 1)$, $X_2$, $X_4$ and $X_8$ are blocks of area $1$. (b) On $4000$ simulated points with seed $1$, the fraction of points where $X_n > 0$ falls like $1/n$, and the sample mean of $X_n$ jumps about the level $1$.
:::

So a limit of random variables and a limit of their means can disagree. This chapter says when they agree. The expectation of P1 is the integral of N6 against the probability, so the monotone and dominated convergence theorems of N6 apply at once. The new idea for probability is uniform integrability: a family of random variables is uniformly integrable when no part of its mean escapes to large values, as it does for the spikes. With it, Vitali's theorem says exactly when convergence in probability gives convergence of the means.

The chapter has four more tools. The change of variables formula computes a mean either on the sample space or against the law. The inequalities of Markov, Jensen, Hölder and Lyapunov compare moments. The four modes of convergence of P1 and N6 meet in one diagram, with a counterexample for each arrow that fails. Finally, a density $Z$ turns one probability into another one, and a fair coin becomes a biased coin; Chapter 8 uses this to study rare events. A Go package computes each example with fixed seeds.

## Goals

After this chapter you can:

- compute a mean as an integral over the sample space or against the law, and prove the change of variables formula by the standard machine;
- use the inequalities of Markov, Chebyshev, Jensen, Hölder and Lyapunov, and the tail formula for the mean;
- decide whether limits and expectations can be exchanged, with monotone or dominated convergence or with uniform integrability;
- test a family for uniform integrability by its tail means, by a bound in $L^p$ or by the criterion of de la Vallée-Poussin;
- draw the diagram of the modes of convergence, with a counterexample for each arrow that fails;
- change the probability with a density and compute means under the new probability.

## Prerequisites

From P1 you need the expectation and its inequalities (Chapter 4) and the three modes of convergence (Chapter 10). From N6 you need the integral (Chapter 5), the convergence theorems and uniform integrability (Chapter 6), Tonelli's theorem (Chapter 7) and the $L^p$ spaces with the inequalities of Hölder and Jensen (Chapter 8). @sec:pexp-change-measure recalls the Radon-Nikodym theorem of N6, Chapter 9. From Chapter 1 you need random variables, their laws and the quantile transform.
