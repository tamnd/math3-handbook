---
title: "Convergence: drift, minorization and coupling"
---

Chapters 6 and 7 built chains whose laws converge to a target $\pi$. This chapter asks how fast they converge, and how large the error of a chain average is. One function $V$ that decreases on average under the chain, with a minorization on a level set of $V$, answers both questions. Harris's theorem turns the two conditions into a contraction with explicit constants. The Poisson equation and a central limit theorem for martingales then give the central limit theorem for chain averages, the milestone of this volume. @fig:drmc-opening shows one sampler that converges fast on a normal target and slowly on a Cauchy target.

::: figure fig:drmc-opening {fig=c13-drmc-opening width=0.9}
The binned distance $\hat d_n$ of @sec:drmc-opening after $n$ steps of random walk Metropolis from $x_0 = 3$, for the normal target (circles) and the Cauchy target (squares), on a logarithmic scale. The dashed line is the floor $0.0173$ of the estimate. The normal curve falls along a straight line until it meets the floor.
:::

## Goals

After this chapter you can:

- state the geometric drift condition, and check it for AR(1), for countable chains and for random walk Metropolis;
- prove Harris's theorem as a contraction in a weighted total variation distance;
- explain why a drift to a small set is not enough, and why heavy tails exclude a geometric rate;
- solve the Poisson equation of a chain, and prove the central limit theorems for martingales and for chains;
- estimate the asymptotic variance by batch means, and compute an effective sample size.

## Prerequisites

From Chapter 6 you need [[small-set|small sets]] (@def:gssc-small-set), [[doeblin-condition|Doeblin's condition]] with its theorem (@thm:gssc-doeblin) and the AR(1) chain (@prop:gssc-ar1-invariant). From Chapter 7 you need the [[metropolis-hastings-chain|Metropolis-Hastings chain]] (@eq:mhgs-kernel) and the small sets of random walk Metropolis (@prop:mhgs-rwm-irreducible). From P3 you need conditional expectations (@thm:cexp-properties), [[martingale|martingales]] (@def:mart-martingale), the [[lindeberg-feller-theorem|Lindeberg-Feller theorem]] (@thm:lind-lindeberg-feller) and Lévy's continuity theorem (@thm:chf-levy-continuity). From P4 you need the drift of a countable chain (@prop:drift-geometric) and the [[markov-chain-clt|central limit theorem for Markov chains]] (@thm:renw-chain-clt). From P1 you need the [[coupling|coupling]] inequality (@lem:coupling-inequality).
