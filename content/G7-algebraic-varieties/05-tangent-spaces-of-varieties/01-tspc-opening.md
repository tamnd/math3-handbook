---
title: A corner without a derivative
---

## Lines through a point

A line touches a curve at $p$ if it meets the curve there with a double zero. For this we need only polynomials. Take the cone $X = V(F) \subseteq \mathbb{A}^3$ with $F = xz - y^2$, and a line through a point $p$ of $X$ with the direction $v = (a, b, c) \ne 0$. We put its points $p + tv$ into the equation and look at the powers of $t$.

At $p = (1, 1, 1)$ we get
$$ F(p + tv) = (1 + ta)(1 + tc) - (1 + tb)^2 = t(a + c - 2b) + t^2(ac - b^2) . $$ {#eq:tspc-cone-line}
There is no constant term, since $p$ lies on $X$. The line has a double zero at $t = 0$ exactly when $a + c = 2b$. These directions form a plane, the tangent plane at $p$. In characteristic $2$ the condition is $a + c = 0$, and this is a plane too.

At the vertex $o = (0, 0, 0)$ we get $F(tv) = t^2(ac - b^2)$. Now every line through $o$ has at least a double zero, also lines that leave the cone at once. So the condition selects all of $k^3$ and no plane.

The surface has dimension $2$ everywhere, so at the vertex there are too many tangent directions. This chapter measures the jump from $2$ to $3$.

## Plane curves

::: example ex:tspc-orders (Orders of contact at the origin)
Let $\operatorname{char} k \ne 2$, and let $v = (a, b) \ne 0$. We put $(ta, tb)$ into the equation of three curves through the origin (@fig:tspc-lines).

- The parabola $y - x^2 = 0$ gives $tb - t^2a^2$. The zero is simple, except on the line $b = 0$, where it is double. So there is one tangent line, the $x$-axis.
- The node $y^2 - x^2 - x^3 = 0$ gives $t^2(b^2 - a^2) - t^3a^3$. Every line has at least a double zero. The two lines $b = \pm a$ have a triple zero. They are the tangents of the two arcs that cross at the origin.
- The cusp $y^2 - x^3 = 0$ gives $t^2b^2 - t^3a^3$. Every line has at least a double zero, and $b = 0$ has a triple zero.
:::

::: figure fig:tspc-lines {fig=g7-tspc-lines width=0.95}
Lines through the origin and their orders of contact with a parabola, a node and a cusp. The dashed lines have a higher order than a general line.
:::

For the parabola the tangent directions form a line, and for the other two curves they form the plane $k^2$. At the node two arcs of the curve cross. At the cusp nothing crosses, and still the derivative finds a corner: all first derivatives of $y^2 - x^3$ are $0$ at the origin.

The lines with a zero of order $3$ or more give finer information, and Chapter 6 uses it. In this chapter only the linear part counts.

::: check chk:tspc-opening
1. For which directions does the line through $(1, 1)$ touch the cusp $y^2 = x^3$ at this point? Look at the characteristics $2$ and $3$ too.
2. Find all lines through the origin on which $x^2 + y^2 - 2x$ has at least a double zero there, in every characteristic.
3. The line $\{ (0, 0, t) \}$ lies on the cone $xz = y^2$. Which order has the zero of $F(tv)$ on this line, and is it a tangent line at the point $(0, 0, 1)$?
:::
