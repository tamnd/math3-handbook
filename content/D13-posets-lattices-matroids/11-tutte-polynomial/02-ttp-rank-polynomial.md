---
title: The rank generating polynomial
---

The walk of @sec:ttp-opening depends on an order of the edges. We first define a polynomial that needs no order: a sum over all subsets, where each subset reports how far it is from spanning and how far it is from independent.

::: definition def:ttp-tutte (The Tutte polynomial) {lean="none: Mathlib has `Matroid.eRk` and `MvPolynomial` but no Tutte polynomial; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
Let $M$ be a matroid on a finite set $E$ with rank function $r$. Its **rank generating polynomial** is
$$ R(M; u, v) = \sum_{A \subseteq E} u^{r(E) - r(A)} \, v^{\lvert A \rvert - r(A)} , $$
and its **Tutte polynomial** is
$$ T(M; x, y) = R(M; x - 1, y - 1) = \sum_{A \subseteq E} (x - 1)^{r(E) - r(A)} \, (y - 1)^{\lvert A \rvert - r(A)} . $$ {#eq:ttp-tutte}
For a multigraph $G$ we write $T(G; x, y)$ for $T(M(G); x, y)$.
:::

Both exponents are integers $\ge 0$: $r(A) \le r(E)$ by (R2) and $r(A) \le \lvert A \rvert$ by (R1) of @thm:mtd-rank. So $T$ is a polynomial in $x$ and $y$ with integer coefficients, and the two polynomials carry the same information, since $R(M; u, v) = T(M; u + 1, v + 1)$. The first exponent is $0$ exactly when $A$ spans $E$, and the second is $0$ exactly when $A$ is independent.

We evaluate $T$ as a polynomial. So at $x = 1$ a term with $r(A) = r(E)$ has the factor $(x - 1)^0 = 1$, and we read $0^0$ as $1$ in @eq:ttp-tutte. The terms with $r(A) < r(E)$ have a positive power of $x - 1$ and vanish at $x = 1$. The same holds for $y = 1$. For example, at the point $(1, 1)$ only the sets with $r(A) = r(E) = \lvert A \rvert$ remain, and these are the bases. @sec:ttp-values collects many such values.

## Small cases

The empty matroid has one subset, $\emptyset$, with both exponents $0$. So $T = 1$.

The matroid $U_{1,1}$, a single coloop $e$, has the terms $(x - 1)^1$ for $\emptyset$ and $1$ for $\{e\}$. So $T(U_{1,1}) = x$. The matroid $U_{0,1}$, a single loop $e$, has the terms $1$ for $\emptyset$ and $(y - 1)^1$ for $\{e\}$, so $T(U_{0,1}) = y$. Here and below $U_{r,n}$ is the uniform matroid of rank $r$ on $n$ elements of @def:mtd-uniform.

Two parallel elements form $U_{1,2}$. The empty set gives $x - 1$, each of the two single elements gives $1$, and the whole set, of rank $1$ and size $2$, gives $y - 1$. So $T(U_{1,2}) = x + y$.

::: example ex:ttp-diamond (The graph of @sec:ttp-opening)
Group the $32$ subsets $A$ of the edges of $G$ by the pair of exponents. The forests are the sets with $\lvert A \rvert = r(A)$. The table counts the sets.

| $r(E) - r(A)$ | $\lvert A \rvert - r(A)$ | sets $A$ | number |
|---|---|---|---|
| $3$ | $0$ | $\emptyset$ | $1$ |
| $2$ | $0$ | one edge | $5$ |
| $1$ | $0$ | two edges | $10$ |
| $1$ | $1$ | the triangles $abc$, $cde$ | $2$ |
| $0$ | $0$ | the spanning trees | $8$ |
| $0$ | $1$ | four edges | $5$ |
| $0$ | $2$ | all five edges | $1$ |

So
$$ \begin{aligned} T(G; x, y) &= (x-1)^3 + 5(x-1)^2 + 10(x-1) + 2(x-1)(y-1) \\ &\quad + 8 + 5(y-1) + (y-1)^2 \\ &= x^3 + 2x^2 + x + 2xy + y + y^2 . \end{aligned} $$ {#eq:ttp-diamond}
At $(1, 1)$ this gives $1 + 2 + 1 + 2 + 1 + 1 = 8$, the number of spanning trees again.
:::

## Duality and direct sums

::: proposition prop:ttp-duality (Duality) {lean="none: Mathlib has `Matroid.dual` but no Tutte polynomial; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
For each matroid $M$, $T(M^{*}; x, y) = T(M; y, x)$.
:::

::: proof
Let $M$ be on $E$ with rank function $r$, and let $r^{*}$ be the rank function of $M^{*}$ from @eq:mdm-dual-rank. Then $r^{*}(E) = \lvert E \rvert - r(E)$, and for $A \subseteq E$ the complement $A' = E \setminus A$ has $r^{*}(A') = \lvert A' \rvert - r(E) + r(A)$. So
$$ r^{*}(E) - r^{*}(A') = \lvert A \rvert - r(A) , \qquad \lvert A' \rvert - r^{*}(A') = r(E) - r(A) . $$
Hence the term of $A'$ in the sum @eq:ttp-tutte for $T(M^{*}; x, y)$ is $(x - 1)^{\lvert A \rvert - r(A)} (y - 1)^{r(E) - r(A)}$. This is the term of $A$ in the sum for $T(M; y, x)$. The map $A \mapsto E \setminus A$ is a bijection of the subsets of $E$, so the two sums agree.
:::

For example, a loop and a coloop are duals, and $T(U_{0,1}) = y$, $T(U_{1,1}) = x$. The plane graph $G$ of @sec:ttp-opening has a dual $G^{*}$, and by @prop:mdm-plane-dual and @eq:ttp-diamond, $T(G^{*}; x, y) = y^3 + 2y^2 + y + 2xy + x + x^2$.

::: proposition prop:ttp-sum (Direct sums) {lean="none: Mathlib has `Matroid.disjointSum` but no Tutte polynomial; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
For matroids $M_1$ and $M_2$ on disjoint sets, $T(M_1 \oplus M_2; x, y) = T(M_1; x, y) \, T(M_2; x, y)$.
:::

::: proof
Let $M_j$ be on $E_j$ with rank function $r_j$. Each $A \subseteq E_1 \cup E_2$ is $A_1 \cup A_2$ with $A_j = A \cap E_j$, and this pairing is a bijection. By @def:mdm-direct-sum, $r(A) = r_1(A_1) + r_2(A_2)$, and also $\lvert A \rvert = \lvert A_1 \rvert + \lvert A_2 \rvert$. So both exponents of the term of $A$ are the sums of the exponents for $A_1$ and $A_2$. Hence the term of $A$ is the product of the term of $A_1$ in $T(M_1)$ and the term of $A_2$ in $T(M_2)$. The sum over all pairs $(A_1, A_2)$ of the products is the product of the two sums.
:::

So $T$ is multiplicative over the components of @prop:mdm-components. For a multigraph $G$, the cycle matroid is the direct sum of the cycle matroids of the components of $G$. Two graphs that share one vertex also give a direct sum, since no cycle passes through both. The graph $G / c$ of @fig:ttp-tree is of this kind: two pairs of parallel edges with one common vertex, and $T(G / c) = (x + y)^2$.

::: check chk:ttp-rank-polynomial

1. Compute $T(U_{2,2})$ and $T(U_{0,2})$ from @eq:ttp-tutte. Which matroids with two elements are left?
2. Use @prop:ttp-duality to show that the coefficients of $T(U_{2,4})$ are symmetric in $x$ and $y$.
3. A matroid $M$ has $T(M; x, y) = x^2 + x + y$. How many elements and what rank does it have? (Use the degree in $x$ and the value at $(2, 2)$; @sec:ttp-values proves that $T(2, 2) = 2^{\lvert E \rvert}$.)
:::
