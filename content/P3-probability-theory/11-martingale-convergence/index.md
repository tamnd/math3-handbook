---
title: Martingale convergence
---

An urn holds one red and one blue ball. We draw a ball, and put it back with one more ball of its colour. The fraction $M_n$ of red balls after $n$ draws is a martingale (@ex:mart-polya). The Go function `PolyaPath` runs five urns with seed $1$.

| run | $M_{10}$ | $M_{100}$ | $M_{1000}$ | $M_{10^4}$ | $M_{10^5}$ |
| --- | --- | --- | --- | --- | --- |
| $1$ | $0.1667$ | $0.1961$ | $0.1248$ | $0.1181$ | $0.1253$ |
| $2$ | $0.7500$ | $0.6176$ | $0.5369$ | $0.5442$ | $0.5438$ |
| $3$ | $0.0833$ | $0.0980$ | $0.0858$ | $0.0929$ | $0.0893$ |
| $4$ | $0.9167$ | $0.6471$ | $0.6886$ | $0.6743$ | $0.6746$ |
| $5$ | $0.5000$ | $0.5000$ | $0.4970$ | $0.4971$ | $0.4954$ |

Each run settles, but at a different value. The early draws decide the limit, and the later draws change it less and less. @fig:mconv-opening shows twenty runs and the law of the limit.

::: figure fig:mconv-opening {fig=p3-mconv-opening width=1.0 panels=2}
Pólya's urn from one red and one blue ball, from numpy seed $1$. (a) The fraction $M_n$ of red balls in twenty urns, for $n \le 2000$. (b) A histogram of $M_{2000}$ in $10\,000$ urns, with the uniform density.
:::

Does each run converge, and why? This chapter proves that a martingale bounded in $L^1$ converges almost surely. The proof counts how often a path crosses an interval. Then we ask when the limit also holds in mean, and we get Lévy's theorems on growing information, the 0-1 laws again, a third proof of the strong law and Kakutani's theorem on product measures.

The Go examples name a seed $s$ for the generator `rand.New(rand.NewPCG(s, 2026))` of Go. The figure programs use the generator of numpy, so their samples differ from those of the Go examples.

## Goals

After this chapter you can:

- count the upcrossings of a path, and bound their mean for a submartingale;
- prove that a submartingale bounded in $L^1$ converges almost surely, and apply this to urns, random walks and branching processes;
- decide whether a martingale converges in $L^1$ or in $L^p$, and use uniform integrability for optional stopping;
- prove that $\mathbb{E}[X \mid \mathcal{F}_n]$ tends to $\mathbb{E}[X \mid \mathcal{F}_\infty]$, and derive Lévy's and Kolmogorov's 0-1 laws;
- prove the strong law of large numbers with a backward martingale;
- decide whether two infinite product laws are equivalent or singular.

## Prerequisites

From P1 you need branching processes (Chapter 9). From N6 you need the convergence theorems (Chapter 6), the Radon-Nikodym theorem (Chapter 9) and Lebesgue's differentiation theorem (Chapter 10). From this volume you need uniform integrability and Vitali's theorem (Chapter 2), the 0-1 laws (Chapter 3), conditional expectations (Chapter 9) and martingales with optional stopping and Doob's inequalities (Chapter 10).
