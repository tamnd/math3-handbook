---
title: Invariant vectors and linear characters
---

::: definition def:rgal-invariants (Invariant vectors)
The **invariant vectors** of a representation $V$ are the vectors of $V^G = \{v \in V : \rho(g)v = v \text{ for all } g \in G\}$.
:::

::: lean def:rgal-invariants
:::

$V^G$ is a subrepresentation, and each $g$ acts on it as the identity. For a permutation representation $k^X$, the vector $v = \sum_x a_x e_x$ has $\rho(g)v = \sum_x a_{g^{-1}x} e_x$. So $v$ is invariant exactly when $a$ is constant on each orbit. The sums of the $e_x$ over the orbits form a basis of $(k^X)^G$, and $\dim (k^X)^G$ is the number of orbits. For the regular representation, $k[G]^G$ is the line of $\sum_{g} g$.

::: theorem thm:rgal-hom-invariants (Intertwining maps are invariants)
For representations $V$ and $W$ of $G$, $\operatorname{Hom}_G(V, W) = \operatorname{Hom}(V, W)^G$. So $\operatorname{Hom}_G(V, W) \cong (V^{*} \otimes W)^G$.
:::

::: proof
A linear map $f$ is invariant when $\sigma(g)f\rho(g)^{-1} = f$ for all $g$, that is, when $\sigma(g)f = f\rho(g)$ for all $g$, which is the definition of an intertwining map. The equivalence $\Phi$ of @prop:rgal-dual-tensor-hom is an intertwining map, so it maps the invariant vectors of $V^{*} \otimes W$ onto those of $\operatorname{Hom}(V, W)$.
:::

::: lean thm:rgal-hom-invariants
:::

With $V = k$ trivial, a map $f: k \to W$ is determined by $w = f(1)$, and it is an intertwining map exactly when $w \in W^G$. So $\operatorname{Hom}_G(k, W) \cong W^G$. Chapter 2 computes $\dim V^G$ from traces, and Chapter 3 computes $\dim \operatorname{Hom}_G(V, W)$ in the same way.

## Linear characters

::: definition def:rgal-linear-character (Linear character)
A **linear character** of $G$ over $k$ is a homomorphism $\chi: G \to k^{\times}$, that is, a representation of degree $1$.
:::

::: lean def:rgal-linear-character
:::

The trivial and sign representations, the maps $g^j \mapsto \zeta^{mj}$ of $C_n$, and $g \mapsto \det\rho(g)$ for any representation $\rho$ (@exr:rgal-determinant) are linear characters. Since $k^{\times}$ is abelian, a linear character cannot see the commutators of $G$. Let $G'$ be the commutator subgroup.

::: proposition prop:rgal-linear-abelianization (Linear characters and the abelianization)
Every linear character $\chi$ of $G$ has $G' \subseteq \ker \chi$. The map $\bar\chi \mapsto \bar\chi \circ \pi$, with $\pi: G \to G/G'$ the quotient map, is a bijection from the linear characters of $G/G'$ to those of $G$.
:::

::: proof
For $x, y \in G$, $\chi(xyx^{-1}y^{-1}) = \chi(x)\chi(y)\chi(x)^{-1}\chi(y)^{-1} = 1$, since $k^{\times}$ is abelian. So every commutator lies in $\ker \chi$, and so does $G'$, the subgroup they generate. By A3, @prop:hom-abelianization, a homomorphism whose kernel contains $G'$ factors as $\chi = \bar\chi \circ \pi$ for a homomorphism $\bar\chi: G/G' \to k^{\times}$. This gives the inverse map, and $\bar\chi$ is unique since $\pi$ is onto.
:::

::: lean prop:rgal-linear-abelianization
:::

For $A_4$, take a linear character $\chi$ over $\mathbb{C}$. The three elements of order $2$ in $V_4$ are conjugate by $(1\ 2\ 3)$, so $\chi$ takes one value $\varepsilon$ on them. Since $(1\ 2)(3\ 4) \cdot (1\ 3)(2\ 4) = (1\ 4)(2\ 3)$, we get $\varepsilon^2 = \varepsilon$, so $\varepsilon = 1$ and $V_4 \subseteq \ker\chi$. The quotient $A_4/V_4$ is cyclic of order $3$, so $A_4$ has three linear characters, with $\chi((1\ 2\ 3)) = 1$, $\omega$ or $\omega^2$.

::: proposition prop:rgal-sign-standard (Sign and standard representations)
Let $n \ge 2$ and let $k$ be a field with $1 + 1 \ne 0$.

1. The trivial and sign representations are the only linear characters of $S_n$ over $k$, and they differ.
2. If the characteristic of $k$ does not divide $n$, then $k^n = L \oplus V_0$, where $L$ is the line of $(1, \dots, 1)$, a trivial representation, and $V_0$ is the standard representation.
:::

::: proof
1. Let $\chi$ be a linear character. For a transposition $t$, $\chi(t)^2 = \chi(t^2) = 1$, so $\chi(t) = \pm 1$. All transpositions are conjugate in $S_n$ (A3, @thm:alt-conjugacy), and $\chi(xtx^{-1}) = \chi(t)$, so $\chi$ takes one value $\varepsilon$ on them. The transpositions generate $S_n$ (A3, @prop:alt-transpositions-generate), so $\chi = 1$ if $\varepsilon = 1$, and $\chi = \operatorname{sgn}$ if $\varepsilon = -1$. These differ since $-1 \ne 1$ in $k$.
2. Both $L$ and $V_0$ are subrepresentations. A vector $a(1, \dots, 1)$ of $L$ has coordinate sum $na$, which is $0$ only for $a = 0$, since $n \ne 0$ in $k$. So $L \cap V_0 = 0$, and $\dim L + \dim V_0 = 1 + (n - 1) = n$.
:::

::: lean prop:rgal-sign-standard
:::

This explains @fig:rgal-matrices. The trace of $P(g)$ is the trace on $L$, which is $1$, plus the trace on $V_0$, which is the plane of the triangle. When the characteristic divides $n$, the vector $(1, \dots, 1)$ lies in $V_0$, and the sum is not direct.

::: check chk:rgal-invariants
1. Find $\dim (k^X)^G$ for $S_3$ acting on the $6$ ordered pairs $(i, j)$ of distinct elements of $\{1, 2, 3\}$.
2. Find $V^G$ for the plane of the triangle.
3. How many linear characters does $C_2 \times C_2$ have over $\mathbb{C}$?
:::
