---
title: Local rings
---

## The definition

A unit of a ring has an inverse on both sides (@def:rng-unit). In $\mathbb{Z}_{(2)}$, the fractions $a/b$ with $b$ odd, the units are the fractions with $a$ odd as well, and the non-units are the fractions with $a$ even (@prop:idom-local). The sum of two such fractions has an even numerator again (@fig:flen-local). This is the property that we need for the proof of the Krull-Schmidt theorem.

::: definition def:flen-local-ring (Local ring)
A ring $R \neq 0$ is a **local ring** when the sum of two non-units of $R$ is a non-unit.
:::

::: lean def:flen-local-ring
:::

::: figure fig:flen-local {fig=a6-flen-local width=0.85}
The fractions $a/b$ of $\mathbb{Z}_{(2)}$ with $|a| \leq 6$ and $b \in \{1, 3, 5, 7\}$, at the point $(a, b)$. The non-units, with $a$ even, form the columns in the accent colour. They are closed under addition, and they form the ideal $2\mathbb{Z}_{(2)}$.
:::

::: proposition prop:flen-local-ideal (The maximal ideal of a local ring) {lean="none: Mathlib has the maximal ideal of a local ring only for commutative rings"}
Let $R$ be a local ring, and $\mathfrak{m}$ the set of its non-units.

1. An element with an inverse on one side is a unit.
2. $\mathfrak{m}$ is a two-sided ideal, and it is the only maximal left ideal of $R$.
3. $R/\mathfrak{m}$ is a division ring.
:::

::: proof
First, $0$ and $1$ are the only idempotents. Indeed, if $e^2 = e$ and $e \neq 0, 1$, then $e(1 - e) = 0$ with $1 - e \neq 0$, so $e$ is not a unit, and in the same way $1 - e$ is not a unit. But their sum $1$ is a unit.

For part 1, let $yx = 1$. Then $(xy)^2 = x(yx)y = xy$, so $xy = 0$ or $xy = 1$. If $xy = 0$, then $x = x(yx) = (xy)x = 0$, and $1 = yx = 0$, which is false since $R \neq 0$. So $xy = 1$, and $x$ is a unit. If instead $x$ has a right inverse, exchange the roles.

For part 2, let $x \in \mathfrak{m}$ and $r \in R$. If $rx$ were a unit $u$, then $(u^{-1}r)x = 1$, and $x$ would be a unit by part 1. So $rx \in \mathfrak{m}$, and in the same way $xr \in \mathfrak{m}$. Also $0 \in \mathfrak{m}$, and $-x = (-1)x \in \mathfrak{m}$. With the definition, $\mathfrak{m}$ is a two-sided ideal, and $\mathfrak{m} \neq R$ since $1 \notin \mathfrak{m}$. A left ideal $L \neq R$ has no unit, so $L \subseteq \mathfrak{m}$. So $\mathfrak{m}$ is the only maximal left ideal. For part 3, if $x \notin \mathfrak{m}$, then $x$ is a unit, so $x + \mathfrak{m}$ is a unit of $R/\mathfrak{m}$.
:::

## Examples

1. A division ring is local, with $\mathfrak{m} = 0$.
2. $\mathbb{Z}_{(p)}$ is local, with $\mathfrak{m} = p\mathbb{Z}_{(p)}$, by @prop:idom-local.
3. The ring $k[[x]]$ of power series over a field is local. A series $a_0 + a_1x + \cdots$ is a unit exactly when $a_0 \neq 0$, so $\mathfrak{m} = (x)$.
4. $k[x]/(x^n)$ is local, with $\mathfrak{m} = (x)/(x^n)$. If $a_0 \neq 0$, then $a = a_0(1 - y)$ with $y \in (x)$, and $y^n = 0$, so $a^{-1} = a_0^{-1}(1 + y + \dots + y^{n-1})$. In the same way, $\mathbb{Z}/p^k$ is local, with $\mathfrak{m} = (p)$.
5. $\mathbb{Z}$, $\mathbb{Z}/6$ and $k \times k$ are not local. In $\mathbb{Z}$, the non-units $3$ and $-2$ have the sum $1$. In $\mathbb{Z}/6$, $3 + 4 = 1$, and in $k \times k$, $(1, 0) + (0, 1) = (1, 1)$.
6. For $n \geq 2$, $T_n(k)$ is not local. The diagonal of a product is the product of the diagonals, so the map to the diagonal is a homomorphism $T_n(k) \to k^n$. It maps units to units, so $E_{11}$ and $I - E_{11}$ are non-units, with the sum $I$.

A ring with an idempotent $e \neq 0, 1$ is never local, by the first step of the proof. So the endomorphism ring of a decomposable module is not local, by @thm:lmod-summands-idempotents.

## Endomorphisms of indecomposable modules

::: theorem thm:flen-local-endomorphisms (Local endomorphism rings) {lean="none: the proof needs the theory of noncommutative local rings, which Mathlib does not have"}
Let $M$ have finite length. Then $M$ is indecomposable exactly when $\operatorname{End}_R(M)$ is local. The non-units of $\operatorname{End}_R(M)$ are then the nilpotent endomorphisms.
:::

::: proof
If $\operatorname{End}_R(M)$ is local, it is not $0$, so $M \neq 0$, and its only idempotents are $0$ and $1$. So $M$ is indecomposable by @thm:lmod-summands-idempotents.

Now let $M$ be indecomposable. Then $\operatorname{End}_R(M) \neq 0$, and by @cor:flen-nilpotent-or-unit its non-units are the nilpotent endomorphisms. Let $f$ and $g$ be non-units, and suppose that $f + g = u$ is a unit. Then $u^{-1}f + u^{-1}g = 1$. The map $h = u^{-1}f$ is not a unit, since $f = uh$, so $h^m = 0$ for some $m$. Then $u^{-1}g = 1 - h$ is a unit, with the inverse $1 + h + \dots + h^{m-1}$. So $g = u(1 - h)$ is a unit, which is false.
:::

For example, $\operatorname{End}(\mathbb{Z}/8) \cong \mathbb{Z}/8$ is local, and $\operatorname{End}(\mathbb{Z}) \cong \mathbb{Z}$ is not, although $\mathbb{Z}$ is indecomposable.

::: check chk:flen-local
1. Which of $\mathbb{Z}/9$, $\mathbb{Z}/10$ and $\mathbb{Q}[x]/(x^2 + 1)$ are local rings?
2. Find the non-units of $\mathbb{F}_2[x]/(x^3)$, and check that they form an ideal.
3. Let $R$ be the ring of the matrices $\begin{bmatrix} a & b \\ 0 & a \end{bmatrix}$ over $k$. Show that $R$ is local, and find $\mathfrak{m}$.
:::
