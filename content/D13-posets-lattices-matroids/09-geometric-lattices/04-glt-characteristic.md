---
title: The characteristic polynomial
---

The Möbius function of a geometric lattice, summed rank by rank, gives a polynomial. For the lattice of a graph this polynomial counts the colorings. This section defines it and proves two formulas for it: a sum over flats and a sum over all subsets.

## Definition

In a finite lattice $L$ we write $\mu(x) = \mu(\hat{0}, x)$ for short, where $\mu$ is the [[mobius-function-poset|Möbius function]] of D2 (@def:mob-mobius).

::: definition def:glt-characteristic (Characteristic polynomial and Whitney numbers) {lean="none: Mathlib has `IncidenceAlgebra.mu`, but no characteristic polynomial of a lattice; planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Let $L$ be a geometric lattice of rank $r$ with the rank function $\rho$. The **Whitney numbers of a lattice** $L$ are, for $0 \le k \le r$,
$$ W_k = \lvert \{ x \in L : \rho(x) = k \} \rvert , \qquad w_k = \sum_{\rho(x) = k} \mu(x) . $$
The $W_k$ are the Whitney numbers of the second kind, and the $w_k$ those of the first kind. The *characteristic polynomial* of $L$ is
$$ \chi(L, t) = \sum_{x \in L} \mu(x) \, t^{r - \rho(x)} = \sum_{k=0}^{r} w_k \, t^{r-k} . $$ {#eq:glt-characteristic}
The **characteristic polynomial of a matroid** $M$ is $\chi(M, t) = \chi(L(M), t)$ if $M$ has no loops, and $\chi(M, t) = 0$ if $M$ has a loop.
:::

The polynomial $\chi(L, t)$ has the degree $r$ and the leading coefficient $w_0 = \mu(\hat{0}) = 1$. Each atom $a$ has $\mu(a) = -1$, so $w_1 = -W_1$. For $r \ge 1$ the value at $t = 1$ is $\sum_x \mu(\hat{0}, x) = 0$ by @eq:mob-recursion. By @thm:mfl-sign, part 3, $(-1)^{\rho(x)} \mu(x) > 0$ for each $x$, so the signs of the coefficients alternate: $(-1)^k w_k > 0$ for $0 \le k \le r$. We write $\lvert w_k \rvert = (-1)^k w_k$.

::: example ex:glt-fano-char (The Fano matroid)
In $L(F_7)$ of @fig:glt-fano, each point has $\mu = -1$. Each line covers three points, so its value is $-(1 - 3) = 2$. For $E$ the recursion gives $\mu(E) = -(1 - 7 + 7 \cdot 2) = -8$. Hence the Whitney numbers are $W = (1, 7, 7, 1)$ and $w = (1, -7, 14, -8)$, and
$$ \chi(F_7, t) = t^3 - 7 t^2 + 14 t - 8 = (t - 1)(t - 2)(t - 4) . $$ {#eq:glt-fano-char}
For the bond lattice of the 4-cycle, the values of @fig:glt-bond give $w = (1, -4, 6, -3)$ and $\chi(M(C_4), t) = t^3 - 4t^2 + 6t - 3$.
:::

The roots $1, 2, 4$ of @eq:glt-fano-char are integers. For $M(K_4)$ the roots are $1, 2, 3$, by @eq:glt-k4-poly and @prop:glt-chromatic below. @sec:glt-modular-flats explains these roots.

## A sum over all subsets

::: proposition prop:glt-subsets (The sum over subsets) {lean="none: planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Let $M$ be a matroid of rank $r$ on a finite set $E$, with the rank function $r$. Then
$$ \chi(M, t) = \sum_{A \subseteq E} (-1)^{\lvert A \rvert} \, t^{r - r(A)} . $$ {#eq:glt-subsets}
:::

::: proof
Plan: group the subsets by their closures, and show that the signed count of the sets with closure $F$ is $\mu(F)$.

If $M$ has a loop $\ell$, then $A \mapsto A \mathbin{\triangle} \{\ell\}$ pairs the subsets of $E$. Two sets in a pair have the same rank, since $\ell \in \operatorname{cl}(\emptyset)$, and sizes of different parity. So the sum is $0$, which is $\chi(M, t)$.

Let $M$ have no loops, so that $\hat{0} = \emptyset$. For a flat $F$ put
$$ g(F) = \sum_{A \subseteq E, \ \operatorname{cl}(A) = F} (-1)^{\lvert A \rvert} . $$
For a flat $G$, a set $A$ has $\operatorname{cl}(A) \subseteq G$ exactly when $A \subseteq G$. So
$$ \sum_{F \le G} g(F) = \sum_{A \subseteq G} (-1)^{\lvert A \rvert} , $$
which is $1$ for $G = \emptyset$ and $0$ for $G \neq \emptyset$. These are the equations of @eq:mob-recursion for $\mu(\hat{0}, \cdot)$, and they determine the values one rank at a time. So $g(F) = \mu(F)$ for each flat $F$. Each set $A$ has $r(A) = r(\operatorname{cl}(A))$, so
$$ \sum_{A \subseteq E} (-1)^{\lvert A \rvert} t^{r - r(A)} = \sum_{F} g(F) \, t^{r - r(F)} = \chi(M, t) . $$
:::

For a matroid without loops, the proof shows $\mu(F) = \sum_{\operatorname{cl}(A) = F} (-1)^{\lvert A \rvert}$. For a simple matroid this is close to @thm:mfl-crosscut, which sums over the sets of atoms with the join $F$. Here the sets $A$ with $\operatorname{cl}(A) = F$ are exactly these sets of atoms.

## Colorings

D3 counts the proper colorings of a graph $G$ with $t$ colors by the [[chromatic-polynomial|chromatic polynomial]] $P(G, t)$ (@def:vcol-chromatic-polynomial). For a multigraph a coloring is proper when the two ends of each edge have different colors. So a multigraph with a loop has no proper coloring, and parallel edges count as one edge.

::: proposition prop:glt-chromatic (Colorings and the lattice of flats) {lean="none: planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Let $G$ be a multigraph with $n$ vertices and $c$ components. Then for each integer $t \ge 0$,
$$ P(G, t) = t^{c} \, \chi(M(G), t) . $$ {#eq:glt-chromatic}
:::

::: proof
For a set $A$ of edges, a map $h$ from the vertices to $\{1, \dots, t\}$ is constant on each component of $(V, A)$ exactly when $h(u) = h(v)$ for each edge $uv \in A$. There are $t^{c(A)}$ such maps. For a map $h$, let $B(h)$ be the set of the edges whose two ends get one color; then $h$ is proper exactly when $B(h) = \emptyset$. The map $h$ is counted in $t^{c(A)}$ exactly when $A \subseteq B(h)$, and $\sum_{A \subseteq B(h)} (-1)^{\lvert A \rvert}$ is $1$ for $B(h) = \emptyset$ and $0$ otherwise. So
$$ P(G, t) = \sum_{A \subseteq E} (-1)^{\lvert A \rvert} \, t^{c(A)} . $$
By @eq:mtd-graph-rank, $c(A) = n - r(A)$, and $r(M(G)) = n - c$. So $t^{c(A)} = t^{c} \, t^{r(M(G)) - r(A)}$, and @prop:glt-subsets gives the result.
:::

Both sides of @eq:glt-chromatic are polynomials in $t$ that agree for all integers $t \ge 0$, so they are equal as polynomials. If $G$ has a loop, both sides are $0$. For $K_n$ the colorings give $P(K_n, t) = t(t - 1) \cdots (t - n + 1)$: the vertices get different colors, chosen one after another. By @prop:glt-examples, part 2, this gives
$$ \chi(\Pi_n, t) = (t - 1)(t - 2) \cdots (t - n + 1) . $$ {#eq:glt-partition-char}
The constant term is $\mu(\hat{0}, \hat{1}) = (-1)^{n-1} (n - 1)!$, as in @thm:mob-partition-lattice. For $C_4$ the proposition gives $P(C_4, t) = t^4 - 4t^3 + 6t^2 - 3t$, as in @ex:vcol-four-cycle. The programs of `examples/D13/flats` check @eq:glt-chromatic for each graph with at most five vertices, for some multigraphs, and for $K_6$.

## Deletion and contraction

D3 proves @thm:vcol-deletion-contraction for simple graphs: $P(G, t) = P(G - e, t) - P(G / e, t)$ for each edge $e$. The proof counts colorings, and it works word for word for a multigraph if $G / e$ keeps all edges other than $e$. An edge parallel to $e$ then becomes a loop of $G / e$. Let $e$ be an edge that is not a loop and whose removal does not raise the number of components. Then $G$, $G - e$ and $G / e$ all have $c$ components, and division by $t^c$ gives
$$ \chi(M(G), t) = \chi(M(G - e), t) - \chi(M(G / e), t) . $$ {#eq:glt-deletion-contraction}
For example, $C_4 - e$ is a path with three edges, with $\chi = (t - 1)^3$, and $C_4 / e$ is a triangle, with $\chi = (t - 1)(t - 2)$. Their difference is $t^3 - 4t^2 + 6t - 3$ again. Chapter 10 defines deletion and contraction for every matroid.

::: check chk:glt-characteristic

1. Show that $\chi(B_n, t) = (t - 1)^n$.
2. Use @prop:glt-subsets to find $\chi(M, t)$ for the matroid $U_{1,2}$ of two parallel elements. Compare with the lattice of flats.
3. Find $\chi(M(T), t)$ for a tree $T$ with $m$ edges.
:::
