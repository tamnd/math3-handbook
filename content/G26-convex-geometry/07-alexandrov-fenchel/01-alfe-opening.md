---
title: Lines through a quadratic form
---

## The inequality in the plane

Let $K$ and $L$ be convex bodies in $\mathbb{R}^2$. By @eq:mixv-binomial the area of $K + tL$ for $t \ge 0$ is
$$ p(t) = \operatorname{vol}(K + tL) = \operatorname{vol}(K) + 2V(K, L) \, t + \operatorname{vol}(L) \, t^2 . $$
By @thm:mixv-first with $n = 2$,
$$ V(K, L)^2 \ge \operatorname{vol}(K) \operatorname{vol}(L) . $$ {#eq:alfe-plane}
So the discriminant of $p$ is not negative, and the polynomial $p$, which is positive for $t \ge 0$, has two real roots, both $\le 0$. The roots tell us nothing about areas, since the parameter $t$ is negative there. The inequality is a statement about a quadratic form, and the rest of the chapter makes this precise.

::: example ex:alfe-rectangles (Two rectangles)
Let $K = [0, 1] \times [0, 2]$ and $L = [0, 2] \times [0, 1]$. Then $K + tL = [0, 1 + 2t] \times [0, 2 + t]$, so
$$ p(t) = (1 + 2t)(2 + t) = 2 + 5t + 2t^2 . $$
So $V(K, L) = 5/2$, and @eq:alfe-plane reads $25/4 \ge 2 \cdot 2 = 4$. The roots of $p$ are $-1/2$ and $-2$.
:::

## The form of the rectangles

A rectangle $[0, a] \times [0, b]$ with $a, b > 0$ is given by the vector $(a, b)$, and translations do not change mixed volumes. For two rectangles $(a, b)$ and $(c, d)$ the sum has the sides $a + c$ and $b + d$. As in @ex:alfe-rectangles,
$$ \operatorname{vol}\big( (a, b) + t(c, d) \big) = (a + tc)(b + td) = ab + (ad + bc) t + cd \, t^2 , $$
so the mixed area is
$$ V\big( (a, b), (c, d) \big) = \frac{ad + bc}{2} . $$ {#eq:alfe-rectangle-form}
The right side makes sense for all vectors $x = (a, b)$ and $y = (c, d)$ of $\mathbb{R}^2$. It is the symmetric bilinear form $Q(x, y) = x^{\mathsf T} M y$ with the matrix
$$ M = \begin{bmatrix} 0 & 1/2 \\ 1/2 & 0 \end{bmatrix} , $$
whose eigenvalues are $1/2$ and $-1/2$. In the coordinates $s = (a + b)/2$ and $d = (a - b)/2$ we get $Q(x, x) = ab = s^2 - d^2$. The form is positive on the line of $(1, 1)$ and negative on the line of $(1, -1)$.

Panel (a) of @fig:alfe-rectangles shows the rectangles $K$, $L$ and $K + L$. Panel (b) shows the plane of the vectors $(a, b)$. The rectangles of area $2$ lie on the hyperbola $ab = 2$, and the rectangles of positive area fill the quadrant $a, b > 0$, which lies in the cone $Q(x, x) > 0$. The segment from $K$ to $L$ lies above the hyperbola: its midpoint $(3/2, 3/2)$ has the area $9/4 > 2$.

::: figure fig:alfe-rectangles {fig=g26-alfe-rectangles width=0.9}
(a) The rectangles $K = [0, 1] \times [0, 2]$ and $L = [0, 2] \times [0, 1]$ and their sum $K + L = [0, 3]^2$. (b) The plane of the side vectors $(a, b)$, with the hyperbola $ab = 2$ of the rectangles of area $2$, the points $K = (1, 2)$ and $L = (2, 1)$, and the segment between them, which lies above the hyperbola.
:::

## Cauchy and Schwarz turned around

For an inner product the inequality of Cauchy and Schwarz says $\langle x, y \rangle^2 \le \langle x, x \rangle \langle y, y \rangle$ (@thm:cauchy-schwarz). For the form $q(x, y) = x_1 y_1 - x_2 y_2$ on $\mathbb{R}^2$ a direct computation gives
$$ (x_1 y_1 - x_2 y_2)^2 - (x_1^2 - x_2^2)(y_1^2 - y_2^2) = (x_1 y_2 - x_2 y_1)^2 . $$
So $q(x, y)^2 \ge q(x, x) q(y, y)$ for all $x, y \in \mathbb{R}^2$: the inequality is reversed. Up to the factor $1/2$ and a change of coordinates, $q$ is the form of the rectangles, and the reversed inequality is @eq:alfe-plane for rectangles.

In more variables the reversed inequality needs a condition. Take $q(x, y) = x_1 y_1 - x_2 y_2 - x_3 y_3$ on $\mathbb{R}^3$, and $x = e_2$, $y = e_3$. Then $q(x, y) = 0$ but $q(x, x) q(y, y) = (-1)(-1) = 1$. The reversed inequality fails, but in @sec:alfe-forms we prove that it holds whenever $q(y, y) \ge 0$.

The title of this section describes the geometry. Fix $y$ with $q(y, y) > 0$ and any $x$. On the line through $y$ in the direction $x$,
$$ q(y + tx, y + tx) = q(y, y) + 2t \, q(x, y) + t^2 q(x, x) . $$
The reversed inequality says that this quadratic polynomial in $t$ has real roots, so each such line leaves the cone $q > 0$. For the form $x_1^2 - x_2^2 - x_3^2$ the cone is the double cone of @fig:alfe-cone in @sec:alfe-forms. A line in a plane where $q$ is positive definite would stay in the cone, and a form with one positive direction has no such plane.

## The plan of the chapter

For convex bodies $C_3, \dots, C_n$ in $\mathbb{R}^n$, the function $(K, L) \mapsto V(K, L, C_3, \dots, C_n)$ is symmetric and linear in each body. Differences of support functions turn it into a symmetric bilinear form, as the side vectors did for rectangles. The **Alexandrov-Fenchel inequality**
$$ V(K, L, C_3, \dots, C_n)^2 \ge V(K, K, C_3, \dots, C_n) \, V(L, L, C_3, \dots, C_n) $$ {#eq:alfe-af}
says that this form has exactly one positive direction.

Section 7.2 proves the algebra: four conditions for one positive direction and a lemma on matrices with entries $\ge 0$ off the diagonal. Section 7.3 makes mixed volumes of polytopes with one normal fan into a multilinear form on $\mathbb{R}^m$, where $m$ is the number of facets. Section 7.4 proves @eq:alfe-af for such polytopes by induction on $n$, and Section 7.5 extends it to all convex bodies and draws consequences. Sections 7.6 and 7.7 give the inequality for mixed discriminants and Stanley's inequality for posets. Section 7.8 is about equality.

::: check chk:alfe-opening

1. Find $V(K, L)$ and the roots of $\operatorname{vol}(K + tL)$ for $K = [0, 1]^2$ and $L = [0, 3] \times [0, 1]$.
2. For which rectangles $L$ does equality hold in @eq:alfe-plane when $K = [0, 1]^2$?
3. Find $x, y \in \mathbb{R}^3$ with $q(y, y) < 0$ and $q(x, y)^2 < q(x, x) q(y, y)$ for $q(x, y) = x_1 y_1 - x_2 y_2 - x_3 y_3$.
:::
