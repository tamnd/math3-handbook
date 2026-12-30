---
title: Values
---

A value of $T$ at a point is a sum over the subsets of $E$ with weights. At some points most weights are $0$ and the rest are $1$, and then the value counts a family of subsets. At other points the value is a count of another kind. @fig:ttp-plane shows the points of this section and of the next ones.

::: figure fig:ttp-plane {fig=d13-ttp-plane width=0.7}
The plane of the variables $x$ and $y$. The four dots at $(1, 1)$, $(2, 1)$, $(1, 2)$ and $(2, 2)$ count bases, independent sets, spanning sets and all subsets. The dot at $(2, 0)$ counts the acyclic orientations of a graph. On the line $y = 0$ the values give the chromatic polynomial, and on the line $x = 0$ the flow polynomial of @sec:ttp-flows. The hyperbola $(x - 1)(y - 1) = 2$ carries the weight enumerators of binary codes (@sec:ttp-codes).
:::

## Counting subsets

::: proposition prop:ttp-counts (Four counts) {lean="none: Mathlib has `Matroid.IsBase`, `Matroid.Indep` and `Matroid.Spanning` but no Tutte polynomial; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
Let $M$ be a matroid on $E$. Then $T(M; 1, 1)$ is the number of bases of $M$, $T(M; 2, 1)$ is the number of independent sets, $T(M; 1, 2)$ is the number of spanning sets, and $T(M; 2, 2) = 2^{\lvert E \rvert}$.
:::

::: proof
Put $x = 2$ and $y = 1$ in @eq:ttp-tutte. The factor $(x - 1)^{r(E) - r(A)}$ is $1$ for each $A$. The factor $(y - 1)^{\lvert A \rvert - r(A)}$ is $0^0 = 1$ when $\lvert A \rvert = r(A)$ and $0$ otherwise, as explained after @def:ttp-tutte. So the term of $A$ is $1$ exactly when $A$ is independent, and $0$ otherwise. At $(1, 2)$ the roles change: the term is $1$ exactly when $r(A) = r(E)$, that is, when $A$ is spanning. At $(1, 1)$ the term is $1$ exactly when $A$ is independent and spanning, that is, a base. At $(2, 2)$ each term is $1$.
:::

The order of the coordinates is easy to mix up, so here is a check with the graph $G$ of @eq:ttp-diamond. At $(2, 1)$ its polynomial gives $8 + 8 + 2 + 4 + 1 + 1 = 24$: these are the $24$ forests of @sec:mtd-opening. At $(1, 2)$ it gives $1 + 2 + 1 + 4 + 2 + 4 = 14$: the $8$ spanning trees, the $5$ sets of four edges and the whole set. For $K_4$ the first value is $38$, the number of forests, and the number of spanning trees is $16$. By @prop:ttp-duality, the independent sets of $M^{*}$ are as many as the spanning sets of $M$, which also follows from part 2 of @thm:mdm-dual.

For a connected multigraph the value $T(G; 1, 1)$ is the number of spanning trees, which the [[matrix-tree-theorem|matrix-tree theorem]] of D3 (@thm:gmx-matrix-tree) gives as a determinant. So this one value of $T$ is easy to compute. @sec:ttp-frontier says more about which values are easy.

## The characteristic polynomial and colorings

::: proposition prop:ttp-characteristic (The characteristic polynomial) {lean="none: Mathlib has no characteristic polynomial of a matroid; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
Let $M$ be a matroid of rank $r$. Then $\chi(M, t) = (-1)^{r} \, T(M; 1 - t, 0)$.
:::

::: proof
Put $x = 1 - t$ and $y = 0$ in @eq:ttp-tutte. The term of $A$ becomes
$$ (-t)^{r - r(A)} \, (-1)^{\lvert A \rvert - r(A)} = (-1)^{r} \, (-1)^{\lvert A \rvert} \, t^{r - r(A)} , $$
since the exponent $r - 2r(A) + \lvert A \rvert$ of $-1$ has the parity of $r + \lvert A \rvert$. So $(-1)^r T(M; 1 - t, 0) = \sum_{A} (-1)^{\lvert A \rvert} t^{r - r(A)}$, which is $\chi(M, t)$ by @prop:glt-subsets.
:::

If $M$ has a loop, both sides are $0$. The left side is $0$ by @def:glt-characteristic, and the right side is $0$ since a loop gives the factor $y$ in @thm:ttp-recursion. For a multigraph $G$ with $n$ vertices and $c$ components, the rank is $n - c$, and @prop:glt-chromatic gives the chromatic polynomial
$$ P(G, t) = t^{c} \, \chi(M(G), t) = (-1)^{n - c} \, t^{c} \, T(G; 1 - t, 0) . $$ {#eq:ttp-chromatic}
For the graph $G$ of @eq:ttp-diamond, with $n = 4$ vertices and $c = 1$ component, this is
$$ -t \bigl( (1 - t)^3 + 2(1 - t)^2 + (1 - t) \bigr) = -t (1 - t)(2 - t)^2 = t (t - 1)(t - 2)^2 , $$
the value that the tree of @fig:ttp-tree gave.

## Acyclic orientations

An *orientation* of a multigraph gives each edge one of its two directions. For a simple graph this is an orientation in the sense of @def:lcol-orientation. A loop is a directed cycle in each orientation. An orientation is *acyclic* if it has no directed cycle. Let $a(G)$ be the number of acyclic orientations of $G$.

::: proposition prop:ttp-acyclic (Acyclic orientations) {lean="none: Mathlib has no orientations of multigraphs and no Tutte polynomial; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
For each multigraph $G$, $a(G) = T(G; 2, 0)$.
:::

::: proof
If $G$ has a loop, then $a(G) = 0$, and $T(G; 2, 0) = 0$ since the loop gives the factor $y$ by @thm:ttp-recursion.

Let $G$ have no loop, and let $e$ and $f$ be two parallel edges. In an acyclic orientation, $e$ and $f$ point the same way, since otherwise they form a directed cycle of length $2$. So $a(G) = a(G \setminus e)$. On the side of $T$, the edge $e$ is not a loop, and it is not a bridge since $f$ joins its ends. In $G / e$ the edge $f$ becomes a loop, so $T(G / e; 2, 0) = 0$. By part 3 of @thm:ttp-recursion, $T(G; 2, 0) = T(G \setminus e; 2, 0)$. Repeat this until no parallel edges are left.

So we may assume that $G$ is a simple graph, with $n$ vertices and $c$ components. D3 states Stanley's theorem (@thm:vcol-stanley) in its Chapter 5 and proves it in its Chapter 9 by deletion and contraction (@prop:dig-acyclic-recursion): $a(G) = (-1)^{n} P(G, -1)$. By @eq:ttp-chromatic at $t = -1$,
$$ (-1)^{n} P(G, -1) = (-1)^{n} (-1)^{n - c} (-1)^{c} \, T(G; 2, 0) = T(G; 2, 0) . $$
:::

For $K_4$ this gives $8 + 12 + 4 = 24$. An acyclic orientation of $K_n$ is the same as a linear order of the vertices, so the count is $4! = 24$. For the graph $G$ of @eq:ttp-diamond it gives $8 + 8 + 2 = 18$.

::: check chk:ttp-values

1. Find the numbers of bases, independent sets and spanning sets of $U_{2,4}$ from its polynomial in @sec:ttp-recursion, and check them by counting.
2. Compute $\chi(U_{2,3}, t)$ by @prop:ttp-characteristic.
3. Use @prop:ttp-acyclic to count the acyclic orientations of the cycle $C_n$. Check the answer: which orientations of $C_n$ are not acyclic?
:::
