---
title: Brownian motion, a first look
---

Toss a fair coin $n$ times, and let $S_k$ be the number of heads minus the number of tails after $k$ tosses. Shrink time by $n$ and space by $\sqrt{n}$: the rescaled walk is $W_n(t) = S_{\lfloor nt \rfloor} / \sqrt{n}$ for $0 \le t \le 1$. The Go function `RescaledWalk` runs $100\,000$ such walks for each $n$ with seed $9$.

| $n$ | $\operatorname{Cov}\big(W_n(\frac12), W_n(1)\big)$ | $\mathbb{P}\big(\max_{t \le 1} W_n(t) \ge 1\big)$ |
| --- | --- | --- |
| $10$ | $0.4993$ | $0.2254$ |
| $100$ | $0.4998$ | $0.3175$ |
| $1000$ | $0.5014$ | $0.3115$ |

The covariance is $\frac12$ for each $n$, since $\operatorname{Cov}(S_j, S_k) = \min(j, k)$. The chance that the walk reaches the height $1$ tends to $0.3173$, but slowly and unevenly. The walk must reach the lattice point $\lceil \sqrt{n} \rceil$. This is $4 > 3.16$ for $n = 10$ and $32 > 31.6$ for $n = 1000$, which pushes these two values down, while for $n = 100$ the level is exactly $10$. The exact values from @thm:brown-walk-reflection are $0.2266$, $0.3197$ and $0.3118$, and the table differs from them by the random error. @fig:brown-opening draws one walk for each $n$.

::: figure fig:brown-opening {fig=p3-brown-opening width=1.0 panels=3}
Three simple random walks rescaled to $W_n(t) = S_{\lfloor nt \rfloor} / \sqrt{n}$ on $[0, 1]$, from numpy seed $1$. (a) With $n = 10$ the steps are plain. (b) With $n = 100$ the path is a fine zigzag. (c) With $n = 10\,000$ no step is visible, and the path looks like a rough continuous curve.
:::

Does the rough curve exist as a random continuous function? Which numbers describe its law, and why is the limit $0.3173 = 2\big(1 - \Phi(1)\big)$? This chapter answers these questions. It defines Brownian motion by its covariance $\min(s, t)$, builds it by Lévy's method, and proves that its paths have the quadratic variation $t$ and a derivative nowhere. Martingales of Chapters 10 and 11 then give its exit probabilities, and the reflection principle gives the law of its maximum.

The Go examples name a seed $s$ for the generator `rand.New(rand.NewPCG(s, 2026))` of Go. The figure programs use the generator of numpy, so their samples differ from those of the Go examples.

## Goals

After this chapter you can:

- find the limits of the finite-dimensional laws of rescaled random walks, and describe a Gaussian process by its mean and its covariance;
- define Brownian motion by its covariance or by its increments, and build it by Lévy's construction with Schauder functions;
- check the scaling, shift and time inversion of Brownian motion on covariances, and prove that $B_t / t \to 0$;
- prove that the paths have the quadratic variation $t$, unbounded variation and no derivative at any point;
- use the martingales $B_t$, $B_t^2 - t$ and $e^{\theta B_t - \theta^2 t / 2}$ to find exit probabilities and mean exit times;
- find the law of the maximum of a walk by the reflection principle, and simulate Brownian paths with a known bias.

## Prerequisites

From P1 you need the normal law (Chapter 6), the simple random walk and the gambler's ruin (Chapter 12), and the first lemma of Borel and Cantelli (Chapter 2). From D1 you need the reflection principle for lattice paths (Chapter 3). From N3 you need uniform convergence and the M-test (Chapter 7), and the function of Weierstrass (Chapter 9). From N6 you need the π-λ theorem (Chapter 2), the monotone and dominated convergence theorems (Chapter 6) and Tonelli's theorem (Chapter 7). From this volume you need Kolmogorov's extension theorem (Chapter 3), the strong law (Chapter 4), the mapping theorem and Prokhorov's theorem (Chapter 5), the Cramér-Wold device (Chapter 6) and Gaussian vectors (Chapter 7). You also need conditional expectation (Chapter 9), optional stopping and Doob's inequalities (Chapter 10), martingale convergence (Chapter 11) and the canonical chain (Chapter 12).
