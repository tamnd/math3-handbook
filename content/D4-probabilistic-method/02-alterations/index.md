---
title: Alterations and deletion
---

Chapter 1 colored the edges of $K_n$ at random. When the mean number of monochromatic copies of $K_k$ is less than 1, some coloring has none, and so $R(k, k) > n$. What if the mean is 5, or 50, while $n$ is in the hundreds? Then some coloring has only a few bad copies, and @fig:altr-opening shows what we can do with it. We remove one vertex from each bad copy, and what remains is a coloring of a smaller complete graph with no bad copy at all.

::: figure fig:altr-opening {fig=d4-altr-opening width=1}
(a) A random 2-coloring of $K_8$, with red edges solid and blue edges dashed. Two sets of four vertices span monochromatic copies of $K_4$, drawn thick. (b) One hollow vertex of each copy is removed. The coloring of the $K_6$ that remains has no monochromatic $K_4$.
:::

This repair step is the deletion method. A random object is allowed to have a few faults, and a change after the random choice removes them. The chapter uses it for Ramsey numbers, independent sets, graphs of large girth, dominating sets, crossings of drawings, incidences of points and lines, and codes. In each case the change costs a little, and the mean tells us how little.

## Goals

After this chapter you can:

- prove $R(k, k) > n - \binom{n}{k} 2^{1 - \binom{k}{2}}$ for every $n$, and find the best $n$ for a given $k$;
- find independent sets and dominating sets by a random set and a repair step, and compare the bounds with the greedy method;
- count the mean number of short cycles in $G(n, p)$, and explain the deletion in Erdős's theorem on girth;
- prove the crossing lemma by a random induced subgraph, and use it to bound the incidences of points and lines;
- prove a lower bound for the size of a binary code by the deletion of close pairs;
- explain why deletion gives $R(3, k) \ge c (k / \ln k)^{3/2}$, and where the method stops.

## Prerequisites

You need the first moment method of Chapter 1: linearity of expectation (@thm:linearity-expectation-finite), and the fact that a random variable takes a value at most its mean with a positive probability. From D1 you need [[ramsey-number|Ramsey numbers]] and Erdős's bound (@thm:erdos-lower-bound), [[independent-set|independent sets]], the [[chromatic-number|chromatic number]], and Euler's formula for [[planar-graph|planar graphs]] (@thm:euler-formula, @prop:planar-edge-bound). From D3 you need the bound of Caro and Wei (@thm:tur-caro-wei) and Erdős's theorem on girth (@thm:vcol-erdos-girth). @sec:altr-codes uses the [[hamming-distance|Hamming distance]] $d_H(u, v)$ of two words.
