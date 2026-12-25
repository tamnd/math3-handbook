---
title: Exact sequences
---

The theorems of this chapter compare kernels and images along chains of maps. Exact sequences are a short way to write such chains, and they turn the dimension formulas into one rule.

::: definition def:quo-exact-sequence (Exact sequence)
A sequence of linear maps
$$ V_0 \xrightarrow{f_1} V_1 \xrightarrow{f_2} V_2 \to \cdots \xrightarrow{f_n} V_n $$
is an **exact sequence** if $\operatorname{im} f_i = \ker f_{i+1}$ for each $i$ from 1 to $n - 1$. A **short exact sequence** is an exact sequence $0 \to U \xrightarrow{f} V \xrightarrow{g} W \to 0$.
:::

::: lean def:quo-exact-sequence
:::

In a short exact sequence the unlabelled maps are zero maps. Exactness at $U$ says $\ker f = 0$, so $f$ is one to one. Exactness at $W$ says $\operatorname{im} g = W$, so $g$ is onto. Exactness at $V$ says $\operatorname{im} f = \ker g$. So $V$ contains a copy $f(U)$ of $U$, and by @thm:quo-first-isomorphism the quotient $V/f(U)$ is a copy of $W$.

::: example ex:quo-ses-quotient (The quotient sequence)
For each subspace $W$ of $V$, the inclusion $i$ of $W$ and the quotient map $q$ give the short exact sequence
$$ 0 \to W \xrightarrow{i} V \xrightarrow{q} V/W \to 0 . $$
Every short exact sequence looks like this one, up to the isomorphisms $U \cong f(U)$ and $W \cong V/f(U)$.
:::

::: example ex:quo-ses-derivative (Differentiation)
Let $P_n$ be the space of real polynomials of degree at most $n$. The sequence $0 \to \mathbb{R} \to P_n \to P_{n-1} \to 0$, with $c \mapsto c$ (a constant polynomial) and $p \mapsto p'$, is exact. The kernel of differentiation is the constants, and each polynomial of degree at most $n - 1$ has an antiderivative in $P_n$.
:::

## Short exact sequences split

::: proposition prop:quo-split (Short exact sequences of vector spaces split)
Let $0 \to U \xrightarrow{f} V \xrightarrow{g} W \to 0$ be exact. Then there is a linear map $s \colon W \to V$ with $g \circ s = \mathrm{id}_W$, and $V = f(U) \oplus s(W)$. In particular $V \cong U \times W$.
:::

::: proof
Choose a basis $(w_k)$ of $W$ (@thm:fld-basis-exists). Since $g$ is onto, choose $v_k$ with $g(v_k) = w_k$, and let $s$ be the linear map with $s(w_k) = v_k$ (@thm:fld-free-on-basis). Then $g \circ s$ agrees with $\mathrm{id}_W$ on a basis, so the two are equal. Each $v$ is $(v - s(g(v))) + s(g(v))$, and the first term lies in $\ker g = f(U)$, so $V = f(U) + s(W)$. If $v$ lies in both, then $v = s(w)$ and $0 = g(v) = w$, so $v = 0$, and the sum is direct (@def:direct-sum-two).
:::

::: lean prop:quo-split
:::

The map $s$ is a [section]{.idx}. It is not unique: each choice of the $v_k$ gives one, and the complements $s(W)$ of $f(U)$ that arise are all the complements of $f(U)$. This is the choice that the quotient avoids.

::: corollary cor:quo-alternating-sum (Dimensions in an exact sequence)
If $0 \to U \to V \to W \to 0$ is exact and $V$ is finite-dimensional, then $\dim V = \dim U + \dim W$.
:::

::: proof
By @prop:quo-split, $V = f(U) \oplus s(W)$, and $f$ and $s$ are one to one, so the dimensions add (@thm:dimension-of-sum).
:::

::: lean cor:quo-alternating-sum
:::

@fig:quo-exact-bars draws the corollary as bars of lengths 2, 5 and 3. For a longer exact sequence $0 \to V_1 \to \cdots \to V_n \to 0$ of finite-dimensional spaces the rule becomes $\sum_i (-1)^i \dim V_i = 0$ (@exr:quo-alternating-proof). Rank-nullity is the case $0 \to \ker T \to V \to \operatorname{im} T \to 0$.

::: figure fig:quo-exact-bars {fig=a2-quo-exact-bars width=0.85}
A short exact sequence $0 \to U \to V \to W \to 0$ with $U = \mathbb{Q}^2$, $V = \mathbb{Q}^5$ and $W = \mathbb{Q}^3$. The bar of $V$ splits into $\operatorname{im} f = \ker g$, a copy of $U$, and a part that $g$ carries onto $W$. So $5 = 2 + 3$.
:::

::: pitfall pit:quo-groups-do-not-split (Exact sequences of groups need not split)
@prop:quo-split uses bases, and only vector spaces have them in general. For abelian groups, the sequence $0 \to \mathbb{Z}/2 \to \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$, with $x \mapsto 2x$ and the reduction modulo 2, is exact but does not split. The group $\mathbb{Z}/4$ has an element of order 4, and $\mathbb{Z}/2 \times \mathbb{Z}/2$ has none. The volumes on algebra return to this.
:::

::: check chk:quo-exact-sequences
1. Is $0 \to \mathbb{R} \to \mathbb{R}^2 \to \mathbb{R} \to 0$, with $x \mapsto (x, x)$ and $(x, y) \mapsto x - y$, exact?
2. Give two different sections $s$ for the map $g(x, y) = x - y$ of question 1.
:::
