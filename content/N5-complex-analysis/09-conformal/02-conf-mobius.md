---
title: Möbius transformations
---

The maps of this section are quotients of two linear polynomials. They are defined on the whole [[extended-complex-plane]] $\hat{\mathbb{C}} = \mathbb{C} \cup \{\infty\}$, and each of them is a bijection of $\hat{\mathbb{C}}$ onto itself.

::: definition def:conf-mobius (Möbius transformation)
Let $a, b, c, d \in \mathbb{C}$ with $ad - bc \ne 0$. The **Möbius transformation** with these coefficients is the map $T \colon \hat{\mathbb{C}} \to \hat{\mathbb{C}}$ with
$$ T(z) = \frac{az + b}{cz + d} . $$ {#eq:conf-mobius}
If $c \ne 0$, we put $T(-d/c) = \infty$ and $T(\infty) = \frac{a}{c}$. If $c = 0$, we put $T(\infty) = \infty$. We write $T_M$ for the map with the matrix $M = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$.
:::

::: lean def:conf-mobius
:::

The condition $ad - bc \ne 0$ says that the [[determinant]] of $M$ is not $0$. It excludes the constant maps: if $ad = bc$, the numerator and the denominator are proportional. The values at $\infty$ and at $-d/c$ are the limits of $T(z)$, so $T$ is continuous on $\hat{\mathbb{C}}$ with the chordal distance of Chapter 1. Where $cz + d \ne 0$,
$$ T'(z) = \frac{a (cz + d) - c (az + b)}{(cz + d)^2} = \frac{ad - bc}{(cz + d)^2} \ne 0 , $$ {#eq:conf-mobius-derivative}
so $T$ is conformal on $\mathbb{C}$ minus the pole.

## Matrices

A point $z \in \mathbb{C}$ corresponds to the vector $\binom{z}{1}$ of $\mathbb{C}^2$ and to all its nonzero multiples, and $\infty$ corresponds to the multiples of $\binom{1}{0}$. Each nonzero vector $\binom{z_1}{z_2}$ then stands for one point of $\hat{\mathbb{C}}$, the quotient $\frac{z_1}{z_2}$, with $\frac{z_1}{0} = \infty$. In this language a Möbius map is a matrix product: since
$$ M \binom{z}{1} = \binom{az + b}{cz + d} , $$
the vector $M \binom{z}{1}$ stands for $T_M(z)$, and $M \binom{1}{0} = \binom{a}{c}$ stands for $T_M(\infty)$.

::: theorem thm:conf-mobius-group (Möbius maps and matrices)
Let $M$ and $N$ be invertible $2 \times 2$ complex matrices.

1. $T_M \circ T_N = T_{MN}$, and $T_I$ is the identity.
2. $T_M$ is a bijection of $\hat{\mathbb{C}}$, with the inverse $T_{M^{-1}}$. The inverse of $\frac{az + b}{cz + d}$ is $\frac{dw - b}{-cw + a}$.
3. $T_M = T_N$ exactly when $N = \lambda M$ for a number $\lambda \ne 0$.

So the Möbius maps are closed under composition and inversion. Each one has a matrix with determinant $1$, and this matrix is unique up to its sign.
:::

::: proof
1. If the vector $v$ stands for $z$, then $N v$ stands for $T_N(z)$, and $M(Nv) = (MN) v$ stands for $T_M(T_N(z))$.
2. By part 1, $T_M \circ T_{M^{-1}} = T_{M^{-1}} \circ T_M = T_I$. The matrix $\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$ is a multiple of $M^{-1}$, so it gives the same map by part 3.
3. If $N = \lambda M$, the vectors $Nv$ and $Mv$ are proportional. Conversely, let $T_M = T_N$. Then $P = M^{-1} N$ has $T_P = T_I$. The map $T_P$ fixes $0$, $\infty$ and $1$, so $P \binom01$ is a multiple of $\binom01$, $P \binom10$ is a multiple of $\binom10$, and $P$ is diagonal, $P = \operatorname{diag}(\lambda, \mu)$. Then $T_P(1) = \frac{\lambda}{\mu} = 1$, so $P = \lambda I$ and $N = \lambda M$. If $\det M = 1$, then $\lambda M$ has determinant $1$ exactly when $\lambda^2 = 1$.
:::

::: lean thm:conf-mobius-group
:::

In the language of algebra, the Möbius maps form a group under composition, and this group is the group of invertible matrices modulo the nonzero scalar matrices. The program of the chapter stores a Möbius map as a $2 \times 2$ complex matrix, composes maps by the [[matrix-product]] and inverts them with the matrix of part 2.

## Four kinds of factors

Each Möbius map is a composition of maps of four simple kinds: the translations $z \mapsto z + b$, the scalings $z \mapsto r z$ with $r > 0$, the turns $z \mapsto e^{i\theta} z$, and the inversion $z \mapsto \frac{1}{z}$. If $c = 0$, then $T(z) = \frac{a}{d} z + \frac{b}{d}$ is a turn and a scaling followed by a translation. If $c \ne 0$, division gives
$$ \frac{az + b}{cz + d} = \frac{a}{c} - \frac{ad - bc}{c^2} \cdot \frac{1}{z + d/c} , $$ {#eq:conf-mobius-factors}
so $T$ is the translation by $\frac{d}{c}$, then the inversion, then the multiplication by $-\frac{ad - bc}{c^2}$, then the translation by $\frac{a}{c}$.

## Circles and lines

By a *circle in* $\hat{\mathbb{C}}$ we mean a circle in $\mathbb{C}$ or a line in $\mathbb{C}$ together with the point $\infty$. By @thm:hol-stereographic-circles these are the images of the circles on the [[riemann-sphere]]. Every circle in $\hat{\mathbb{C}}$ is the set of solutions $z \in \mathbb{C}$, together with $\infty$ when $A = 0$, of an equation
$$ A z \bar z + \bar\beta z + \beta \bar z + D = 0 , \qquad A, D \in \mathbb{R}, \quad \beta \in \mathbb{C}, \quad |\beta|^2 > AD . $$ {#eq:conf-circle}
For $A \ne 0$ this is the circle with the centre $-\beta/A$ and the radius $\sqrt{|\beta|^2 - AD}/|A|$, and for $A = 0$ it is a line. This is @eq:hol-circle-equation in complex form.

::: theorem thm:conf-circles (Circles go to circles) {lean="none: needs the circles of the extended plane and a split of a map into simple maps; the proof is long"}
A Möbius transformation maps each circle in $\hat{\mathbb{C}}$ onto a circle in $\hat{\mathbb{C}}$.
:::

::: proof
By @eq:conf-mobius-factors it is enough to check the four kinds of factors. Translations, scalings and turns map circles to circles and lines to lines. For the inversion put $z = \frac{1}{w}$ in @eq:conf-circle and multiply by $w \bar w$. This gives
$$ D w \bar w + \beta w + \bar\beta \bar w + A = 0 , $$
an equation of the same form with $A$ and $D$ exchanged and $\beta$ replaced by $\bar\beta$, and with the same condition $|\beta|^2 > AD$. The points $z = 0$ and $z = \infty$ go to $w = \infty$ and $w = 0$. They lie on the first circle when $D = 0$ or $A = 0$, and their images lie on the second circle for the same reason.
:::

So a Möbius map sends a circle through its pole $-d/c$ to a line, and every other circle to a circle. @fig:conf-mobius-grid shows the image of a square grid: each grid line goes to an arc of a circle through $T(\infty)$.

::: figure fig:conf-mobius-grid {fig=n5-conf-mobius-grid width=0.66 panels=2}
(a) The grid of the lines $x = k/4$ and $y = k/4$, $-4 \le k \le 4$, in the square $[-1, 1]^2$. (b) Its image under $T(z) = \frac{z + 1}{z - 2}$. Each grid line extends to a line through $\infty$, so its image is an arc of a circle through $T(\infty) = 1$. The line $y = 0$ passes through the pole $2$, and its image is a segment of the real axis. The images of the horizontal and the vertical lines meet at right angles.
:::

::: check chk:conf-mobius
1. Find the matrix of the composition of $z \mapsto \frac{z + 1}{z}$ with $z \mapsto 2z - 1$, in both orders.
2. Find the inverse of $T(z) = \frac{2z + i}{z - i}$.
3. Find the image of the circle $|z - 1| = 1$ under $z \mapsto \frac{1}{z}$.
:::
