---
title: A little Ramsey theory
---

Six people meet at a party. Any two of them have either met before or not. Then three of them have all met each other, or three of them are all strangers to each other. With five people this can fail. The statement holds for every party of six, whatever the people and whoever knows whom. @fig:k6-coloring shows the reason in a picture: the people are the vertices of a complete graph, and each edge gets one of two colors.

::: figure fig:k6-coloring {fig=d1-k6-coloring width=0.9}
The party problem. (a) A coloring of the edges of $K_6$ in red and blue. In all pictures of this chapter, red edges are solid and blue edges are dashed. (b) The proof at the vertex $v$: three of its five edges have one color, here red, to $a$, $b$ and $c$. The triangle $abc$ has no red edge, so it is a blue triangle. A red edge in it would give a red triangle with $v$.
:::

This is the first case of a theorem of F. P. Ramsey from 1930. In a large enough structure, complete disorder is impossible: some part of it is regular. The proofs in this chapter use one tool again and again, the pigeonhole principle of Chapter 4. A vertex has many edges, so many of them have the same color, and we look inside the set of their ends.

Section 1 solves the party problem. Section 2 defines the Ramsey number $R(s, t)$, the least size of a party that has $s$ mutual friends or $t$ mutual strangers. It proves that these numbers exist and that $R(s, t) \le \binom{s + t - 2}{s - 1}$. Section 3 allows more than two colors. Section 4 proves a lower bound of P. Erdős: $R(k, k) > 2^{k/2}$. Its proof counts colorings and shows that most of them are good, without a description of any good one. Section 5 applies the theory to numbers: if you color the integers $1, \dots, N$ with a few colors and $N$ is large, then some $x$, $y$ and $x + y$ have the same color. Section 6 colors the pairs of an infinite set and finds an infinite set with all its pairs in one color.

Exact Ramsey numbers are hard to compute. Nobody knows $R(5, 5)$: it lies between 43 and 46. The bounds of this chapter are simple, and the gap between them is wide. The study of this gap is a large part of modern combinatorics.

## Goals

After this chapter you can:

- prove that every coloring of the edges of $K_6$ in two colors has a triangle of one color, and give a coloring of $K_5$ without one;
- state the definition of the Ramsey numbers $R(s, t)$, prove that they exist, and bound them by $R(s, t) \le R(s - 1, t) + R(s, t - 1)$ and by binomial coefficients;
- extend the argument to more colors and bound $R(3, 3, 3)$;
- prove Erdős's lower bound $R(k, k) > 2^{k/2}$ by counting colorings;
- prove Schur's theorem on the equation $x + y = z$ from Ramsey's theorem;
- prove the infinite Ramsey theorem for pairs, and relate it to monotone subsequences;
- search for good colorings with a backtracking program.

## Prerequisites

You need the pigeonhole principle in its general form (@thm:pigeonhole-general) and its infinite form (@thm:pigeonhole-infinite) from Chapter 4, and [[binomial-coefficient|binomial coefficients]] with Pascal's rule (@def:binomial-coefficient, @thm:choose-counts-subsets). From Chapter 9 you need [[simple-graph|graphs]], [[complete-graph|complete graphs]] (@def:graph-complete-path-cycle) and complements (@def:complement-graph). From Chapter 13 you need [[clique|cliques]] and [[independent-set|independent sets]] (@def:col-clique-independent). Section 4 uses the product rule (@thm:product-rule) and the bound $\binom{n}{k} \le n^k / k!$. Section 6 uses the monotone subsequences of @prop:pig-infinite-monotone as an example.
