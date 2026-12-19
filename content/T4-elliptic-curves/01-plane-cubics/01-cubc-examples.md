---
title: Lines through rational points
---

T1 found all rational points of a conic from one of them by lines. On a cubic each line gives one new point.

## Conics

The circle $x^2 + y^2 = 1$ has the rational point $(-1, 0)$. The line through it with slope $t$ is $y = t(x + 1)$. Substituting gives
$$ x^2 + t^2(x + 1)^2 - 1 = (x + 1)\bigl( (1 + t^2)x - (1 - t^2) \bigr) = 0 . $$
The other root $x = (1 - t^2)/(1 + t^2)$ is rational when $t$ is, and the line from $(-1, 0)$ to a rational point has a rational slope (@fig:cubc-conic-line). T1 proved this for every conic that has a rational point and is not a pair of lines (@prop:dio-conic-line).

::: figure fig:cubc-conic-line {fig=t4-cubc-conic-line width=0.6}
The lines through $(-1, 0)$ with slopes $t = 1/3$, $1/2$, $2$ and $-1/2$ meet the circle $x^2 + y^2 = 1$ again at $(4/5, 3/5)$, $(3/5, 4/5)$, $(-3/5, 4/5)$ and $(3/5, -4/5)$. Each rational slope gives a rational point, and every rational point other than $(-1, 0)$ comes from one slope.
:::

## Cubics

Now take a cubic $y^2 = x^3 + ax^2 + bx + c$ with rational $a$, $b$, $c$. A line $y = mx + k$ meets it where
$$ x^3 + ax^2 + bx + c - (mx + k)^2 = x^3 + (a - m^2)x^2 + (b - 2mk)x + (c - k^2) = 0 . $$
Its roots add up to $m^2 - a$, so if $m$, $k$ and two roots are rational, so is the third. One rational point no longer suffices; we need a second one and the chord, or the tangent at one point, which gives a double root.

::: example ex:cubc-chord-e4 (Chords on the fourth curve)
The curve $y^2 + y = x^3 - x$ contains $(0, 0)$ and $(1, 0)$. On the line $y = 0$ the equation becomes $x(x - 1)(x + 1) = 0$, so $(-1, 0)$ is on the curve. The line $y = x - 1$ through $(1, 0)$ and $(0, -1)$ gives $x^2(x - 1) = 0$, so it is tangent at $(0, -1)$.
:::

::: proposition prop:cubc-fermat-tangent (Bachet's tangent)
The tangent to $y^2 = x^3 - 2$ at $(3, 5)$ is the line $y = (27x - 31)/10$. It meets the curve again at exactly one point, $(129/100, 383/1000)$.
:::

::: proof
From $2y\,y' = 3x^2$ the slope at $(3, 5)$ is $27/10$, giving the line. Substituting it gives
$$ x^3 - 2 - \left( \frac{27x - 31}{10} \right)^2 = x^3 - \frac{729}{100} x^2 + \frac{837}{50} x - \frac{1161}{100} = 0 . $$
The root $x = 3$ is double, since the derivative $3x^2 - 27(27x - 31)/50$ vanishes there. So the third root is $729/100 - 6 = 129/100$. Then $y = (27 \cdot 129/100 - 31)/10 = 383/1000$.
:::

Repeating the construction gives $x = 2\,340\,922\,881/58\,675\,600$, and the denominators keep growing (@exr:cubc-fermat-tangent). T1 proved that $(3, \pm 5)$ are the only integer points (@prop:dio-mordell-minus-two).

## What can go wrong

The count of three points on a line has three gaps.

1. Points at infinity. The vertical line $x = 3$ meets $y^2 = x^3 - 2$ only at $(3, \pm 5)$ (@sec:cubc-projective).
2. Multiplicity. The tangent at $(3, 5)$ meets the curve there twice. @sec:cubc-intersection counts this.
3. Missing roots. The line $y = 0$ meets $y^2 = x^3 - 2$ in one real point; the other two are complex. The count is three only over an algebraically closed field.

A fourth problem is more serious. On $y^2 = x^3$ every line $y = tx$ meets the curve twice at $(0, 0)$, so the tangent there is not defined. Such singular points are the subject of @sec:cubc-singular.

::: check chk:cubc-examples
1. The line through $(-1, 0)$ with slope $t = 3$ meets the circle $x^2 + y^2 = 1$ again. Find the point.
2. The curve $y^2 = x^3 + 1$ contains $(0, 1)$ and $(2, 3)$. Find the third point of the line through them.
3. On $y^2 = x^3 + ax^2 + bx + c$ the line $y = mx + k$ meets the curve at two points with $x = x_1$ and $x = x_2$. Write the $x$ of the third point in terms of $m$, $a$, $x_1$ and $x_2$.
:::
