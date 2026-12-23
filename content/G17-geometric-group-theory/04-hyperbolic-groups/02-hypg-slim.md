---
title: Slim triangles
---

For $r \geq 0$ the $r$-neighbourhood of a set $A$ is $N_r(A) = \{ p : d(p, A) \leq r \}$. A geodesic triangle with the corners $x, y, z$ consists of three geodesics $[x, y]$, $[y, z]$ and $[z, x]$, its sides.

::: definition def:hypg-slim (Slim triangle)
Let $\delta \geq 0$. A **slim triangle** with the constant $\delta$ is a geodesic triangle in which each side lies in the $\delta$-neighbourhood of the union of the two other sides.
:::

::: definition def:hypg-hyperbolic (Hyperbolic space)
A geodesic metric space is $\delta$-hyperbolic if all its geodesic triangles are slim with the constant $\delta$. It is a **Gromov hyperbolic space** if it is $\delta$-hyperbolic for some $\delta \geq 0$.
:::

A $\delta$-hyperbolic space is also $\delta'$-hyperbolic for each $\delta' \geq \delta$. By @prop:hypg-plane the plane $\mathbb{H}^2$ is hyperbolic with $\delta = \log(1 + \sqrt2)$. A bounded space is hyperbolic, with its diameter as constant. The Euclidean plane is not hyperbolic.

::: example ex:hypg-tree (Trees)
Let $T$ be a tree with edges of length $1$. Between two points there is one path without backtracking, and it is the only geodesic. In a triangle the paths $[x, y]$ and $[x, z]$ have a common first part $[x, m]$. The path from $y$ to $m$ and on to $z$ has no backtracking, so it is $[y, z]$. So each side lies in the union of the two others, and $T$ is $0$-hyperbolic.
:::

::: example ex:hypg-lattice (The lattice is not hyperbolic)
Take the Cayley graph of $\mathbb{Z}^2$ for the generators $(1, 0)$ and $(0, 1)$, and the corners $(0, 0)$, $(2n, 0)$, $(0, 2n)$. Let the side from $(2n, 0)$ to $(0, 2n)$ go through $(2n, 2n)$. Its length is $4n$, the distance of its ends, so it is a geodesic. The point $(n, 2n)$ on it has the distance $n$ from the side on the vertical axis and $2n$ from the other side. So no $\delta$ works for all $n$. The other choice, a staircase, does not help: one bad triangle is enough.
:::

A polygon with $n \geq 3$ geodesic sides in a $\delta$-hyperbolic space has a similar property: each side lies in the $(n - 2)\delta$-neighbourhood of the union of the others. Draw the diagonal that cuts off one of the other sides, and use induction. For quadrilaterals the constant is $2\delta$.

## The Gromov product

How long do two geodesics from the same point $o$ stay together? In a tree the answer is a formula.

::: definition def:hypg-gromov-product (Gromov product)
Let $X$ be a metric space and $o, y, z \in X$. The **Gromov product** of $y$ and $z$ at $o$ is
$$ (y \mid z)_o = \tfrac12 \bigl( d(o, y) + d(o, z) - d(y, z) \bigr) . $$
:::

By the triangle inequality $0 \leq (y \mid z)_o \leq \min(d(o, y), d(o, z))$, and $(o \mid z)_y + (y \mid z)_o = d(o, y)$. So each triangle has a tripod with the same three distances between its ends: its legs have the lengths $(y \mid z)_o$, $(o \mid z)_y$ and $(o \mid y)_z$ (@fig:hypg-product). In a tree the triangle is this tripod, and $(y \mid z)_o$ is the length of the common part of $[o, y]$ and $[o, z]$.

::: figure fig:hypg-product {fig=g17-hypg-product width=1.0}
(a) A triangle in the disc model. The three marked points divide the sides into the lengths of the Gromov products. (b) The tripod with the same distances between its ends.
:::

::: example ex:hypg-words (Common beginnings of words)
In the free group $F(a, b)$ let $g = ab^2a$, $h = ab^{-1}a$ and $k = ab^2b$, all reduced words. The Cayley graph is a tree. So $(g \mid h)_1 = 1$, the length of the common beginning $a$, and $(g \mid k)_1 = 3$ for the beginning $ab^2$. As a test, $g^{-1}k = a^{-1}b$ has the length $2$ and $\frac12(4 + 4 - 2) = 3$.
:::

::: lemma lem:hypg-product (Products and distances)
Let $X$ be $\delta$-hyperbolic and $o, y, z \in X$.

1. $(y \mid z)_o \leq d(o, [y, z]) \leq (y \mid z)_o + 2\delta$.
2. If $p \in [o, y]$ and $q \in [o, z]$ have the same distance $t \leq (y \mid z)_o$ from $o$, then $d(p, q) \leq 4\delta$.
:::

::: proof
1. Let $p \in [y, z]$. Then $d(o, y) \leq d(o, p) + d(p, y)$ and $d(o, z) \leq d(o, p) + d(p, z)$. The sum gives $(y \mid z)_o \leq d(o, p)$. The side $[y, z]$ is the union of its closed parts within $\delta$ of $[o, y]$ and within $\delta$ of $[o, z]$. The first contains $y$ and the second $z$, and $[y, z]$ is connected. So some $p \in [y, z]$ and points $u \in [o, y]$, $v \in [o, z]$ have $d(p, u) \leq \delta$ and $d(p, v) \leq \delta$. Now
$$ d(y, z) = d(y, p) + d(p, z) \leq d(y, u) + d(v, z) + 2\delta \leq d(o, y) + d(o, z) - 2d(o, p) + 4\delta , $$
since $d(y, u) = d(o, y) - d(o, u)$ and $d(o, u) \geq d(o, p) - \delta$, and the same for $v$. So $d(o, p) \leq (y \mid z)_o + 2\delta$.

2. In the same way some $p_0 \in [o, y]$ is within $\delta$ of a point $q_0 \in [o, z]$ and of a point of $[y, z]$. Put $e_1 = d(o, p_0) + d(p_0, z) - d(o, z)$ and $e_2 = d(y, p_0) + d(p_0, z) - d(y, z)$. Both lie in $[0, 2\delta]$, and $2(y \mid z)_o = 2d(o, p_0) - e_1 + e_2$. So $\lvert d(o, p_0) - (y \mid z)_o \rvert \leq \delta$.

Let $t > d(o, p_0)$. Then $a = d(p, p_0) = t - d(o, p_0) \leq \delta$, and $\lvert d(o, q_0) - t \rvert \leq \delta + a$. So $d(p, q) \leq d(p, p_0) + d(p_0, q_0) + d(q_0, q) \leq a + \delta + \delta + a \leq 4\delta$.

Let $t \leq d(o, p_0)$. In the triangle $o, p_0, q_0$ the point $p$ is within $\delta$ of a point $u$ of $[o, q_0]$ or of $[p_0, q_0]$. If $u \in [o, q_0]$, then $\lvert d(o, u) - t \rvert \leq \delta$ and $d(p, q) \leq 2\delta$. If $u \in [p_0, q_0]$, let $a = d(p, p_0)$ and $b = d(p, q_0)$. Then $a + b \leq 2\delta + d(p_0, q_0) \leq 3\delta$ and $d(q_0, q) = \lvert d(o, q_0) - t \rvert \leq a + \delta$. So $d(p, q) \leq b + a + \delta \leq 4\delta$.
:::

## A condition with four points

::: proposition prop:hypg-four-points (The condition with four points)
Let $X$ be a metric space and $\eta \geq 0$. Consider the inequality
$$ (x \mid z)_o \geq \min\bigl( (x \mid y)_o, (y \mid z)_o \bigr) - \eta . $$ {#eq:hypg-four-points}

1. If $X$ is $\delta$-hyperbolic, then @eq:hypg-four-points holds with $\eta = 3\delta$ for all $o, x, y, z \in X$.
2. If $X$ is geodesic and @eq:hypg-four-points holds with $\eta$ for all $o, x, y, z \in X$, then $X$ is $4\eta$-hyperbolic.
3. If @eq:hypg-four-points holds with $\eta$ for one $o$ and all $x, y, z \in X$, then it holds with $2\eta$ for all $o, x, y, z \in X$.
:::

::: proof
1. By @lem:hypg-product some $p \in [x, z]$ has $d(o, p) \leq (x \mid z)_o + 2\delta$. It is within $\delta$ of a point $w$ of $[x, y]$ or $[y, z]$. Then $d(o, w) \leq (x \mid z)_o + 3\delta$, and by the same lemma $d(o, w)$ is at least $(x \mid y)_o$ or at least $(y \mid z)_o$.

2. Let $p$ lie on the side $[x, y]$ of a triangle $x, y, z$. Since $(y \mid z)_x + (x \mid z)_y = d(x, y)$, we have $d(x, p) \leq (y \mid z)_x$ or $d(y, p) \leq (x \mid z)_y$. Both cases are alike, so let $t = d(x, p) \leq (y \mid z)_x$. Let $q \in [x, z]$ have the distance $t$ from $x$. Then $(p \mid y)_x = t$ and $(z \mid q)_x = t$. We use the inequality at $x$ twice:
$$ (y \mid q)_x \geq \min\bigl( (y \mid z)_x, t \bigr) - \eta = t - \eta , \qquad (p \mid q)_x \geq \min\bigl( t, (y \mid q)_x \bigr) - \eta \geq t - 2\eta . $$
But $(p \mid q)_x = t - \frac12 d(p, q)$. So $d(p, q) \leq 4\eta$.

3. Write $(x \mid y)$ for the product at the one point $o$. We claim that for all $x, y, z, t$
$$ (x \mid y) + (z \mid t) \geq \min\bigl( (x \mid z) + (y \mid t), \; (x \mid t) + (y \mid z) \bigr) - 2\eta . $$
The claim does not change if we exchange $x$ and $y$, or $z$ and $t$. So let $(x \mid z)$ be the largest of the four products on the right. Then $(x \mid y) \geq \min((x \mid z), (z \mid y)) - \eta = (y \mid z) - \eta$ and $(z \mid t) \geq \min((z \mid x), (x \mid t)) - \eta = (x \mid t) - \eta$. The sum proves the claim. Now insert the definition of the products. The distances from $o$ cancel, and the claim says
$$ d(x, y) + d(z, t) \leq \max\bigl( d(x, z) + d(y, t), \; d(x, t) + d(y, z) \bigr) + 4\eta . $$
The same calculation at the base point $t$ shows that this is @eq:hypg-four-points at $t$ with $2\eta$, for the points $x, z, y$ in place of $x, y, z$.
:::

The last lines of the proof give a form of the condition with no base point. The inequality @eq:hypg-four-points with $\eta$ for all $o$ is the same as
$$ d(x, y) + d(z, t) \leq \max\bigl( d(x, z) + d(y, t), \; d(x, t) + d(y, z) \bigr) + 2\eta \qquad \text{for all } x, y, z, t . $$ {#eq:hypg-four-sums}
Four points divide into two pairs in three ways, which gives three sums of distances. So the least $\eta$ is half of the largest possible difference between the largest and the second largest sum. In a tree the two largest sums are always equal, so $\eta = 0$. This form makes sense in each metric space, also in a finite one, and Section 4.9 computes with it.

From now on "$\delta$-hyperbolic" always means the condition of @def:hypg-hyperbolic with slim triangles, and @eq:hypg-four-points then holds with $3\delta$.

::: check chk:hypg-slim
1. Compute $(g \mid h)_1$ in $\mathbb{Z}^2$ for $g = (n, 0)$ and $h = (0, n)$, and for $g = (n, n)$ and $h = (n, 0)$.
2. The four points $(0, 0), (n, 0), (0, n), (n, n)$ of $\mathbb{Z}^2$: what are the three sums of @eq:hypg-four-sums, and which $\eta$ do they need?
3. Is a circle of length $1$ hyperbolic? Is the disjoint union of circles of length $n = 1, 2, 3, \dots$, joined at one common point, hyperbolic?
:::
