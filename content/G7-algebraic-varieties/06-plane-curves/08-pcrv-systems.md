---
title: Curves with prescribed points
---

## Counting conditions

One conic passes through five points, if no four of them lie on a line (@prop:pvar-five-points). Each point gives one linear equation for the six coefficients. A double point gives more equations, because the first derivatives must also vanish.

Let $S_d$ be the space of the forms of degree $d$ in $x, y, z$, together with $0$. By @eq:pcrv-dimension its dimension is $\frac{1}{2}(d + 1)(d + 2)$. The curves of degree $d$ are the points of the projective space $\mathbb{P}(S_d)$.

::: definition def:pcrv-system (Linear systems)
Let $W \subseteq S_d$ be a linear subspace with $W \ne 0$. The set of the curves given by the nonzero elements of $W$ is a **linear system of plane curves** of degree $d$. Its *dimension* is $\dim W - 1$. A linear system of dimension $1$ is a *pencil*. A *base point* is a point that lies on all curves of the system.
:::

::: lean def:pcrv-system
:::

A pencil consists of the curves $sF + tG$ with $[s : t] \in \mathbb{P}^1$, where $F$ and $G$ are two different curves in it. Its base points are the common points of $F$ and $G$. Through any other point $p$ passes exactly one curve of the pencil, because $sF(p) + tG(p) = 0$ has one solution $[s : t]$.

::: proposition prop:pcrv-conditions (Conditions from multiple points) {lean="none: Mathlib has the homogeneous components of polynomials, but not the count of the linear conditions that a multiple point puts on forms of degree d"}
Let $p_1, \dots, p_r$ be different points of $\mathbb{P}^2$, and let $m_1, \dots, m_r \ge 0$ and $d \ge 1$ be integers. Let $W \subseteq S_d$ consist of $0$ and all forms $F$ with $m_{p_i}(F) \ge m_i$ for all $i$.

1. $W$ is a linear subspace of $S_d$, and its codimension is at most $\sum_i \frac{1}{2}m_i(m_i + 1)$.
2. For one point with $m_1 \le d + 1$ the codimension is exactly $\frac{1}{2}m_1(m_1 + 1)$.
:::

::: proof
First take one point $p$ and put $m = m_1$. By @prop:pcrv-invariant we may choose coordinates with $p = [0 : 0 : 1]$, since a change of coordinates gives a linear isomorphism of $S_d$. Write
$$ F = \sum_{i + j \le d} c_{ij}\,x^iy^jz^{d - i - j} . $$
Then $m_p(F) \ge m$ means $c_{ij} = 0$ for all $i + j < m$. These are linear equations for different coefficients. There are $l + 1$ pairs with $i + j = l$. If $m \le d + 1$, all these pairs belong to coefficients of $F$, so the codimension is
$$ 1 + 2 + \cdots + m = \tfrac{1}{2}m(m + 1) . $$
If $m > d + 1$, only $F = 0$ is left. Its codimension is $\frac{1}{2}(d + 1)(d + 2)$, which is smaller than $\frac{1}{2}m(m + 1)$.

For several points $W$ is the intersection of the spaces for the single points. The codimension of an intersection is at most the sum of the codimensions.
:::

So $W \ne 0$ as soon as $\frac{1}{2}(d + 1)(d + 2) > \sum_i \frac{1}{2}m_i(m_i + 1)$.

::: pitfall pit:pcrv-dependent (The conditions can depend on each other)
For several points the inequality can be strict. Take the conics with double points at two points $p \ne q$. The count gives $6$ conditions, and $\dim S_2 = 6$. But $L^2$ is such a conic, where $L$ is the line through $p$ and $q$. There is no other: by @prop:pcrv-lines $L$ is a component, and the remaining line also passes through both points. So the codimension is $5$.
:::

::: example ex:pcrv-grid (Cubics through nine points)
Let $\operatorname{char} k \ne 2$, and take the nine points $(a, b)$ with $a, b \in \{-1, 0, 1\}$. The space $S_3$ has dimension $10$. So we expect one cubic through nine points. But both $x^3 - xz^2$ and $y^3 - yz^2$ vanish at all nine points, and they are not proportional.

There are no others outside their pencil. Let $f$ have degree at most $3$ and vanish at the nine points. Subtract multiples of $x^3 - x$ and $y^3 - y$, so that no terms $x^3$ and $y^3$ are left. For fixed $b \in \{-1, 0, 1\}$ the polynomial $f(x, b)$ has degree at most $2$ and three zeros, so it is $0$. So each coefficient of $f$, seen as a polynomial in $x$, is a polynomial in $y$ of degree at most $2$ with three zeros. Hence $f = 0$. The nine points give only $8$ conditions.
:::

@fig:pcrv-pencil shows some of these cubics.

::: figure fig:pcrv-pencil {fig=g7-pcrv-pencil width=0.62}
Six curves of the pencil $s(x^3 - x) + t(y^3 - y)$, dashed for $st < 0$. All of them pass through the nine points of the grid.
:::

In Chapter 7 we show more: every cubic through eight of the points also passes through the ninth.

## A point of multiplicity one less than the degree

An irreducible curve of degree $d \ge 2$ has no point of multiplicity $d$, since a form of degree $d$ in two variables is a product of lines. Multiplicity $d - 1$ is possible: for $d = 3$ we get the singular cubics of @thm:pcrv-cubics.

::: proposition prop:pcrv-monoid (A point of multiplicity one less than the degree) {lean="none: Mathlib has no rational curves in P^2 and no lines through a point of multiplicity d - 1 as a parametrization"}
Let $F$ be an irreducible curve of degree $d \ge 2$ with a point $p$ of multiplicity $d - 1$. Then $V(F)$ is a rational curve.
:::

::: proof
Put $p$ at $[0 : 0 : 1]$. Then $F = z\,A(x, y) + B(x, y)$ with forms $A$ of degree $d - 1$ and $B$ of degree $d$. Both are nonzero, since $F$ is irreducible, $d \ge 2$, and $m_p(F) = d - 1$. They have no common factor. Now let $[s : t] \in \mathbb{P}^1$. The line through $p$ in the direction $(s, t)$ consists of $p$ and the points $[s : t : c]$. Such a point lies on $F$ if and only if $c\,A(s, t) + B(s, t) = 0$. If $A(s, t) \ne 0$, there is exactly one solution $c$. So we define
$$ \varphi : \mathbb{P}^1 \to V(F) , \qquad \varphi([s : t]) = [\,sA(s, t) : tA(s, t) : -B(s, t)\,] . $$ {#eq:pcrv-monoid}
The three forms have the same degree $d$. They have no common zero, since $A$ and $B$ have none. So $\varphi$ is a morphism, and its image lies in $V(F)$ because
$$ F(sA, tA, -B) = -B \cdot A(sA, tA) + B(sA, tA) = -BA^{d - 1}A + A^dB = 0 . $$
The rational map $[x : y : z] \mapsto [x : y]$ from $V(F)$ to $\mathbb{P}^1$ is an inverse where $A \ne 0$ and $(x, y) \ne (0, 0)$. So $V(F)$ and $\mathbb{P}^1$ are birational.
:::

So lines through $p$ parametrize the curve (@fig:pcrv-monoid).

::: figure fig:pcrv-monoid {fig=g7-pcrv-monoid width=0.6}
The quartic $x^4 + y^4 = xy(x + y)$ with its triple point. Each line through this point meets the curve in at most one further point.
:::

::: example ex:pcrv-monoid (A quartic with a triple point)
Let $\operatorname{char} k \ne 2$. The quartic of @fig:pcrv-monoid is $zA + B$ with $A = -xy(x + y)$ and $B = x^4 + y^4$. The forms $A$ and $B$ have no common factor, since $B$ is not $0$ at $(1, 0)$, $(0, 1)$ and $(1, -1)$. So the quartic is irreducible. In affine coordinates, the line $y = tx$ gives
$$ x = \frac{t(1 + t)}{1 + t^4} , \qquad y = \frac{t^2(1 + t)}{1 + t^4} . $$
The three tangents at the triple point are the lines for $t = 0$ and $t = -1$, and the line $x = 0$. For $t^4 = -1$ the point lies at infinity, and it is not real.
:::

So all irreducible singular cubics are rational. In contrast, the smooth cubic of @prop:mrat-cubic-not-rational is not.

::: check chk:pcrv-systems
1. How many quintics with a triple point at a given point $p$ do we have? Give the dimension of the linear system.
2. Two conics without a common component define a pencil. Can all its curves be singular? Try $x^2$ and $y^2$ for $\operatorname{char} k \ne 2$.
3. Use @eq:pcrv-monoid to find a parametrization of $y^2z = x^3$.
:::
