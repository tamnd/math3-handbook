---
title: "The parabola among the conics"
---

S15 met the parabola as the graph of $y = ax^2$ and its shifts. @ex:con-three-cuts found a parabola again, as the cut of a cone by a plane parallel to a generator. This section checks that the two parabolas are the same curve, shows that all parabolas have one shape, and finds the parabola at the end of a family of ellipses.

## The cut parallel to a generator

::: proposition prop:con-parabola-cut (The parallel cut is a parabola)
If the tilt of the plane is $\theta = 90^\circ - \alpha$, the cut is the parabola
$$ u = p\,v^2 - \frac{d}{2\sin\theta}, \qquad p = \frac{1}{2k^2 d \sin\theta}, $$
in the coordinates $(u, v)$ of the plane. Its vertex is the point $u = -\frac{d}{2\sin\theta}$, $v = 0$, and its axis of symmetry is the $u$-axis.
:::

::: proof
By @prop:con-cut, $A = 0$, so the cut is $v^2 = Bu + C$ with $B = 2k^2 d\sin\theta > 0$ and $C = k^2d^2$. Solve for $u$: $u = \frac{v^2 - C}{B} = \frac{v^2}{B} - \frac{C}{B}$, and $\frac{C}{B} = \frac{d}{2\sin\theta}$.
:::

So the cut is a parabola in the sense of S15, with the roles of the two axes swapped: $u$ is a quadratic function of $v$. It opens up the slope of the plane, away from the vertex of the cone. Its [[axis-of-symmetry|axis of symmetry]] is the line of steepest slope through $D$, the $u$-axis.

## All parabolas have one shape

Two circles always have the same shape: one is an enlargement of the other. Two ellipses need not. The ellipse $\frac{x^2}{4} + y^2 = 1$ is twice as long as it is wide, and $\frac{x^2}{100} + y^2 = 1$ is ten times as long, and no enlargement changes this ratio. Parabolas behave like circles.

::: proposition prop:con-parabolas-similar (All parabolas are similar)
For every $a > 0$, the enlargement $(x, y) \mapsto (ax, ay)$ about the origin, with the scale factor $a$, takes the parabola $y = ax^2$ onto the parabola $y = x^2$. So any two parabolas are similar figures.
:::

::: proof
Let $(x, y)$ be on $y = ax^2$, and let $X = ax$ and $Y = ay$. Then $Y = a \cdot ax^2 = (ax)^2 = X^2$, so $(X, Y)$ is on $Y = X^2$. Conversely, a point $(X, Y)$ with $Y = X^2$ comes from $\left(\frac{X}{a}, \frac{Y}{a}\right)$, which satisfies $\frac{Y}{a} = a\left(\frac{X}{a}\right)^2$. For $a < 0$, first reflect in the $x$-axis. Every other parabola is a shift or a turn of some $y = ax^2$, which does not change the shape.
:::

@fig:con-parabolas-similar shows the enlargement with the factor 2, from $y = x^2$ to $y = \frac{x^2}{2}$. The wider parabola is the narrower one seen through a magnifying glass. A parabola that looks flat on a graph is only a parabola drawn at a small scale: zoom out and it narrows. This is why a satellite dish and a car headlamp, which are cut from parabolas of different sizes, can have the same shape.

::: figure fig:con-parabolas-similar {fig=s24-con-parabolas-similar width=0.75}
The parabolas $y = x^2$ and $y = \frac{x^2}{2}$. The enlargement with the centre $(0, 0)$ and the scale factor 2 takes each point of the first onto a point of the second, along the dashed rays.
:::

::: pitfall pit:con-parabola-not-hyperbola (A branch is not a parabola)
One branch of a hyperbola looks much like a parabola near its vertex, but it is not one. Far out, the branch runs along its straight asymptotes, while a parabola has none: its slope keeps growing. For $y = x^2$ the slope of the chord from $(n, n^2)$ to $(n + 1, (n + 1)^2)$ is $2n + 1$, and it grows without bound.
:::

## The parabola at the end of the ellipses

Fix the vertex $(0, 0)$ and the focus $(1, 0)$, and draw longer and longer ellipses with this end. An ellipse with the semi-major axis $a$ and its left vertex at the origin has the centre $(a, 0)$. Its left focus is at $(a - c, 0)$, so $a - c = 1$ and $c = a - 1$. Then $b^2 = a^2 - (a - 1)^2 = 2a - 1$, and the ellipse is
$$ \frac{(x - a)^2}{a^2} + \frac{y^2}{2a - 1} = 1. $$

::: proposition prop:con-ellipse-limit (A parabola as a limit of ellipses)
The ellipse with the vertex $(0, 0)$, the focus $(1, 0)$ and the semi-major axis $a$ is the curve
$$ y^2 = \left(2 - \frac{1}{a}\right)\left(2x - \frac{x^2}{a}\right). $$
For each fixed $x$, the right side tends to $4x$ as $a$ grows without bound.
:::

::: proof
Expand $(x - a)^2 = x^2 - 2ax + a^2$ and divide by $a^2$: the first fraction is $\frac{x^2}{a^2} - \frac{2x}{a} + 1$. The 1 cancels with the right side, and
$$ \frac{y^2}{2a - 1} = \frac{2x}{a} - \frac{x^2}{a^2} = \frac{1}{a}\left(2x - \frac{x^2}{a}\right). $$
Multiply by $2a - 1$, and use $\frac{2a - 1}{a} = 2 - \frac{1}{a}$. For a fixed $x$, as $a$ grows, $\frac{1}{a}$ and $\frac{x^2}{a}$ shrink toward 0, so the product tends to $2 \cdot 2x = 4x$.
:::

@fig:con-family shows the family. The table gives $y^2$ at $x = 1$, the point above the focus.

| $a$ | 1.5 | 3 | 6 | 100 | parabola |
|---|---|---|---|---|---|
| $y^2$ at $x = 1$ | 1.78 | 2.78 | 3.36 | 3.96 | 4 |

::: figure fig:con-family {fig=s24-con-family width=0.45}
Ellipses with the vertex $(0, 0)$ and the focus $F = (1, 0)$, for $a = 1.5$, 3 and 6, and the parabola $y^2 = 4x$ (thick). The longer the ellipse, the closer it hugs the parabola near the origin.
:::

The parabola $y^2 = 4x$ is the ellipse with the vertex $(0, 0)$ and the focus $(1, 0)$ whose other end has gone off to infinity. Its second focus has gone with it. In this sense the point $(1, 0)$ is a focus of the parabola $y^2 = 4x$, and Chapter 5 shows that this focus has a meaning of its own, with a line called the directrix.

::: example ex:con-parabola-family (Scaling the family)
Replace the focus $(1, 0)$ by $(f, 0)$ with $f > 0$. Every length is multiplied by $f$, and the limit is the parabola $\frac{y^2}{f^2} = 4\frac{x}{f}$, that is, $y^2 = 4fx$. For example, $y^2 = 12x$ has the focus $(3, 0)$, and $x^2 = 4fy$ is the same parabola turned to open upward: $y = \frac{x^2}{4f}$. So $y = x^2$ has the focus $\left(0, \frac{1}{4}\right)$.
:::

::: check chk:con-parabola
1. By which enlargement does $y = 3x^2$ become $y = x^2$? Check it on the point $(1, 3)$.
2. Is the ellipse $\frac{x^2}{9} + \frac{y^2}{4} = 1$ similar to $\frac{x^2}{36} + \frac{y^2}{16} = 1$? To $\frac{x^2}{4} + \frac{y^2}{1} = 1$?
3. Find the ellipse with the vertex $(0, 0)$, the focus $(1, 0)$ and $a = 5$, and the value of $y^2$ at $x = 1$.
4. Find the focus of $y^2 = 8x$ and of $y = \frac{x^2}{8}$.
:::
