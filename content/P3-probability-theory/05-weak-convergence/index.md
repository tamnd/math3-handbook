---
title: Weak convergence, tightness and Prokhorov's theorem
---

Toss a coin that shows heads with the probability $0.3$, count the heads in $n$ tosses, and standardize the count. @fig:wconv-opening draws the law of the result for $n = 5$, $20$ and $100$ as a histogram, with the normal density. The bars come closer to the curve, but each law still lives on a lattice of points, and the normal law gives each lattice the probability $0$. So the laws do not converge set by set. They converge in a weaker sense: the mean of each bounded continuous function converges. For $\cos x$, the Go program of this chapter gives the means $0.5989$, $0.6046$ and $0.6062$, and the normal limit is $e^{-1/2} = 0.6065$.

::: figure fig:wconv-opening {fig=p3-wconv-opening width=1.0 panels=3}
The law of a standardized binomial count with $p = 0.3$, drawn as bars of the area $1$, against the standard normal density (dashed). (a) $n = 5$. (b) $n = 20$. (c) $n = 100$. The bars approach the curve, but each law gives its lattice of atoms the probability $1$.
:::

This mode of convergence is the subject of the chapter. P1 defined convergence in distribution on the line through distribution functions. Here it becomes the weak convergence of laws on a metric space, and the two agree on the line. The portmanteau theorem gives five equivalent forms of it, and the continuous mapping theorem passes it through functions. Helly's selection theorem and Prokhorov's theorem decide when a sequence of laws has a convergent subsequence. The answer is tightness: no mass may escape to infinity. Skorokhod's representation turns weak convergence into almost sure convergence on one space, and Slutsky's lemma combines it with convergence in probability. Two distances on laws, those of Lévy and of Kolmogorov, measure how far a law is from its limit.

The Go examples compute exact means under binomial laws, the two distances, and the t statistic of normal samples with a seed $s$ for the generator `rand.New(rand.NewPCG(s, 2026))` of Go. The figure programs use the generator of numpy, so their samples differ from those of the Go examples.

## Goals

After this chapter you can:

- define the weak convergence of laws on a metric space, and show that it is convergence in distribution on the line;
- prove the portmanteau theorem, and find the continuity sets of a law;
- apply the continuous mapping theorem to squares, maxima and other functions of a convergent sequence;
- prove Helly's selection theorem, and explain how mass escapes to infinity;
- decide whether a family of laws is tight, and use Prokhorov's theorem to get convergent subsequences;
- build Skorokhod's representation on the line with the quantile transform, and use it to prove limit theorems;
- apply Slutsky's lemma to the t statistic, and compute the Lévy and Kolmogorov distances between two laws.

## Prerequisites

From P1 you need convergence in distribution (Chapter 10), the central limit theorem with the theorem of de Moivre and Laplace (Chapter 11) and the quantile transform (Chapter 3). From N6 you need the convergence theorems (Chapter 6), and the Riesz representation theorem with the weak convergence of measures (Chapter 12). From Chapters 1 and 2 you need laws, the quantile construction and the modes of convergence with uniform integrability.
