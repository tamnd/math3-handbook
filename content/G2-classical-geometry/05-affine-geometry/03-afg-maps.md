---
title: Affine maps
---

A [[linear-map]] keeps sums of vectors, and an affine map keeps affine combinations of points. In this section $\mathcal{A}$ and $\mathcal{B}$ are affine spaces over the vector spaces $V$ and $V'$ over the same field $F$.

::: definition def:afg-affine-map (Affine map)
A map $f \colon \mathcal{A} \to \mathcal{B}$ is an **affine map** if there is a linear map $L \colon V \to V'$ with
$$ f(P + v) = f(P) + L(v) $$
for each point $P$ and each $v \in V$. The map $L$ is the [linear part]{.idx} of $f$.
:::

::: lean def:afg-affine-map
:::

The condition says $f(Q) - f(P) = L(Q - P)$. The affine maps $F^n \to F^m$ are the maps $x \mapsto Mx + t$ with an $m \times n$ matrix $M$ and $t = f(0)$, the matrices of @prop:affine-matrix in homogeneous coordinates. A translation $\tau_v(P) = P + v$ is affine with the linear part $I$.

::: proposition prop:afg-map-combinations (Affine maps keep affine combinations)
A map $f \colon \mathcal{A} \to \mathcal{B}$ is affine exactly when
$$ f(\lambda_1 P_1 + \dots + \lambda_k P_k) = \lambda_1 f(P_1) + \dots + \lambda_k f(P_k) $$
for all points $P_i$ and all weights with $\lambda_1 + \dots + \lambda_k = 1$.
:::

::: proof
Let $f$ be affine. With the origin $P_1$, the point $\sum_i \lambda_i P_i$ is $P_1 + \sum_i \lambda_i (P_i - P_1)$, and $f$ sends it to $f(P_1) + \sum_i \lambda_i L(P_i - P_1) = f(P_1) + \sum_i \lambda_i \bigl(f(P_i) - f(P_1)\bigr)$, which is $\sum_i \lambda_i f(P_i)$.

Conversely, let $f$ keep affine combinations. Fix a point $O$ and put $L(v) = f(O + v) - f(O)$. The point $O + tv$ is $(1 - t) O + t (O + v)$, so $f(O + tv) = (1 - t) f(O) + t f(O + v)$, and $L(tv) = t L(v)$. The point $O + u + v$ is $(O + u) + (O + v) - O$, with the weights $1$, $1$, $-1$, so $L(u + v) = L(u) + L(v)$. Thus $L$ is linear. Finally, $f(P + v) = f(O + (P - O) + v) = f(O) + L(P - O) + L(v) = f(P) + L(v)$.
:::

::: lean prop:afg-map-combinations
:::

So an affine map sends a line to a line or a point, keeps midpoints and barycentric coordinates, and sends $P + W$ to $f(P) + L(W)$, which keeps parallel subspaces parallel.

::: theorem thm:afg-maps-basis (Affine maps and bases) {lean="none: this library has not stated it yet"}
Let $P_0, \dots, P_n$ be an affine basis of $\mathcal{A}$, and let $Q_0, \dots, Q_n$ be points of $\mathcal{B}$. There is exactly one affine map $f$ with $f(P_i) = Q_i$ for each $i$. It sends the point with the barycentric coordinates $(\lambda_0, \dots, \lambda_n)$ to $\lambda_0 Q_0 + \dots + \lambda_n Q_n$. If $\mathcal{B}$ has the dimension $n$, then $f$ is a bijection exactly when $Q_0, \dots, Q_n$ is an affine basis of $\mathcal{B}$.
:::

::: proof
The vectors $P_i - P_0$ for $i \ge 1$ form a basis of $V$, so there is exactly one linear map $L$ with $L(P_i - P_0) = Q_i - Q_0$, by A1. The map $f(P_0 + v) = Q_0 + L(v)$ is affine and sends $P_i$ to $Q_i$. If $g$ is a second such map, @prop:afg-map-combinations gives $g(\sum_i \lambda_i P_i) = \sum_i \lambda_i Q_i$, and by @thm:afg-barycentric-unique each point has this form, so $g = f$. Finally, $f$ is a bijection exactly when $L$ is, and $L$ is a bijection exactly when the vectors $Q_i - Q_0$ form a basis.
:::

::: example ex:afg-map-triangle (A triangle onto a triangle)
Let $P_0 = (0, 0)$, $P_1 = (1, 0)$, $P_2 = (0, 1)$ and $Q_0 = (1, 1)$, $Q_1 = (3, 2)$, $Q_2 = (2, 4)$. The linear part has the columns $Q_1 - Q_0 = (2, 1)$ and $Q_2 - Q_0 = (1, 3)$, so
$$ f(x, y) = \begin{bmatrix} 2 & 1 \\ 1 & 3 \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} + \begin{bmatrix} 1 \\ 1 \end{bmatrix} . $$
The point $(1, 1) = -P_0 + P_1 + P_2$ goes to $-Q_0 + Q_1 + Q_2 = (4, 5)$. @fig:afg-map shows $f$.
:::

::: figure fig:afg-map {fig=g2-afg-map}
The affine map of @ex:afg-map-triangle sends a grid of squares to a grid of equal parallelograms. Lines, parallels and midpoints are kept, but lengths and angles are not.
:::

## The affine group

The inverse of an affine bijection keeps affine combinations, so it is affine.

::: definition def:afg-affine-group (Affine group)
The **affine group** of $\mathcal{A}$ is the group of the affine bijections $\mathcal{A} \to \mathcal{A}$. For $\mathcal{A} = F^n$ it is $\mathrm{AGL}_n(F)$. We write its element $x \mapsto Mx + t$ as $(M, t)$, with $M \in \mathrm{GL}_n(F)$ and $t \in F^n$.
:::

::: lean def:afg-affine-group
:::

The rule $M(Nx + s) + t = MNx + (Ms + t)$ gives the product
$$ (M, t)(N, s) = (MN, \ Ms + t) . $$ {#eq:afg-agl-product}
This is the product of the block matrices of @prop:affine-matrix.

::: proposition prop:afg-semidirect (The affine group is a semidirect product) {lean="none: this library has not stated it yet"}
The translations $T = \{ (I, t) \}$ form a normal subgroup of $\mathrm{AGL}_n(F)$, isomorphic to the additive group $F^n$. The maps $H = \{ (M, 0) \}$ that fix $0$ form a subgroup isomorphic to $\mathrm{GL}_n(F)$. So
$$ \mathrm{AGL}_n(F) \cong F^n \rtimes \mathrm{GL}_n(F) , $$
where $M \in \mathrm{GL}_n(F)$ acts on $F^n$ by $t \mapsto Mt$.
:::

::: proof
By @eq:afg-agl-product, the map $(M, t) \mapsto M$ is a homomorphism onto $\mathrm{GL}_n(F)$, and its kernel is $T$, so $T$ is normal. We have $T \cap H = \{ (I, 0) \}$ and $(M, t) = (I, t)(M, 0)$, so $H$ is a complement of $T$. The conjugate $(M, 0)(I, t)(M, 0)^{-1} = (I, Mt)$ is the translation by $Mt$. Now @thm:sdp-internal-semidirect gives the isomorphism.
:::

For $n = 1$ and $F = \mathbb{F}_p$ this is the group of the maps $x \mapsto ax + b$ of A3, @sec:sdp-semidirect.

## Ratios of parallel segments

The shear $(x, y) \mapsto (x + y, y)$ changes lengths and right angles. What survives is the ratio of two segments with the same direction.

::: definition def:afg-ratio (Ratio of parallel segments)
Let $A \ne B$ and let $C$, $D$ be points with $D - C = \lambda (B - A)$ for a $\lambda \in F$. The number $\lambda$ is the ratio of $CD$ to $AB$, a **ratio of parallel segments**, and we write $\lambda = \overline{CD} / \overline{AB}$.
:::

::: lean def:afg-ratio
:::

::: proposition prop:afg-ratio-kept (Affine maps keep ratios)
Let $f$ be an affine map with $f(A) \ne f(B)$. If $\overline{CD} / \overline{AB} = \lambda$, then $\overline{f(C) f(D)} / \overline{f(A) f(B)} = \lambda$.
:::

::: proof
With the linear part $L$, $f(D) - f(C) = L(D - C) = \lambda L(B - A) = \lambda \bigl( f(B) - f(A) \bigr)$.
:::

::: lean prop:afg-ratio-kept
:::

::: check chk:afg-maps
1. Find the affine map of $\mathbb{R}^2$ that fixes $(0, 0)$ and $(1, 0)$ and sends $(0, 1)$ to $(2, 1)$. Is it a bijection?
2. Compute $(M, t)(N, s)$ and $(N, s)(M, t)$ for $M = 2I$, $t = (1, 0)$, $N = I$, $s = (0, 1)$. Do they commute?
3. The points $A$, $B$, $C$ lie on a line with $\overline{AC} / \overline{AB} = 3$. What is $\overline{BC} / \overline{AB}$?
:::
