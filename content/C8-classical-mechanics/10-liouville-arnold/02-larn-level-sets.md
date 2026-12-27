---
title: The common level sets
---

Let $F = (F_1, \dots, F_n) \colon N \to \mathbb{R}^n$ be integrals in involution of $H$. For $f \in \mathbb{R}^n$ let
$$ M_f = F^{-1}(f) = \{x \in N \mid F_1(x) = f_1, \dots, F_n(x) = f_n\} . $$ {#eq:larn-level-set}
Every motion that starts in $M_f$ stays in $M_f$.

## Regular components

A level set can have several connected components, and some of them may contain points that are not regular. We work with one component at a time.

::: definition def:larn-regular-component (Regular component) {lean="none: math3-lean has this definition for a phase space that is an open set of a vector space, not yet for every symplectic manifold"}
A regular component of $M_f$ is a connected component $\mathcal{T}$ of $M_f$ such that $dF_1, \dots, dF_n$ are independent at each point of $\mathcal{T}$.
:::

::: lemma lem:larn-regular-component (Regular components are manifolds) {lean="none: math3-lean proves this for a phase space that is an open set of a vector space, not yet for every symplectic manifold"}
A regular component $\mathcal{T}$ of $M_f$ is a connected embedded submanifold of $N$ of dimension $n$. It is open and closed in $M_f$, and $T_x\mathcal{T} = \ker dF_x$.
:::

::: proof
Let $V \subseteq N$ be the open set of the regular points. Then $f$ is a regular value of $F|_V$. By @thm:sie-regular-level-set the set $M_f \cap V$ is an embedded submanifold of dimension $n$ with the tangent spaces $\ker dF_x$. A manifold is locally connected. So each $x \in \mathcal{T}$ has a connected neighborhood in $M_f \cap V$, and this neighborhood lies in the component $\mathcal{T}$. So $\mathcal{T}$ is open in $M_f$, and it is embedded. Components are always closed.
:::

::: example ex:larn-pendulum-levels (Levels of the pendulum)
Let $H = \frac12p^2 - \cos q$ on the cylinder $T^*S^1$. For $-1 < E < 1$ the level set is one closed curve, an oscillation. For $E > 1$ it has two components, the rotations with $p > 0$ and with $p < 0$. For $E = 1$ it is connected, and it contains the critical point $(\pi, 0)$. So it is not a regular component.
:::

For two oscillators with $\nu_1 = \nu_2 = 1$ the set $M_f$ is the product of the two circles $p_i^2 + (q^i)^2 = 2f_i$. This is a torus in $\mathbb{R}^4$, inside a sphere. @fig:larn-level-set shows it after a projection to $\mathbb{R}^3$.

::: figure fig:larn-level-set {fig=c8-larn-level-set width=0.95}
The level set $F_1 = \frac14$, $F_2 = \frac14$ of two oscillators, seen in $\mathbb{R}^3$ by the stereographic projection of the unit sphere of $\mathbb{R}^4$. (a) The torus with the two closed orbits of $F_1$ and $F_2$ through one point. (b) One motion of $H = F_1 + 2F_2$, with the frequencies $1$ and $2$. It closes on the torus.
:::

## Commuting fields

::: proposition prop:larn-commuting (The fields of the integrals) {lean="none: math3-lean proves this for a phase space that is an open set of a vector space, not yet for every symplectic manifold"}
Let $\mathcal{T}$ be a regular component of $M_f$.

1. The fields $X_{F_1}, \dots, X_{F_n}$ are tangent to $\mathcal{T}$, and at each point they form a basis of its tangent space.
2. $[X_{F_i}, X_{F_j}] = 0$ on $N$ for all $i, j$.
3. If $\mathcal{T}$ is compact, then the restrictions of the fields to $\mathcal{T}$ are complete, and their flows commute.
4. On $\mathcal{T}$ we have $X_H = \sum_ia_iX_{F_i}$ with constants $a_1, \dots, a_n$.
:::

You prove this in @exr:larn-commuting. The third claim needs @thm:vff-compact-complete before @thm:vff-commuting-flows, because the second theorem is a statement about complete fields. On all of $N$ the flows need not be complete. For $F_1 = H$ the constants in claim 4 are $1, 0, \dots, 0$. For the oscillators with $H = \sum F_i$ they are $1, \dots, 1$.

::: pitfall pit:larn-constant-bracket (A constant bracket is not enough)
If $\{F_i, F_j\}$ is a constant $c \ne 0$, then still $[X_{F_i}, X_{F_j}] = -X_c = 0$, and the flows commute. But $F_i$ is not constant along the flow of $F_j$, so $X_{F_j}$ is not tangent to the level sets. The functions $q$ and $p$ on $\mathbb{R}^2$ are an example: their flows are translations, and the level sets are points.
:::

::: check chk:larn-level-sets
1. Describe the components of the level sets of $F_1 = p_1$, $F_2 = p_2^2$ on $T^*\mathbb{R}^2$. Which are regular?
2. Let $H = \frac12p^2 + \frac14(q^2 - 1)^2$. How many components does the level $H = E$ have? For which $E$ are they regular?
3. Why can a regular component that is compact not contain an equilibrium of $H$ if $F_1 = H$?
:::
