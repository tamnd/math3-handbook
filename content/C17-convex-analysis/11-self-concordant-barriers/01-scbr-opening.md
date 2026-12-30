---
title: A ruler that knows the wall
---

Take $\phi(x) = -\log x$ on $Q = (0, \infty)$. Then $\phi''(x) = 1/x^2$. Measure a step $h$ at the point $x$ with the second derivative there:
$$ \lVert h \rVert_x = \sqrt{\phi''(x)} \, \lvert h \rvert = \frac{\lvert h \rvert}{x} . $$
This ruler stretches near the wall $x = 0$. A step of length $1$ at $x = 1000$ is a step of $1000$ in the usual sense, and a step of length $1$ at $x = 0.001$ is a step of $0.001$.

Let $r = \lVert h \rVert_x < 1$. Then $\lvert h \rvert < x$, so $x + h > 0$. A step of length less than $1$ never leaves $Q$, and we never computed the distance to the wall. Also
$$ \frac{\phi''(x + h)}{\phi''(x)} = \frac{x^2}{(x + h)^2} = \frac{1}{(1 + h/x)^2} , $$
and $\lvert h/x \rvert = r$. So the ratio lies between $(1 + r)^{-2}$ and $(1 - r)^{-2}$. Inside the unit interval $(0, 2x)$ around $x$, the curvature changes by a factor that depends on $r$ only (@fig:scbr-ruler).

A third fact is about the slope. We have $\phi'(x) = -1/x$, so $\phi'(x)^2 = \phi''(x)$. In the ruler at $x$ the slope of $\phi$ has the size $1$ at every point. This number will be the parameter $\nu = 1$ of a barrier. It controls how fast [[newton-method-minimization|Newton's method]] can follow a path to the wall (Chapter 12).

The same holds for $-\sum_i \log (b_i - \langle a_i, x \rangle)$ on a polyhedron with $m$ rows, with $m$ in place of $1$. The questions of this chapter are these.

1. Which convex functions on an open convex set $Q \subseteq \mathbb{R}^n$ give a ruler with the first two facts? These are the [[self-concordant-function|self-concordant]] functions of C4 (@def:ipm-self-concordant), together with a condition at the boundary of $Q$ (@sec:scbr-functions).
2. How fast does Newton's method minimize such a function, with numbers that do not depend on the coordinates (@sec:scbr-newton)?
3. What does the third fact, $\phi'^2 \le \nu \phi''$, give, and which sets have a barrier with a small $\nu$ (@sec:scbr-parameter to @sec:scbr-entropic)?

::: check chk:scbr-opening
1. For $\phi(x) = -\log x$, what is the unit interval at $x = 3$?
2. Find $r$ for the step from $x = 4$ to $x + h = 5$, and the ratio $\phi''(5)/\phi''(4)$. Check that it lies between $(1 + r)^{-2}$ and $(1 - r)^{-2}$.
3. Why does a step with $r < 1$ stay in $(0, \infty)$?
:::
