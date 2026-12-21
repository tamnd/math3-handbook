---
title: Random graphs G(n, p) and their first thresholds
---

Take 100 vertices and join each pair by an edge with probability $p$, independently. For $p = 0.005$ you see a few short paths and many vertices with no edge. For $p = 0.06$ the graph is connected. @fig:gnp-opening shows four steps between these values, and it raises the question of this chapter: at which density does a random graph become connected, and what happens to it on the way?

::: figure fig:gnp-opening {fig=d4-gnp-opening width=1}
The random graph $G(100, p)$ for four values of $p$, drawn with one uniform number on each pair, so that each graph contains the one before it. The edges of the largest component are in the accent color. Its size goes from 8 to 76, 95 and 100 vertices. The last graph has 313 edges and is connected.
:::

The answer has a sharp form. Let $p = (\ln n + c)/n$. As $n \to \infty$, the probability that $G(n, p)$ is connected tends to $e^{-e^{-c}}$. So connectivity appears in a window of width $O(1/n)$ around $\ln n / n$, and the last obstacle to connectivity is a single vertex with no edge. Much earlier, at $p = c/n$, the graph changes its shape. For $c < 1$ all components are small trees and graphs with one cycle. For $c > 1$ one giant component holds a fixed fraction $\beta(c)$ of the vertices.

This chapter proves that every monotone property has a threshold, finds the thresholds of subgraphs, of connectivity and of the giant component, and ends with the infinite random graph. The tools are the first moment method of Chapter 1, the variance as in Chapter 3, coupling, and branching processes.

## Goals

After this chapter you can:

- define the models $G(n, p)$ and $G(n, m)$, and move a monotone property from one model to the other;
- prove that $\mathbb{P}_p(Q)$ grows with $p$ for a monotone property $Q$, and that each such property has a threshold function;
- find the threshold of the appearance of a fixed graph $H$ from its maximum density $m(H)$;
- prove the Poisson limit of the number of isolated vertices, and the sharp threshold $\ln n / n$ of connectivity;
- prove that for $p = c/n$ with $c < 1$ the components are small, and that for $c > 1$ there is a unique giant component with about $\beta(c) n$ vertices;
- sample $G(n, p)$ in time proportional to $n$ plus the number of edges, and measure its components;
- prove that the countable random graph is the Rado graph with probability 1.

## Prerequisites

You need the first moment method of Chapter 1: linearity of expectation (@thm:linearity-expectation-finite) and Markov's inequality (@thm:markov-inequality). From P1 you need Chebyshev's inequality (@thm:chebyshev-inequality), the [[binomial-distribution|binomial]] and [[poisson-distribution|Poisson]] laws with the limit of @thm:poisson-limit, and the bound of Chernoff (@thm:chernoff-bound). You also need a [[coupling|coupling]] (@def:coupling), the second lemma of Borel and Cantelli (@thm:borel-cantelli-second), and a [[branching-process|branching process]] with its [[extinction-probability|extinction probability]] (@thm:extinction-probability). From D1 and D3 you need [[connected-component|components]], [[tree|trees]], Cayley's formula (@thm:cayley-formula) and the Bonferroni inequalities (@thm:bonferroni). D3, Chapter 5 defined the finite space of random graphs, and Chapter 2 counted its short cycles (@prop:altr-short-cycles).
