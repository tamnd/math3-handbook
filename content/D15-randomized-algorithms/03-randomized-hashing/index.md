---
title: "Hashing: universal, perfect and cuckoo hashing"
---

A hash table puts each key into a cell that a function computes from the key. A fixed function has bad inputs: an adversary who knows it can send all keys to one cell. A function chosen at random after the keys are fixed has no bad input. This chapter asks how much randomness that takes, and what it buys. It buys the bounds of chaining, tables with a lookup time of $O(1)$ in the worst case, and Bloom filters, which store a set in about $1.44\log_2(1/\varepsilon)$ bits per key.

@fig:hash-months shows a fixed rule on the twelve months. It uses only six of the thirteen cells, and one cell gets three names.

::: figure fig:hash-months {fig=d15-hash-months width=0.8}
The twelve months in $13$ cells by the rule "sum of the letters modulo $13$". Above each cell stand the first three letters of the months that the rule puts there. Six cells are used (shaded) and seven are empty. Cell $3$ holds three names.
:::

## Goals

After this chapter you can:

- prove that the maps $x \mapsto ax + b$ over $\mathbb{F}_p$ form a strongly universal family, and say what is lost modulo $m < p$;
- prove that polynomials of degree less than $k$ over a finite field give $k$-wise independent values;
- build a perfect hash table of Fredman, Komlós and Szemerédi with fewer than $4n$ slots in expected time $O(n)$;
- decide from the cuckoo graph whether a set of keys can be placed in two tables;
- prove that cuckoo hashing with fully random functions and tables of size $(1 + \varepsilon)n$ has expected time $O(1)$ per insertion;
- prove that the classical rate of a Bloom filter is too low, and bound the error;
- choose the number of hash functions of a Bloom filter, and compare its space with the least possible space.

## Prerequisites

From D12 Chapter 4 you need [[hash-table|hash tables]] with chaining, universal families (@def:dst-universal-family), the family $((ax + b) \bmod p) \bmod m$ (@thm:dst-universal) and the expected cost of chaining (@thm:dst-chaining). From D4 Chapter 11 you need $k$-wise independence (@def:drnd-k-wise) and the polynomial sample space (@thm:drnd-polynomial-space). From D4 Chapter 7 you need the bounded differences inequality (@thm:expo-bounded-differences). From probability you need the union bound (@thm:union-bound), linearity of expectation (@thm:linearity-expectation), Markov's inequality (@thm:markov-inequality) and Jensen's inequality (@thm:jensen). You need fields (@def:field), [[multigraph|multigraphs]], [[bipartite-graph|bipartite graphs]] and [[connected-component|connected components]].
