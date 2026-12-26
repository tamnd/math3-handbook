---
title: The cross-ratio
---

A Möbius map has four complex coefficients, and they are fixed up to a common factor. So it has three free complex parameters, and we expect it to be fixed by the images of three points. This section proves it, and the proof gives a number that Möbius maps do not change.

## Three points

Let $z_1, z_2, z_3 \in \hat{\mathbb{C}}$ be distinct. The map
$$ S(z) = \frac{(z - z_1)(z_2 - z_3)}{(z - z_3)(z_2 - z_1)} $$ {#eq:conf-to-zero-one-inf}
is a Möbius map with $S(z_1) = 0$, $S(z_2) = 1$ and $S(z_3) = \infty$. Its determinant is $(z_2 - z_3)(z_2 - z_1)(z_1 - z_3) \ne 0$. If one of the points is $\infty$, we drop the two factors that contain it: for $z_3 = \infty$ the map is $S(z) = \frac{z - z_1}{z_2 - z_1}$, and for $z_1 = \infty$ it is $S(z) = \frac{z_2 - z_3}{z - z_3}$.

::: proposition prop:conf-three-points (Three points fix a Möbius map) {lean="none: needs a matrix for each triple of points of the extended plane with several cases for infinity; the proof is long"}
Let $z_1, z_2, z_3$ be distinct points of $\hat{\mathbb{C}}$, and let $w_1, w_2, w_3$ be distinct points of $\hat{\mathbb{C}}$. There is exactly one Möbius map $T$ with $T(z_j) = w_j$ for $j = 1, 2, 3$.
:::

::: proof
Let $S$ be the map @eq:conf-to-zero-one-inf for $z_1, z_2, z_3$, and $R$ the same map for $w_1, w_2, w_3$. Then $T = R^{-1} \circ S$ sends $z_j$ to $w_j$. For the uniqueness, let $T$ be a Möbius map that fixes $0$, $1$ and $\infty$. Since $T(\infty) = \infty$, we have $c = 0$. Since $T(0) = 0$, we have $b = 0$. Then $T(z) = \frac{a}{d} z$, and $T(1) = 1$ gives $a = d$, so $T$ is the identity. If $T_1$ and $T_2$ both send $z_j$ to $w_j$, then $R \circ T_2^{-1} \circ T_1 \circ S^{-1}$ fixes $0$, $1$ and $\infty$, so $T_1 = T_2$.
:::

The proof is an algorithm. With the matrices of @thm:conf-mobius-group, it needs one inversion and one product of $2 \times 2$ matrices.

::: algorithm alg:conf-three-points (The Möbius map through three pairs of points)
1. given distinct $z_1, z_2, z_3$ and distinct $w_1, w_2, w_3$ in $\hat{\mathbb{C}}$
2. set $S$ to the matrix of @eq:conf-to-zero-one-inf for $z_1, z_2, z_3$, with the factors that contain $\infty$ dropped
3. set $R$ to the same matrix for $w_1, w_2, w_3$
4. return the matrix $R^{-1} S$
:::

In Go the three steps are three lines. The program also checks the result with the cross-ratio and with the image of a circle.

```go file=examples/N5/mobius/mobius.go region=three
s := ToZeroOneInf(z1, z2, z3)
t := ToZeroOneInf(w1, w2, w3)
return t.Inverse().Compose(s)
```

## The cross-ratio

::: definition def:conf-cross-ratio (Cross-ratio)
Let $z_1, z_2, z_3 \in \hat{\mathbb{C}}$ be distinct, and let $z \in \hat{\mathbb{C}}$. The **cross-ratio** $(z, z_1, z_2, z_3)$ is $S(z)$, where $S$ is the Möbius map @eq:conf-to-zero-one-inf that sends $z_1, z_2, z_3$ to $0, 1, \infty$. For $z, z_1, z_2, z_3 \in \mathbb{C}$,
$$ (z, z_1, z_2, z_3) = \frac{z - z_1}{z - z_3} : \frac{z_2 - z_1}{z_2 - z_3} . $$ {#eq:conf-cross-ratio}
:::

::: lean def:conf-cross-ratio
:::

Books order the four points in different ways. The value of @def:conf-cross-ratio is the image of $z$ under the map that sends $z_1, z_2, z_3$ to $0, 1, \infty$, and every other order gives one of six related values.

::: theorem thm:conf-cross-ratio (Invariance of the cross-ratio) {lean="none: this library has only part 1 for points and images that are not infinity"}
Let $z_1, z_2, z_3 \in \hat{\mathbb{C}}$ be distinct, and let $z \in \hat{\mathbb{C}}$.

1. For each Möbius map $T$, $(T z, T z_1, T z_2, T z_3) = (z, z_1, z_2, z_3)$.
2. The point $z$ lies on the circle in $\hat{\mathbb{C}}$ through $z_1, z_2, z_3$ exactly when $(z, z_1, z_2, z_3)$ is real or $\infty$.
:::

::: proof
1. Let $S$ send $z_1, z_2, z_3$ to $0, 1, \infty$. Then $S \circ T^{-1}$ sends $T z_1, T z_2, T z_3$ to $0, 1, \infty$, so it is the map that defines the cross-ratio of the points $T z_j$, by the uniqueness in @prop:conf-three-points. Its value at $T z$ is $S(z)$.
2. Three distinct points lie on exactly one circle in $\hat{\mathbb{C}}$, and $S$ maps this circle $C$ onto a circle through $0$, $1$ and $\infty$ (@thm:conf-circles). That circle is $\mathbb{R} \cup \{\infty\}$. Since $S$ is a bijection, $z \in C$ exactly when $S(z) \in \mathbb{R} \cup \{\infty\}$.
:::

## Symmetric points

Reflection in the real axis sends $z$ to $\bar z$, and it fixes the real axis. The cross-ratio carries this reflection to every circle in $\hat{\mathbb{C}}$.

::: definition def:conf-symmetric-points (Symmetric points)
Let $C$ be a circle in $\hat{\mathbb{C}}$ through the distinct points $z_1, z_2, z_3$. Two points $z, z^*$ are **symmetric with respect to** $C$ if
$$ (z^*, z_1, z_2, z_3) = \overline{(z, z_1, z_2, z_3)} . $$ {#eq:conf-symmetric}
:::

::: lean def:conf-symmetric-points
:::

For $C = \mathbb{R} \cup \{\infty\}$ take $z_1, z_2, z_3 = 0, 1, \infty$. The cross-ratio is then the identity, and $z^* = \bar z$. In general $S$ maps $C$ to $\mathbb{R} \cup \{\infty\}$, and $z, z^*$ are symmetric exactly when $S(z^*) = \overline{S(z)}$. The definition does not depend on the choice of the three points, since another choice changes $S$ by a Möbius map that fixes $\mathbb{R} \cup \{\infty\}$, and such a map has a real matrix by @prop:conf-three-points. For a circle with centre $c$ and radius $R$, the symmetric point is
$$ z^* = c + \frac{R^2}{\overline{z - c}} , \qquad c^* = \infty . $$ {#eq:conf-symmetric-circle}
So $z^*$ lies on the ray from $c$ through $z$, at the distance $|z^* - c| = R^2/|z - c|$. This is the inversion in the circle of elementary geometry. To prove @eq:conf-symmetric-circle, note that $\bar z_j = \bar c + \frac{R^2}{z_j - c} = V(z_j)$ for the points of $C$, where $V$ is the Möbius map $V(w) = \bar c + \frac{R^2}{w - c}$. By @thm:conf-cross-ratio,
$$ \overline{(z, z_1, z_2, z_3)} = (\bar z, V z_1, V z_2, V z_3) = (V^{-1} \bar z, z_1, z_2, z_3) , $$
so $z^* = V^{-1}(\bar z)$, that is, $\bar c + \frac{R^2}{z^* - c} = \bar z$. This is @eq:conf-symmetric-circle.

::: theorem thm:conf-symmetry (The symmetry principle)
Let $T$ be a Möbius map, and let $z$ and $z^*$ be symmetric with respect to a circle $C$ in $\hat{\mathbb{C}}$. Then $T z$ and $T z^*$ are symmetric with respect to the circle $T(C)$.
:::

::: proof
The circle $T(C)$ passes through $T z_1, T z_2, T z_3$. By @thm:conf-cross-ratio, $(T z^*, T z_1, T z_2, T z_3) = (z^*, z_1, z_2, z_3)$, which is the conjugate of $(z, z_1, z_2, z_3) = (T z, T z_1, T z_2, T z_3)$.
:::

::: lean thm:conf-symmetry
:::

Symmetric points have a picture that does not use the cross-ratio. Two points $z \ne z^*$ off $C$ are symmetric with respect to $C$ exactly when every circle through $z$ and $z^*$ meets $C$ at right angles (@exr:conf-symmetry-orthogonal). @fig:conf-symmetric shows such circles for the unit circle.

::: figure fig:conf-symmetric {fig=n5-conf-symmetric width=0.48}
The unit circle, the point $z = 0.5 + 0.25i$ and its symmetric point $z^* = z/|z|^2 = 1.6 + 0.8i$. Three circles through $z$ and $z^*$ and the line through both meet the unit circle at right angles. A circle with centre $m$ and radius $\rho$ meets the unit circle at right angles exactly when $|m|^2 = 1 + \rho^2$.
:::

The symmetry principle finds Möbius maps fast. Let a map of the upper half plane onto the unit disc send $a$ to $0$. Then it sends $\bar a$, the symmetric point of $a$ in the real axis, to $\infty$, the symmetric point of $0$ in the unit circle. So it is $T(z) = k \frac{z - a}{z - \bar a}$, and $|T(0)| = 1$ gives $|k| = 1$.

::: check chk:conf-cross-ratio
1. Find the Möbius map that sends $1, 0, -1$ to $0, i, \infty$.
2. Compute $(i, 1, -1, -i)$, and decide from it whether the four points lie on one circle.
3. Find the symmetric point of $3$ with respect to the circle $|z - 1| = 1$.
:::
