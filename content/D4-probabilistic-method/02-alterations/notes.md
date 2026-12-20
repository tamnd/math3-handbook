---
title: Notes
---

## History

P. Erdős introduced the random coloring for Ramsey numbers in 1947 [@erdos1947]. In 1959 he proved the theorem on girth and chromatic number by deleting a vertex from each short cycle [@erdos1959], and this was the first use of the deletion method. P. Erdős and A. Hajnal extended it to uniform hypergraphs in 1966 [@erdoshajnal1966]. The deletion form of the Ramsey bound, with the factor $1/e$, is the first example in the chapter on alterations of [@alon2016, Chapter 3]. For $R(3, k)$, Erdős reached the order $(k / \ln k)^2$ in 1961 by a finer deletion, and J. Spencer found the same order with the local lemma in 1977 [@spencer1977]. J. H. Kim found the right order $k^2 / \ln k$ in 1995, and T. Bohman found it again with the triangle-free process [@bohman2009].

The bound on dominating sets was found by V. I. Arnautov in 1974 and by C. Payan in 1975. L. Lovász proved the bound for the greedy cover of a hypergraph in 1975 [@lovasz1975b], and a similar greedy argument gives a bound of the same kind as @prop:altr-greedy-dominating. N. Alon showed in 1990 that the bound is sharp [@alon1990].

M. Ajtai, V. Chvátal, M. Newborn and E. Szemerédi proved the crossing lemma in 1982 [@ajtai1982], and F. T. Leighton found it independently in 1983 for the design of chips. The proof by a random induced subgraph was found later, and it is due to B. Chazelle, M. Sharir and E. Welzl. E. Szemerédi and W. T. Trotter proved their theorem on incidences in 1983 [@szemereditrotter1983], by a long argument with cells. L. A. Székely saw in 1997 that the crossing lemma gives it in a few lines [@szekely1997]. E. N. Gilbert proved the bound on codes in 1952 [@gilbert1952], and R. R. Varshamov proved it for linear codes in 1957.

## Where it goes

Chapter 3 bounds the probability that a count is zero by its variance, and so it shows that random objects have the bad parts that the mean predicts. Chapter 5 proves the local lemma, which improves the bounds of @sec:altr-opening and @sec:altr-limits. Chapter 11 turns the random dominating set into a deterministic algorithm by the method of conditional expectations. The crossing lemma has many uses in discrete geometry, for unit distances, for sums and products of sets of numbers, and for the incidences of curves. D5 Coding Theory treats codes and the bounds of @sec:altr-codes in full, with linear codes. D3, Chapters 5 and 8, gave the first examples of the method and the bound of Caro and Wei, and D1, Chapter 13, gave Euler's formula.

## Other books

[@alon2016, Chapter 3] covers the deletion method with Ramsey numbers, independent sets and girth, and [@alon2016, Chapter 1] has the dominating sets. [@molloy2002] uses deletion and the nibble for colorings of graphs. [@west2001, Section 3.1] treats dominating sets as a graph parameter. [@diestel2017, Chapter 11] gives Erdős's theorem on girth with the same proof as D3.
