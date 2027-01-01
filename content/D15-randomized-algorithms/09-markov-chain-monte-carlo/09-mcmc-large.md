---
title: Chains on large spaces
---

Metropolis and his coworkers did not sample colourings. They sampled the positions of $224$ hard discs in a square on the MANIAC computer at Los Alamos [@metropolis1953]. The rule of @def:mcmc-metropolis works for a law with a density $g$ on $\mathbb{R}^d$ in the same way. From $x$, propose $y = x + Z$ with a symmetric law for $Z$, and accept $y$ with the chance $\min(1, g(y)/g(x))$. Hastings allowed proposals that are not symmetric [@hastings1970]. On such a space there is no finite list of states and no coupling that meets in one step, so the tools of this chapter change. A common tool is a function $V \ge 1$ that the chain pulls down outside a finite set, as in the geometric drift of P4 (@prop:drift-geometric). It gives convergence at a geometric rate, with constants that are often not explicit.

The chains of this chapter give samples. Chapter 10 turns samples into counts: an almost uniform sampler for colourings or matchings gives an estimate of their number.

::: check chk:mcmc-large

1. For the density $g(x) = e^{-x^2/2}$ on $\mathbb{R}$ and a proposal $y = x \pm 1$ with the chance $\frac12$ each, what is the chance to accept a move from $x = 0$ to $y = 1$?
:::
