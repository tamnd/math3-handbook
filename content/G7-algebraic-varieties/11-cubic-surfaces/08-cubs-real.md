---
title: Real lines and special surfaces
---

## Surfaces over the real numbers

Let $F$ be a form of degree $3$ with real coefficients that is smooth over $\mathbb{C}$. The surface has $27$ complex lines. How many of them have real equations?

::: theorem thm:cubs-real (Real lines) {lean="none: Mathlib has no real lines on real cubic surfaces with the topology of the space of these surfaces, so this count has no statement there"}
A smooth cubic surface with real coefficients has $27$, $15$, $7$ or $3$ real lines. Each of the four numbers occurs.
:::

Segre studied these surfaces in detail [@segre1942]. @exr:cubs-real-lines gives a proof that there are no other numbers. We show here that the four numbers occur. Take six points in general position for cubics such that $r$ pairs of them are exchanged by the complex conjugation, and the other $6 - 2r$ are real. Such points exist, because the conditions of general position exclude only the zeros of finitely many polynomials other than $0$. The space $W$ of the cubics through them has a basis with real coefficients. So the surface has a real equation. The conjugation acts on the notation of Schläfli like the permutation of the six points. The real lines are $6 - 2r$ lines $a_i$, as many $b_i$, and the $c_{ij}$ with two real points or with an exchanged pair. In all these are
$$ 2(6 - 2r) + \binom{6 - 2r}{2} + r = 27, \ 15, \ 7, \ 3 \qquad \text{for } r = 0, 1, 2, 3 . $$ {#eq:cubs-real-count}

::: example ex:cubs-real-family (One family for the four numbers)
For real $\alpha, \gamma \ne 0$ consider the surface
$$ \alpha(x^3 + y^3) + \gamma(z^3 + w^3) = (x + y + z + w)^3 . $$ {#eq:cubs-real-family}
It contains the line $x + y = z + w = 0$. A program finds the other lines with the five planes of @sec:cubs-planes. The pairs $(\alpha, \gamma) = (1, 1)$, $(\frac{1}{2}, 3)$, $(2, 5)$, $(5, 5)$ give $27$, $15$, $7$ and $3$ real lines (@fig:cubs-real).
:::

::: figure fig:cubs-real {fig=g7-cubs-real width=0.85}
Four real cubic surfaces of the family @eq:cubs-real-family with all their real lines: $27$, $15$, $7$ and $3$. Only the part in a ball is drawn.
:::

## The surface of Clebsch

The surface with $(\alpha, \gamma) = (1, 1)$ has a more symmetric form with five coordinates.

::: definition def:cubs-clebsch (Clebsch diagonal surface)
Let $\operatorname{char} k \ne 3, 5$. The **Clebsch diagonal surface** is the set of the points $[x_0 : \dots : x_4] \in \mathbb{P}^4$ with
$$ x_0 + x_1 + x_2 + x_3 + x_4 = 0 , \qquad x_0^3 + x_1^3 + x_2^3 + x_3^3 + x_4^3 = 0 . $$ {#eq:cubs-clebsch}
:::

::: lean def:cubs-clebsch
:::

The first equation describes a $\mathbb{P}^3$, so this is a cubic surface. It is smooth: at a singular point the derivatives $3x_i^2$ of the second equation are all equal, so $x_i = \pm 1$ after scaling. The sum of five signs is $\pm 1$, $\pm 3$ or $\pm 5$, and it is not $0$ in $k$. In characteristic $5$ the point $[1 : 1 : 1 : 1 : 1]$ is singular, and in characteristic $3$ the second equation is the cube of the first one.

::: proposition prop:cubs-clebsch (The lines of the Clebsch surface) {lean="none: the 27 lines of the Clebsch surface need the solution of the equations of a line in the surface, a computation that Mathlib does not give as a short proof"}
Let $\rho \in k$ with $\rho^2 + \rho = 1$. The $27$ lines of the Clebsch diagonal surface are

- the $15$ lines $x_i + x_j = x_k + x_l = x_m = 0$, where $i, j, k, l, m$ are the five indices in some order;
- the $12$ lines that come from the line with $x_{i - 1} + x_{i + 1} = \rho x_i$ for all $i$ (indices modulo $5$) by a permutation of the coordinates.

Over $\mathbb{R}$ all $27$ lines are real.
:::

::: proof
On a line of the first kind the coordinates and their cubes cancel in pairs. There are $5 \cdot 3 = 15$ such lines. Let $\zeta \ne 1$ be a fifth root of $1$. Then $\zeta + \zeta^{-1}$ is a root of $\rho^2 + \rho = 1$, and we choose $\zeta$ such that it is $\rho$. The points with $x_i = s\zeta^i + t\zeta^{-i}$ form a line with $x_{i - 1} + x_{i + 1} = \rho x_i$. We have $\sum_i \zeta^{ni} = 0$ if $5$ does not divide $n$. The first equation needs this for $n = \pm 1$. The cubes $(s\zeta^i + t\zeta^{-i})^3$ contain only the powers $\zeta^{\pm 3i}$ and $\zeta^{\pm i}$, so the second equation holds too.

A permutation puts the five indices on a circle in another order. There are $5!/10 = 12$ such circles up to rotation and reflection. No two coordinates are proportional on such a line, so it is not of the first kind. The line determines the circle: the neighbours of $i$ are the only pair $j, k$ with $x_j + x_k = \rho x_i$. For the other two indices the sum is $-(1 + \rho)x_i$, and $-(1 + \rho) \ne \rho$ because $\operatorname{char} k \ne 5$. If only $j$ is a neighbour of $i$, then $x_j + x_k = \rho x_i$ makes $x_k$ equal to the coordinate of the other neighbour, but no two coordinates are proportional. So we have $15 + 12 = 27$ lines. The root $\rho = (-1 + \sqrt{5})/2$ is real.
:::

## Eckardt points

::: proposition prop:cubs-eckardt (Eckardt points of the two surfaces) {lean="none: the Eckardt points of the Fermat and the Clebsch surfaces need all lines of these surfaces, a computation that Mathlib does not give as a short proof"}
The Fermat surface has $18$ Eckardt points if $\operatorname{char} k \ne 2, 3$, and $45$ if $\operatorname{char} k = 2$. The Clebsch diagonal surface has $10$ if $\operatorname{char} k \ne 2, 3, 5$: the points with the coordinates $1, -1, 0, 0, 0$ in some order.
:::

::: proof
*Fermat.* The permutations of the coordinates and the multiplications of coordinates by cube roots of $1$ join all $27$ lines (@exr:cubs-fermat-group). So it is enough to look at the line $l$ of @ex:cubs-fermat-planes. By @eq:cubs-fermat-conic the residual conic meets $l$ where $\lambda x^2 + \mu z^2 = 0$. The three lines of a tritangent plane pass through one point exactly when this is one point. If $\operatorname{char} k \ne 2$, this holds only for $\lambda = 0$ and $\mu = 0$. So $l$ contains two Eckardt points, and their number is $27 \cdot 2/3 = 18$. In characteristic $2$ it is one point in each of the five planes. These five points of $l$ are different, and the number is $27 \cdot 5/3 = 45$.

*Clebsch.* Let $l$ be the line $u = v = 0$ with $u = x_0 + x_1$ and $v = x_2 + x_3$. Then $x_4 = -u - v$, and the sum of the cubes is
$$ u(u^2 - 3x_0x_1) + v(v^2 - 3x_2x_3) - (u + v)^3 . $$
On $l$ we have $x_1 = -x_0$ and $x_3 = -x_2$. So as before the residual conic of the plane $\mu u = \lambda v$ meets $l$ where $\lambda x_0^2 + \mu x_2^2 = 0$. So $l$ contains exactly two Eckardt points, with $x_0 = 0$ and with $x_2 = 0$. They are in the list. The same holds for all $15$ lines of the first kind.

It remains to see that each tritangent plane contains a line of the first kind. The planes $u = 0$, $v = 0$ and $x_4 = 0$ through $l$ contain, besides $l$, six lines of the first kind. The other eight lines of the first kind do not meet $l$, since a common point has only coordinates $0$. So three planes through $l$ contain three lines of the first kind, and two planes contain one. This gives $15 \cdot 3/3 + 15 \cdot 2 = 45$ planes. By @prop:cubs-numbers these are all.
:::

## A singular surface

::: example ex:cubs-cayley (The surface of Cayley)
Consider the surface
$$ xyz + xyw + xzw + yzw = 0 $$ {#eq:cubs-cayley}
in any characteristic. At a singular point the four derivatives $yz + yw + zw$, and so on, are $0$. If no coordinate is $0$, let $e$ be the sum of the four numbers $1/x$, $1/y$, $1/z$, $1/w$. The equation says $e = 0$, and the first derivative says $e - 1/x = 0$. This is a contradiction. If $x = 0$, then the other three derivatives give $zw = yw = yz = 0$, so two more coordinates are $0$. So the singular points are the four coordinate points. Near $[0 : 0 : 0 : 1]$ the equation is $xy + xz + yz + xyz = 0$, and by @lem:cubs-conic its quadratic part is not a product. So the surface looks there like a cone over a smooth conic. The six lines through two of the points lie on the surface, and also the line $x + y = z + w = 0$ and the two lines of the other pairings. There are no other lines (@exr:cubs-cayley-lines), so there are $9$ and not $27$ (@fig:cubs-cayley).
:::

::: figure fig:cubs-cayley {fig=g7-cubs-cayley width=0.72}
The surface of Cayley with its four singular points and its nine lines. Six lines are the edges of the tetrahedron with these points as corners. The other three lie in one plane.
:::

::: check chk:cubs-real
1. Which of the lines in @prop:cubs-clebsch have equations with rational coefficients?
2. How many Eckardt points of the Fermat surface have real coordinates?
3. In which plane do the three lines of the Cayley surface that are not edges of the tetrahedron lie?
:::
