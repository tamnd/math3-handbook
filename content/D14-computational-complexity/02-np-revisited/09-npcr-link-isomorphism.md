---
title: "Link: graph isomorphism and permutation groups"
---

This section is for the readers of A3 Groups. The later chapters do not depend on it.

## Symmetries decide {#sec:npcr-link-permutation-groups link=A3}

Two graphs on $n$ vertices are given. Is there a bijection of the vertices that maps edges to edges and non-edges to non-edges? The best algorithms do not try all $n!$ bijections, but compute with groups of permutations.

The *automorphisms* of a graph $X$, its isomorphisms onto itself, form a group $\operatorname{Aut}(X)$ that acts on the vertices (@def:act-action). This group can have $n!$ elements, but a short list of generators describes it. The algorithm of Schreier and Sims (@alg:alt-schreier-sims) then finds its order and tests membership in polynomial time.

Let $X$ and $Y$ be connected graphs, and let $X + Y$ be the graph that has $X$ and $Y$ as separate parts. An automorphism of $X + Y$ maps each part onto a part. So $X$ and $Y$ are isomorphic exactly if some automorphism exchanges the two parts. If all generators keep the parts, then so do all their products. So we look if one of the generators of $\operatorname{Aut}(X + Y)$ exchanges the parts. For graphs that are not connected, first join a new vertex to all vertices of $X$, and another one to all vertices of $Y$. The two new graphs are connected, and they are isomorphic exactly if $X$ and $Y$ are.

So graph isomorphism reduces to a question on permutation groups: find generators of a group that is described by what it keeps. E. M. Luks solved this in 1980 in polynomial time for graphs of bounded degree [@luks1980]. L. Babai went much further in 2016 [@babai2016]. His theorem is stated without proof.

::: theorem thm:npcr-babai (Babai) {lean="none: far beyond Mathlib"}
There are a constant $c$ and an algorithm that decides whether two graphs on $n$ vertices are isomorphic in time $\exp((\log n)^c)$, for $n \geq 3$.
:::

A bound of this kind is called *quasipolynomial*. If graph isomorphism were NP-complete, each problem in $\mathrm{NP}$ would have a quasipolynomial algorithm, since the length of a reduced word is polynomial. Most experts doubt that. Chapter 10 gives another reason why graph isomorphism is probably not NP-complete. On 24 December 2026 it is not known if the problem is in $\mathrm{P}$.

::: check chk:npcr-link-isomorphism
1. Let $X$ and $Y$ be paths with three vertices each. How many automorphisms does $X + Y$ have, and how many of them exchange the two parts?
2. Why does the test of the generators suffice, although the group can have many more elements?
:::
