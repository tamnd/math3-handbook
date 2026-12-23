---
title: Which families are good
---

## Two families of rings

We compare the two families of @fig:flm-opening by their rings of functions. Let $k$ be a field.

The family of hyperbolas is the morphism $\mathbb{A}^2_k \to \mathbb{A}^1_k$, $(x, y) \mapsto xy$. Its ring is $B = k[x, y]$, a module over $A = k[t]$ with $t = xy$. By @eq:flt-xy-basis it is free, with the basis
$$ 1,\ x,\ x^2,\ \dots,\ y,\ y^2,\ \dots . $$ {#eq:flm-xy-basis}
The ring of the fibre over $t = c$ is $k[x, y]/(xy - c)$, and it has the same basis over $k$. This holds for $c \neq 0$, where the fibre is one smooth curve, and for $c = 0$, where it is two lines. A function on one fibre is a finite sum $\sum a_ix^i + \sum b_jy^j$. If the $a_i$ and $b_j$ depend on $t$, then it is a function on all fibres. No function appears or disappears at $t = 0$.

The blow-up has a chart with the coordinates $x$ and $u$ and the map $(x, u) \mapsto (x, xu)$ to the plane. Its ring $k[x, u]$ is a module over $k[x, y]$ with $y = xu$. The two functions $1$ and $u$ satisfy the relation
$$ y \cdot 1 - x \cdot u = 0 . $$ {#eq:flm-blow-up-relation}
Over a point $(a, b)$ with $a \neq 0$ it says that $u$ is the constant $b/a$. Over the origin it says $0 = 0$, and there $u$ is free to move on a line. So the fibre over the origin has more functions than its neighbours: $1, u, u^2, \dots$ become independent. The relation has coefficients that vanish at the origin, and it does not come from simpler relations without this defect. The equational criterion (A7, @thm:flt-equational) says that a module is flat exactly when this never happens.

## More and fewer points

::: example ex:flm-small (Four small families)
1. Let $B = k[t, y]/(ty)$ over $k[t]$. The fibre over $t = c$ is $\operatorname{Spec} k[y]/(cy)$, one point for $c \neq 0$ and a line for $c = 0$. The function $y$ is $0$ away from $t = 0$, and it is not $0$ at $t = 0$. We have $t \cdot y = 0$, so $B$ has torsion and is not flat.
2. Let $B = k[t, x]/(x^2 - t)$. For $c \neq 0$ the fibre has two points $\pm\sqrt{c}$, if the characteristic is not $2$ and $c$ is a square. For $c = 0$ it has one point. But $B$ is free over $k[t]$ with the basis $1, x$. The fibre over $0$ is $\operatorname{Spec} k[x]/(x^2)$, a point with a ring of dimension $2$. So it still counts as two points.
3. Let $B = \mathbb{Z}[1/2]$ over $\mathbb{Z}$, as in @ex:aff-half-fibres. The fibre over each odd prime is one point, and the fibre over $2$ is empty. $B$ is a localization of $\mathbb{Z}$, so it is flat (@prop:flt-limits).
4. Let $B = \mathbb{Z}[x]/(6x)$. Over the primes $2$ and $3$ the fibre is a line, and it is one point over all other points of $\operatorname{Spec}\mathbb{Z}$. The element $x$ is torsion, and $B$ is not flat.
:::

A flat family can lose points: in the third example the point $x = 1/2$ over $p$ goes to infinity for $p = 2$. In @sec:aff-fibres the number of points, counted with degrees, was constant for a free algebra of finite rank. Flatness does not give this. It forbids that something *appears* over a special point. For a finite flat morphism nothing can go to infinity, and the number is constant (@exr:flm-degree).

::: check chk:flm-opening
1. Write $x^3y^2 + xy + y^4$ in the basis @eq:flm-xy-basis with coefficients in $k[t]$.
2. For which $c$ is the ring $k[x, y]/(xy - c)$ a domain? Does flatness see the difference?
3. Is $k[t, x]/(tx - 1)$ flat over $k[t]$? Which fibres are empty?
4. Find a nonzero torsion element of $k[t, x]/(t^2x - t)$ over $k[t]$.
:::
