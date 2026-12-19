---
title: Lines through rational points
---

A curve $f(x, y) = 0$ with rational coefficients may have many rational points or none. For conics T1 found all of them from one point with a family of lines. This section tries the same idea on cubics. It works, but each line gives one new point, not all of them.

## Conics

The circle $x^2 + y^2 = 1$ has the rational point $(-1, 0)$. The line through it with slope $t$ is $y = t(x + 1)$. Substituting gives
$$ x^2 + t^2(x + 1)^2 - 1 = (x + 1)\bigl( (1 + t^2)x - (1 - t^2) \bigr) = 0 . $$
One root is $x = -1$, the point we started from. The other is $x = (1 - t^2)/(1 + t^2)$, and it is rational when $t$ is. So each rational slope gives a rational point, as in @fig:cubc-conic-line. Conversely, the line from $(-1, 0)$ to a rational point has a rational slope. T1 proved this for every conic (@prop:dio-conic-line): a line through one rational point $P$ of a conic, with rational slope, meets the conic in at most one more point, and that point is rational.

::: figure fig:cubc-conic-line {fig=t4-cubc-conic-line width=0.6}
The lines through $(-1, 0)$ with slopes $t = 1/3$, $1/2$, $2$ and $-1/2$ meet the circle $x^2 + y^2 = 1$ again at $(4/5, 3/5)$, $(3/5, 4/5)$, $(-3/5, 4/5)$ and $(3/5, -4/5)$. Each rational slope gives a rational point, and every rational point other than $(-1, 0)$ comes from one slope.
:::

The reason is a count of roots. After the substitution the equation is a quadratic in $x$ with rational coefficients. One root, $-1$, is known and rational. The sum of the two roots is minus the ratio of the first two coefficients, so the other root is rational too. Here the sum is $-2t^2/(1 + t^2)$.

## Cubics

Now take a cubic $y^2 = x^3 + ax^2 + bx + c$ with rational $a$, $b$, $c$. A line $y = mx + k$ meets it where
$$ x^3 + ax^2 + bx + c - (mx + k)^2 = x^3 + (a - m^2)x^2 + (b - 2mk)x + (c - k^2) = 0 . $$
This is a cubic in $x$ with leading coefficient 1. So it has at most three roots, and the sum of its three roots, counted with repetition, is $m^2 - a$. If two of the roots are rational and the line has rational $m$ and $k$, then the third root is rational, and so is the third point. One rational point no longer suffices: the line through it with slope $t$ meets the curve in two more points, which are the roots of a quadratic and need not be rational.

There are two ways to get the second root. Take two rational points, and draw the line through them, the chord. Or take one rational point twice, and draw the tangent at it. The tangent meets the curve twice at the point of contact, so its $x$ is a double root.

::: example ex:cubc-chord-e4 (Chords on the fourth curve)
The curve $y^2 + y = x^3 - x$ contains $(0, 0)$ and $(1, 0)$. The line through them is $y = 0$. On it the equation becomes $x^3 - x = x(x - 1)(x + 1) = 0$, with the third root $x = -1$. So $(-1, 0)$ is on the curve. The line through $(0, 0)$ and $(-1, 0)$ is again $y = 0$, and gives nothing new. The line through $(1, 0)$ and $(0, -1)$, which is also on the curve, is $y = x - 1$. It meets the curve where $(x - 1)^2 + (x - 1) = x^3 - x$, that is $x^3 - x^2 = x^2(x - 1) = 0$. The roots are $1$ and $0$ twice, so this line is tangent to the curve at $(0, -1)$.
:::

The tangent to $y^2 = x^3 - 2$ at $(3, 5)$ is the computation that Bachet made, and that Fermat and Euler repeated.

::: proposition prop:cubc-fermat-tangent (Bachet's tangent)
The tangent to $y^2 = x^3 - 2$ at $(3, 5)$ is the line $y = (27x - 31)/10$. It meets the curve again at exactly one point, $(129/100, 383/1000)$.
:::

::: proof
Differentiating $y^2 = x^3 - 2$ gives $2y\,y' = 3x^2$, so the slope at $(3, 5)$ is $27/10$. The line of slope $27/10$ through $(3, 5)$ is $y = 5 + 27(x - 3)/10 = (27x - 31)/10$. Substituting it gives
$$ x^3 - 2 - \left( \frac{27x - 31}{10} \right)^2 = x^3 - \frac{729}{100} x^2 + \frac{837}{50} x - \frac{1161}{100} = 0 . $$
The root $x = 3$ is double, since the line is tangent: the value at 3 is $27 - 2 - 25 = 0$, and the derivative $3x^2 - 27(27x - 31)/50$ is $27 - 27 = 0$ there. The sum of the three roots is $729/100$, so the third root is $729/100 - 6 = 129/100$. Then $y = (27 \cdot 129/100 - 31)/10 = 383/1000$.
:::

Since $y$ enters the equation only as $y^2$, the reflection $(129/100, -383/1000)$ is on the curve as well. Repeating the construction at the new point gives a point with $x = 2\,340\,922\,881/58\,675\,600$, where $58\,675\,600 = 2^4 \cdot 5^2 \cdot 383^2$, and the denominators keep growing (@exr:cubc-fermat-tangent). T1 proved that $(3, \pm 5)$ are the only integer points of the curve (@prop:dio-mordell-minus-two). So the tangents give infinitely many rational points, but no new integer one.

## What can go wrong

The count "three points on a line" has three gaps, and the next sections close them.

1. Points at infinity. The vertical line $x = 3$ meets $y^2 = x^3 - 2$ at $(3, 5)$ and $(3, -5)$ only. Substituting $x = 3$ gives a quadratic in $y$, not a cubic. The projective plane of @sec:cubc-projective adds a point at infinity on every vertical line, and that point is on the curve.
2. Multiplicity. The tangent at $(3, 5)$ meets the curve there in a double root. @sec:cubc-intersection defines the multiplicity of an intersection, so that the count is always three.
3. Missing roots. The line $y = 0$ meets $y^2 = x^3 - 2$ in only one real point. The other two have $x = \sqrt[3]{2}\,\omega$ and $x = \sqrt[3]{2}\,\omega^2$, with $\omega = e^{2\pi i/3}$. The count is three only over an algebraically closed field.

A fourth problem is more serious. On $y^2 = x^3$ the line $y = tx$ through $(0, 0)$ meets the curve at $(0, 0)$ twice and at $(t^2, t^3)$. Every line through $(0, 0)$ meets the curve there twice, and the tangent there is not defined. The point $(0, 0)$ is singular. @sec:cubc-singular finds such points, and @sec:cubc-chord-tangent uses only cubics without them. @sec:cubc-rational shows that the singular cubics behave like conics, while $y^2 = x^3 - x$ does not.

::: check chk:cubc-examples
1. The line through $(-1, 0)$ with slope $t = 3$ meets the circle $x^2 + y^2 = 1$ again. Find the point.
2. The curve $y^2 = x^3 + 1$ contains $(0, 1)$ and $(2, 3)$. Find the third point of the line through them.
3. On $y^2 = x^3 + ax^2 + bx + c$ the line $y = mx + k$ meets the curve at two points with $x = x_1$ and $x = x_2$. Write the $x$ of the third point in terms of $m$, $a$, $x_1$ and $x_2$.
:::
