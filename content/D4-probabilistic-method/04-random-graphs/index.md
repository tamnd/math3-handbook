---
title: Random graphs G(n, p) and their first thresholds
---

Join each pair of 100 vertices by an edge with probability $p$, independently. For $p = 0.005$ you see short paths and many vertices with no edge, and for $p = 0.06$ the graph is connected. @fig:gnp-opening shows four steps between. At which density does a random graph become connected, and what happens on the way?

::: figure fig:gnp-opening {fig=d4-gnp-opening width=1}
$G(100, p)$ for four values of $p$, from one uniform number on each pair (seed 1), so each graph contains the one before it. The largest component (accent color) has 8, 76, 95 and 100 vertices.
:::

For $p = (\ln n + c)/n$, the probability that $G(n, p)$ is connected tends to $e^{-e^{-c}}$, and the last obstacle is a vertex with no edge. Earlier, at $p = c/n$, the shape changes: for $c < 1$ all components are small, and for $c > 1$ a giant component holds a fraction $\beta(c)$ of the vertices.

The tools are the first moment method, the variance, coupling and branching processes.

## Goals

After this chapter you can:

- move a monotone property between $G(n, p)$ and $G(n, m)$;
- prove that each monotone property has a threshold function;
- find the threshold of a fixed graph $H$ from $m(H)$;
- prove the sharp threshold $\ln n / n$ of connectivity;
- prove that $G(n, c/n)$ has small components for $c < 1$ and a giant component for $c > 1$;
- sample $G(n, p)$ in time $O(n + pn^2)$ and measure its components;
- prove that the countable random graph is the Rado graph.

## Prerequisites

From D1 and P1, as recalled in Chapter 1: @thm:linearity-expectation-finite and @thm:markov-inequality. From P1: @thm:chebyshev-inequality, the [[binomial-distribution|binomial]] and [[poisson-distribution|Poisson]] laws, @thm:poisson-limit and @thm:chernoff-bound. Also from P1: [[coupling|coupling]] (@def:coupling), @thm:borel-cantelli-second and [[branching-process|branching processes]] (@thm:extinction-probability). From D1 and D3: [[connected-component|components]], [[tree|trees]], @thm:cayley-formula and @thm:bonferroni. Chapter 2 counted short cycles (@prop:altr-short-cycles).
