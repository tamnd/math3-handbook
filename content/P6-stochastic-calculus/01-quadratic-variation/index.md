---
title: Quadratic variation and continuous semimartingales
---

Cut a Brownian path on $[0, 1]$ into many small pieces, square the increments and add them up. The sum is close to $1$, and it stays close to $1$ when you cut finer. For a smooth function the same sum tends to $0$. This chapter shows that the first behaviour is the rule for a large class of random processes, the continuous local martingales, and that the limit of the sums is a process $\langle M \rangle_t$, the bracket. The bracket is the clock of stochastic calculus: Chapter 2 builds the stochastic integral with it, and Chapter 4 shows that a continuous local martingale is a Brownian motion run with the clock $\langle M \rangle_t$.

@fig:qvs-partition shows such a cut into a few pieces.

::: figure fig:qvs-partition {fig=p6-qvs-partition width=0.95}
A Brownian path on $[0, 1]$ and the partition into $8$ equal pieces. The vertical bars are the increments $B_{t_k} - B_{t_{k-1}}$, and the dashed polygon joins the points of the path above the partition. The sums of the chapter add the squares of the bars, or their lengths.
:::

The tools come first: processes of finite variation, against which one integrates path by path, and local martingales, which are martingales up to a sequence of stopping times. The bracket theorem, the covariation and the space $\mathbb{H}^2$ follow. The chapter ends with the semimartingales, the processes for which Chapter 2 defines the integral, and with one process with jumps, where the two natural brackets differ.

## Goals

After this chapter you can:

- decide whether a process is of finite variation, progressive, a local martingale or a continuous semimartingale;
- localize a continuous local martingale and use the localization to prove facts about it;
- find the bracket of a continuous local martingale from a martingale of the form $M_t^2 - A_t$, and the covariation of two of them;
- use the inequality of Kunita and Watanabe and the identity $\mathbb{E}[M_\infty^2] = \mathbb{E}[M_0^2] + \mathbb{E}[\langle M \rangle_\infty]$;
- split a continuous semimartingale into its two parts and compute its bracket;
- explain why the bracket of the compensated Poisson process has two versions.

## Prerequisites

From P3 you need conditional expectation, martingales in discrete time with Doob's inequalities (Chapter 10), and [[brownian-motion|Brownian motion]] with its quadratic variation (Chapter 13). From P4 you need martingales in continuous time, the [[usual-conditions|usual conditions]], [[stopping-time|stopping times]], optional stopping and Doob's inequalities in continuous time (Chapter 12), and the infinite variation of Brownian paths (Chapter 11). From N3 you need functions of [[bounded-variation|bounded variation]] and the Stieltjes integral (Chapter 12), and from N6 the spaces $L^p$ and the Lebesgue-Stieltjes measure. @sec:qvs-h2 uses the Hilbert spaces of N7. @sec:qvs-poisson uses the [[poisson-process|Poisson process]] of P3, Chapter 12.
