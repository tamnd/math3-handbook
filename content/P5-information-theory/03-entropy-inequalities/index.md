---
title: "Information inequalities: Han, Shearer and entropy in combinatorics"
---

How many triangles can a graph with $m$ edges have? How many independent sets can a graph with $N$ vertices and equal degrees have? In how many ways can $n$ persons take $n$ seats, if each one accepts only some of them? An independent set is a set of vertices with no edge between them. @fig:shea-cube shows one of the 35 independent sets of the cube.

::: figure fig:shea-cube {fig=p5-shea-cube width=0.6}
The cube graph with one of its 35 independent sets, the filled vertices. The two sides of the graph are drawn as circles and squares. Every edge joins a circle and a square.
:::

These are questions about counting, and no chance occurs in them. This chapter answers them with entropy.

The method is always the same. Choose one of the objects at random, with equal chances. The entropy of the choice is the logarithm of the number that we want. Then split the object into parts, and compare the entropy of the whole with the entropies of the parts. For this comparison we need inequalities between the numbers $H(X_S)$, where $X_S$ is the part with the index set $S$.

All these inequalities come from one property: a new variable adds no more entropy to a longer list than to a shorter one. Han's inequality and Shearer's inequality follow in a few lines. For many counting problems they give the exact answer, or an answer with the right exponent. @sec:shea-beyond shows that this property does not explain all inequalities for entropy.

## Goals

After this chapter you can:

- prove submodularity, Han's inequality and Shearer's inequality from the chain rule;
- bound the size of a set by the sizes of its projections, and choose the sets and their weights;
- bound the number of copies of a small graph in a graph with $m$ edges;
- follow the entropy proofs of the bounds for independent sets and for perfect matchings, and say why they reveal the object in a chosen or a random order;
- compare the entropy of a sum or a difference with the entropies of its terms;
- test whether a function on the subsets of four variables satisfies Shannon's inequalities, and explain why this is not enough for an entropy.

## Prerequisites

Chapter 1: @lem:entr-gibbs, @thm:entr-bounds, @def:entr-conditional, @thm:entr-chain-rule, @thm:entr-conditioning, @cor:entr-subadditivity, @prop:entr-functions. @sec:shea-beyond uses the information $I(X; Y \mid Z)$ of @def:mutu-information and @def:mutu-conditional from Chapter 2.

D1: @def:simple-graph, @def:degree, @def:graph-complete-path-cycle, @def:bipartite-graph, @def:perfect-matching, @def:col-clique-independent, and @thm:derangement-count with @prop:ie-derangement-limit for one exercise. N1: @thm:intermediate-value, and @prop:jensen-finite for one exercise. N3: @thm:cpt-heine-borel and @thm:mcont-extreme-value. A2: abelian groups, subgroups and cosets.

As before, all alphabets are finite, $\log$ is the logarithm to the base 2, and $\ln$ is the natural one. For a chance $p$ the entropy of one bit is $h(p)$. A graph is simple and finite. Its vertex set is $V(G)$ and its edge set is $E(G)$, and $uv$ is the edge between $u$ and $v$.

The programs are in `examples/P5/shearer/`.
