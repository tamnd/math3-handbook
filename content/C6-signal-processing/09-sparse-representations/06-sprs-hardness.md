---
title: Why the search is hard
---

Problem @eq:sprs-l0 has a direct solution. Try each set $S$ of $1$ column, then each set of $2$ columns, and so on, and test by least squares whether $y$ is in the span of $A_S$. For $N = 128$ and $k = 10$ there are $\binom{128}{10} = 226\,846\,154\,180\,800$ sets. At a million sets per second this takes more than seven years.

A faster method for all matrices would also solve a puzzle about sets, for which nobody knows a fast method.

The puzzle is this. Given a set $M$ with $m = 3q$ elements and a list of subsets $T_1, \dots, T_N$ with three elements each, are there $q$ of them that are disjoint and have the union $M$? Such a choice is an *exact cover* by triples.

Let $B$ be the $m \times N$ matrix with $b_{ij} = 1$ if the element $i$ is in $T_j$, and $b_{ij} = 0$ otherwise. Let $\mathbf{1}$ be the vector of $m$ ones.

::: proposition prop:sprs-exact-cover (Exact covers are sparse solutions) {lean="none: the reduction from exact cover by triples to sparse solutions is a combinatorial construction of a matrix, and Mathlib has no exact cover problem to state it with"}
Every solution of $Bx = \mathbf{1}$ has $\lVert x \rVert_0 \ge q$. There is a solution with $\lVert x \rVert_0 = q$ if and only if $M$ has an exact cover by triples of the list.
:::

::: proof
Let $Bx = \mathbf{1}$ and $S = \operatorname{supp} x$. Each row $i$ has an entry $b_{ij} \ne 0$ with $j \in S$, because otherwise $(Bx)_i = 0$. So the triples $T_j$ with $j \in S$ cover $M$. Together they have at most $3 |S|$ elements, hence $3|S| \ge 3q$. If $|S| = q$, then $q$ triples cover $3q$ elements, so no element is covered two times. The triples are disjoint and form an exact cover.

Conversely, let $T_j$, $j \in S$, be an exact cover. Set $x_j = 1$ for $j \in S$ and $x_j = 0$ for the others. Each entry of $Bx$ is then $1$, and $\lVert x \rVert_0 = |S| = q$.
:::

The columns of $B$ have the norm $\sqrt3$. Dividing $B$ by $\sqrt3$ and multiplying $x$ by $\sqrt3$ gives unit columns and the same supports. So a program that finds the sparsest solution for every matrix also decides every puzzle of this kind.

::: example ex:sprs-cover (Two lists of triples)
Let $M = \{1, \dots, 6\}$, so $q = 2$.

The list $\{1,2,3\}, \{1,2,4\}, \{3,5,6\}, \{4,5,6\}$ has the exact cover $\{1,2,3\}, \{4,5,6\}$, and also $\{1,2,4\}, \{3,5,6\}$. Both give solutions with $2$ nonzero entries.

The list $\{1,2,3\}, \{1,4,5\}, \{2,4,6\}, \{3,5,6\}$ has no exact cover, because any two of its triples share one element. The columns of $B$ are independent here, and each element lies in two triples. So $x = (\frac12, \frac12, \frac12, \frac12)$ is the only solution, and it has $4$ nonzero entries.
:::

The proposition concerns matrices with entries $0$ and $1$ and three ones in each column. It does not say that the problem is hard for the dictionaries of @sec:sprs-dictionary. If $\mu$ is small and $y$ has a sufficiently sparse representation, two fast methods find it. The next two sections prove this. The Link section at the end of the chapter returns to the hardness.

::: check chk:sprs-hardness
1. How does the number of sets of $k$ columns grow if we double $N$ and keep $k = 2$?
2. In the first list of @ex:sprs-cover, find a solution of $Bx = \mathbf{1}$ with $4$ nonzero entries.
3. What is $\sum_j x_j$ for every solution of $Bx = \mathbf{1}$?
:::
