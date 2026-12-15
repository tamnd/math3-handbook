---
title: Subspaces as subgroups
---

## Subspaces and their cosets {#sec:cos-subspaces-link link=A2}

This section links the chapter to the quotients of A2, and the rest of the book does not depend on it. Let $V$ be a vector space over a field $F$. Forget the scalars, and $(V, +)$ is an abelian group. A [[subspace]] $W$ of $V$ contains $0$, and it is closed under sums and under negatives, so it is a subgroup of $(V, +)$ by @prop:cos-subgroup-test.

The cosets of $W$ as a subgroup are the sets $v + W$, written additively. These are the [[coset|cosets]] of A2 (@def:quo-coset): the lines parallel to a line $W$ in $\mathbb{R}^2$, or the planes parallel to a plane $W$ in $\mathbb{R}^3$. The rule of @prop:cos-cosets-partition, $gH = g'H$ exactly when $g^{-1}g' \in H$, becomes the rule $v + W = v' + W$ exactly when $v' - v \in W$. This is @prop:quo-coset-equal. Since $(V, +)$ is abelian, left and right cosets agree.

Over a finite field the two counts meet. Let $F = \mathbb{Z}/p$ for a prime $p$, let $V = F^n$, and let $W$ have dimension $k$. A basis of $V$ gives each vector $n$ coordinates in $F$, so $|V| = p^n$, and in the same way $|W| = p^k$. By Lagrange's theorem the number of cosets is
$$ [V : W] = \frac{p^n}{p^k} = p^{n-k} . $$
This is the number of elements of the quotient space $V/W$, which has dimension $n - k$ by A2. For example, the line $W$ spanned by $(1, 1)$ in $(\mathbb{Z}/2)^2$ is $\{(0,0), (1,1)\}$, and its other coset is $\{(1, 0), (0, 1)\}$.

Over $\mathbb{Z}/p$ every subgroup $H$ of $(V, +)$ is a subspace. A scalar $c$ in $\mathbb{Z}/p$ is a sum $1 + 1 + \dots + 1$ of $c$ ones, for $c$ in $\{0, 1, \dots, p - 1\}$. So $cv = v + v + \dots + v$ lies in $H$ for each $v$ in $H$. Over $\mathbb{R}$ this fails. The integer points $\mathbb{Z}^2$ form a subgroup of $(\mathbb{R}^2, +)$, but not a subspace, since $\tfrac12 (1, 0)$ is not in $\mathbb{Z}^2$. The Cayley graph of @fig:cos-cayley-z2 is the picture of this subgroup.

::: check chk:cos-subspaces
1. List the subgroups of $(\mathbb{Z}/2)^2$ and say which are subspaces.
2. A plane $W$ in $(\mathbb{Z}/3)^3$ has how many elements, and how many cosets?
3. Is $\mathbb{Q}$ a subgroup of $(\mathbb{R}, +)$? Is it a subspace of $\mathbb{R}$ over $\mathbb{R}$?
:::
