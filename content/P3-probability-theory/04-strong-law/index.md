---
title: The strong law in general
---

Flip a fair coin for each $k$ and add $+1/k$ for heads and $-1/k$ for tails. @fig:slaw-opening draws twenty such paths. Each path seems to settle at its own value, and the values spread over an interval of width about $5$. Now add $\pm 1/\sqrt{k}$ in place of $\pm 1/k$. These paths do not settle: they keep moving by about a unit or more in each decade of $n$. The Go program of this chapter gives the same picture for each seed. With seed $1$ the first series is $2.7683$ at $n = 10^6$, and the second one has gone from $5.50$ at $n = 10^4$ to $10.83$ at $n = 10^6$.

::: figure fig:slaw-opening {fig=p3-slaw-opening width=1.0 panels=2}
Twenty paths of the partial sums of a series with fair random signs, against $\log_{10} n$ for $n$ up to $10^5$. (a) The terms $\pm 1/k$: each path settles. (b) The terms $\pm 1/\sqrt{k}$: the paths keep moving, and their spread grows like $\sqrt{\log n}$. The signs come from the generator of Python with the seeds $1$ to $20$.
:::

Chapter 3 showed that the event "the series converges" has the probability $0$ or $1$. This chapter decides which value is right, for each series of independent terms. The answer is Kolmogorov's three series theorem. The tool is his maximal inequality, which bounds the largest of the partial sums by the variance of the last one.

A convergent random series also gives the strong law of large numbers. If $\sum_k (X_k - \mu)/k$ converges, then Kronecker's lemma, a fact about real sequences, gives $(X_1 + \cdots + X_n)/n \to \mu$. N6 proved the strong law for i.i.d. variables with a finite mean by Etemadi's method. Here the same law comes out of the series, together with Kolmogorov's strong law for variables with different laws, and with the converse: without a finite mean the averages do not converge. The chapter ends with uses: renewal counts, the empirical distribution function, the entropy of a source and the law of the iterated logarithm. A Go package computes each example with fixed seeds. The Go examples name a seed $s$ for the generator `rand.New(rand.NewPCG(s, 2026))` of Go. The figure programs use the generators of Python and of numpy, so their paths differ from those of the Go examples.

## Goals

After this chapter you can:

- compute the variance of a random series and decide with it whether the series converges;
- prove Kolmogorov's maximal inequality with the first time a path leaves a band, and use Lévy's inequality for symmetric terms;
- prove that a series of independent centred terms with a summable sum of variances converges almost surely;
- state and use the three series theorem, with sufficiency and necessity, for series with signs and with heavy tails;
- prove Kronecker's lemma, and derive Kolmogorov's strong law and the strong law for an i.i.d. sequence with a finite mean by truncation;
- show that the averages of an i.i.d. sequence without a finite mean do not converge;
- apply the strong law to renewal counts, to the empirical distribution function and to the entropy of a source, and state the law of the iterated logarithm.

## Prerequisites

From P1 you need the lemmas of Borel and Cantelli (Chapter 2), Chebyshev's inequality (Chapter 4), the variance of a sum (Chapter 7) and the laws of large numbers (Chapter 10). From N6 you need the convergence theorems (Chapter 6) and the strong law of Etemadi (Chapter 7). From Chapters 2 and 3 you need the tail formula for the mean, independence of blocks and Kolmogorov's 0-1 law.
