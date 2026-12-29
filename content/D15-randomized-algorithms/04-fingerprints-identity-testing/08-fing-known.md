---
title: What is known
---

This section states results without proofs. They show where the methods of this chapter stop.

## Removing the random bits

Every algorithm of this chapter uses random bits in one place: the choice of a point. A deterministic algorithm would need a short list of points that catches every nonzero circuit of a given size. On 2026-12-29 no deterministic algorithm is known that solves polynomial identity testing for all arithmetic circuits in polynomial time.

Kabanets and Impagliazzo showed that such an algorithm would prove lower bounds that are out of reach today [@kabanetsimpagliazzo2004]. If polynomial identity testing has a deterministic algorithm that runs in polynomial time, then one of two things holds. Either the class NEXP has no Boolean circuits of polynomial size, or the permanent has no arithmetic circuits of polynomial size. On 2026-12-29 neither of these two lower bounds is proved. The classes and the circuits are those of D14 Computational Complexity, Chapters 5 and 6.

For matchings, the random bits of @alg:fing-mvv are the weights. A problem is in quasi-NC if a parallel machine solves it in time polynomial in $\log n$ with $2^{(\log n)^{O(1)}}$ processors. This is more than any polynomial in $n$, but much less than $2^n$. Fenner, Gurjar and Thierauf showed that perfect matching in bipartite graphs is in quasi-NC [@fennergurjarthierauf2021]. They remove almost all the random bits from the isolation lemma for this use. Their circuits have the depth $O(\log^2 n)$ and the size $n^{O(\log n)}$, which is more than any polynomial. Svensson and Tarnawski extended this result to perfect matching in all graphs, with a deterministic parallel algorithm that runs in time $O(\log^3 n)$ on $n^{O(\log^2 n)}$ processors [@svenssontarnawski2017]. A preprint of Chatterjee, Ghosh, Gurjar, Raj and Thierauf (2026) claims that perfect matching in bipartite graphs is in NC, also for the search version [@chatterjee2026bpmnc]. On 2026-12-29 no deterministic NC algorithm is known for perfect matching in general graphs.

## Counting and fast sequential matching

The determinant decides whether a perfect matching exists. Counting the perfect matchings is a different task. For one family of graphs it is easy: Kasteleyn's formula gives the number of domino tilings of an $m \times n$ board as a product, @thm:gmx-kasteleyn in D3 Chapter 10 [@kasteleyn1961]. A domino tiling is a perfect matching of the grid graph.

The same random values also give the size of a largest matching. Lovász proved that the rank of the Tutte matrix over the field of rational functions is $2\nu(G)$, where $\nu(G)$ is the matching number (@thm:gmx-lovasz-rank in D3 Chapter 10). Values from $\mathbb{F}_p$ cannot raise the rank, and a nonzero minor of size $2\nu(G)$ has degree $2\nu(G)$, so by @thm:gmx-schwartz-zippel they keep it with probability at least $1 - 2\nu(G)/p$. @exr:fing-lovasz-rank proves the bipartite case with the Edmonds matrix.

The algorithms of this chapter are parallel, not fast on one processor. On one processor, a determinant and an inverse of an $n \times n$ matrix with entries of about $m$ bits cost more than a direct search for augmenting paths. The strength of @alg:fing-mvv is that it is short, and that each of its steps runs in parallel. A preprint of OpenAI dated 24 September 2026 claims a randomized algorithm that finds a largest matching in any simple graph with $n$ vertices and $m$ edges [@openai2026matchtime]. The claimed time is $(n + m)^{1 + o(1)}$, with success probability at least $\frac{2}{3}$. On 2026-12-29 this claim is not refereed, and nothing in this book rests on it.

## Where the chapter goes next

Fingerprints test equality by one random evaluation. Chapter 5 turns to random walks on graphs, with hitting times, cover times and electrical networks. There the random bits drive a process over many steps.

::: check chk:fing-known

1. Which part of @alg:fing-mvv does the work of Fenner, Gurjar and Thierauf replace?
2. Kabanets and Impagliazzo give an implication. State its two possible conclusions.
:::
