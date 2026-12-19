---
title: The Lindeberg-Feller theorem and its relatives
---

Shuffle a deck of $1000$ cards, and follow the cycles of the shuffle: card $1$ goes to the place of card $\pi(1)$. That card goes on to the place of card $\pi(\pi(1))$, and so on until the path closes. How many cycles does a random shuffle have? With seed $1$, the Go program of this chapter shuffles $20\,000$ times and finds the mean $7.4850$. The exact mean is the harmonic number $H_{1000} = 7.4855$, and the standard deviation is $2.4169$. The number of cycles is a sum of $1000$ independent indicators, but they do not have the same law: the $k$-th one is $1$ with the probability $1/k$. @fig:lind-opening shows that its law is close to a normal law all the same.

::: figure fig:lind-opening {fig=p3-lind-opening width=1.0 panels=2}
The number $K_n$ of cycles of a uniform random permutation of $n$ elements. (a) The exact law of $K_{1000}$ (bars), against the normal density with the same mean $7.4855$ and the same standard deviation $2.4169$. (b) The distance $\sup_x \lvert \mathbb{P}(K_n \le x) - \Phi((x - H_n)/s_n) \rvert$ (dots), against $\log_{10} n$, with the ratio $\rho_n = \sum_k \mathbb{E}\lvert I_k - 1/k \rvert^3 / s_n^3$ of @sec:lind-berry-esseen (circles). Both fall slowly, like $1/\sqrt{\log n}$.
:::

The central limit theorem of Chapter 6 needs terms with the same law. This chapter removes that condition. Lindeberg's condition says that no single term carries a fixed part of the variance, and under it the standardized sum is close to normal. Feller proved that the condition is also necessary when each term is small. We give two proofs: one with characteristic functions, and Lindeberg's own proof, which replaces the terms by normal ones, one at a time.

Then we go in three directions. Gaussian vectors and the central limit theorem in $\mathbb{R}^d$ give the law of Pearson's chi-squared statistic, which P1 stated without proof. The Berry-Esseen theorem bounds the error of the normal approximation by $3\rho/(\sigma^3 \sqrt{n})$, and we prove it with a smoothing inequality. Last, when the variance is infinite, sums of Pareto variables need the scale $n^{1/\alpha}$ and converge to stable laws.

The Go examples compute exact laws of sums of independent indicators, Lindeberg's sums for arrays of discrete laws, and exact distances between lattice laws and the normal law. They name a seed $s$ for the generator `rand.New(rand.NewPCG(s, 2026))` of Go. The figure programs use the generator of numpy, so their samples differ from those of the Go examples.

## Goals

After this chapter you can:

- write a sum of independent terms with different laws as a row of a triangular array, and compute Lindeberg's sum $L_n(\varepsilon)$;
- prove the Lindeberg-Feller theorem with characteristic functions, and give Lindeberg's replacement proof;
- decide whether the central limit theorem holds for cycles, records, weighted signs and arrays with one large term;
- work with Gaussian vectors through their characteristic functions, and prove the central limit theorem in $\mathbb{R}^d$;
- prove that Pearson's statistic tends to the chi-squared law with $k - 1$ degrees of freedom;
- prove the Berry-Esseen bound with an explicit constant, and compute the exact error for the binomial law;
- recognize the symmetric stable laws, and prove that sums of Pareto variables converge to them.

## Prerequisites

From P1 you need the central limit theorem and the Berry-Esseen bound as statements (Chapter 11) and the chi-squared statistic (Chapter 13). From D1 you need the cycles of a permutation and the Stirling numbers of the first kind (Chapter 8). From A1 you need symmetric matrices, the spectral theorem and orthogonal projections (Chapters 10 and 12). From Chapter 5 you need weak convergence and the continuous mapping theorem, and from Chapter 6 all of the tools for characteristic functions.
