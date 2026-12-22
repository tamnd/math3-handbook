---
title: Rational points of a circle
---

## One point gives all the others

Let $\operatorname{char} k \ne 2$, and let $C$ be the circle $x^2 + y^2 = 1$. The point $P = (-1, 0)$ lies on $C$. A line through $P$ with slope $t$ is $y = t(x + 1)$. At a common point with $C$ we have
$$ 0 = x^2 + t^2(x + 1)^2 - 1 = (x + 1)\bigl( (1 + t^2)x - (1 - t^2) \bigr) . $$
The first factor is $P$. If $t^2 \ne -1$, the second factor gives one more point:
$$ (x, y) = \left( \frac{1 - t^2}{1 + t^2} , \ \frac{2t}{1 + t^2} \right) , \qquad t = \frac{y}{x + 1} . $$ {#eq:mrat-circle}
The two formulas are inverse to each other. For the first point $x + 1 = \frac{2}{1 + t^2}$, so $\frac{y}{x + 1} = t$. Conversely, each point of $C$ except $P$ is the second point on its line through $P$. Both formulas use only the operations of a field. So a rational $t$ gives a rational point, and every rational point of $C$ except $P$ comes from a rational $t$.

::: example ex:mrat-triples (Right triangles with integer sides)
For $t = m/n$ the point is $\left( \frac{n^2 - m^2}{n^2 + m^2}, \frac{2mn}{n^2 + m^2} \right)$. Without the denominator we get $(n^2 - m^2)^2 + (2mn)^2 = (n^2 + m^2)^2$. The values $t = \tfrac12$ and $t = \tfrac23$ give the triples $(3, 4, 5)$ and $(5, 12, 13)$.
:::

## A map with two formulas

What is the value of $t$ at $P$ itself? The formula $y/(x + 1)$ gives $0/0$. The equation of the circle helps. It says $y \cdot y = (1 - x)(x + 1)$, so for points with $y \ne 0$
$$ \frac{y}{x + 1} = \frac{1 - x}{y} . $$ {#eq:mrat-two-formulas}
At $P$ the new formula is $2/0$. This is no element of $k$, but it is a point of the projective line. Write the slope as a point of $\mathbb{P}^1$ with homogeneous coordinates. Then
$$ \varphi(x, y) = [x + 1 : y] = [y : 1 - x] . $$ {#eq:mrat-circle-map}
At each point of $C$ at least one of the two expressions is not $[0 : 0]$, and if both make sense, they agree. So $\varphi$ is defined on all of $C$, and $\varphi(P) = [0 : 1]$. This is the slope of the vertical line, which is the tangent at $P$. The shadow of the lamp is the point at infinity of the wall.

There is a problem in the other direction, too. If $t = i$ is a square root of $-1$, then @eq:mrat-circle has the denominator $0$. In homogeneous coordinates the map is $[s : t] \mapsto [s^2 - t^2 : 2st : s^2 + t^2]$, and $[1 : \pm i]$ goes to $[2 : \pm 2i : 0] = [1 : \pm i : 0]$. These are the two points at infinity of $C$. So the projective closure of the circle and the projective line correspond to each other point by point, with no exception.

The example shows what a definition of a map must allow.

- A map can be defined at every point although no formula for it is defined at every point.
- A map should be given by quotients of polynomials near each point, and the quotients may change from point to point.
- With projective varieties, values that seemed infinite become points like all others.

The next section begins with functions, that is, with maps to $k$.

::: check chk:mrat-opening
1. Which point of the circle belongs to $t = \tfrac34$, and which triple of integers?
2. Compute $\varphi(1, 0)$ and $\varphi(0, 1)$ with both expressions in @eq:mrat-circle-map, where they make sense.
3. For which $t$ does the line $y = t(x + 1)$ meet the circle only in $P$, over $\mathbb{C}$?
:::
