---
title: Saddle points and degenerate cases
---

A critical point that is not an extremum has its own name. The name comes from the shape of a riding saddle: it rises in front and behind, and falls to both sides.

::: definition def:saddle-point (Saddle point)
Let $U \subseteq \mathbb{R}^n$ be open, and let $\mathbf{a}$ be a critical point of $f \colon U \to \mathbb{R}$. The point $\mathbf{a}$ is a **saddle point** of $f$ when $f$ has no local extremum at $\mathbf{a}$. So each ball around $\mathbf{a}$ holds points $\mathbf{x}$ and $\mathbf{y}$ with $f(\mathbf{x}) < f(\mathbf{a}) < f(\mathbf{y})$.
:::

::: lean def:saddle-point
:::

::: example ex:ext-saddle (The standard saddle)
Let $f(x, y) = x^2 - y^2$. Its gradient $(2x, -2y)$ is zero only at the origin. Along the $x$-axis, $f(x, 0) = x^2$ has a minimum at 0, and along the $y$-axis, $f(0, y) = -y^2$ has a maximum at 0. So the origin is a saddle point, as @fig:ext-saddle shows. The Hessian matrix $\operatorname{diag}(2, -2)$ is indefinite, and part 3 of @thm:second-derivative-test-rn says the same. The level set $f = 0$ is the pair of lines $y = \pm x$. They divide the plane into four sectors, where $f$ is alternately positive and negative.
:::

::: figure fig:ext-saddle {fig=n2-saddle width=0.6}
The saddle $z = x^2 - y^2$. Along the $x$-axis the graph follows the parabola $z = x^2$, which opens upward. Along the $y$-axis it follows $z = -y^2$, which opens downward.
:::

By @thm:second-derivative-test-rn, a critical point with an indefinite Hessian matrix is a saddle point. The converse fails. A saddle point can have a semidefinite Hessian matrix, and then the test of @sec:ext-second-test is silent. Such a critical point, where $\det H_f(\mathbf{a}) = 0$, is called degenerate.

## Degenerate critical points

At a degenerate critical point the terms of order three or four decide. The examples below are all at the origin, where each function has the gradient $\mathbf{0}$.

::: example ex:ext-same-hessian (Three functions with the same Hessian matrix)
The functions
$$ x^2 + y^4, \qquad x^2 - y^4, \qquad x^2 + y^3 $$
all have the Hessian matrix $\operatorname{diag}(2, 0)$ at the origin. The first is positive except at the origin, so it has a strict minimum there. The second is $-y^4 < 0$ on the $y$-axis and $x^2 > 0$ on the $x$-axis, so the origin is a saddle point. The third is $y^3$ on the $y$-axis, which takes both signs, so the origin is again a saddle point. The second derivatives cannot tell these three cases apart.
:::

The Hessian matrix can even be zero. Then $x^4 + y^4$ has a strict minimum, $-x^4 - y^4$ a strict maximum, and $x^4 - y^4$ a saddle point at the origin.

::: example ex:ext-monkey-saddle (The monkey saddle)
Let $f(x, y) = x^3 - 3xy^2$. Its gradient is $(3x^2 - 3y^2, \ -6xy)$, which is zero only at the origin, and all its second partial derivatives are zero there. In polar coordinates $x = r\cos\theta$ and $y = r\sin\theta$,
$$ f = r^3 (\cos^3\theta - 3\cos\theta\sin^2\theta) = r^3 \cos 3\theta . $$
The sign of $\cos 3\theta$ changes six times around the circle, at $\theta = 30°, 90°, 150°, 210°, 270°$ and $330°$. So the graph has three hills and three valleys around the origin, which is a saddle point. A rider needs two valleys for the legs, and a monkey needs a third one for its tail: this is the source of the name. @fig:ext-monkey-saddle shows the graph and the sectors.
:::

::: figure fig:ext-monkey-saddle {fig=n2-monkey-saddle width=0.9}
The monkey saddle $x^3 - 3xy^2 = r^3 \cos 3\theta$. (a) The graph over the unit disc, with three ridges and three valleys. (b) The signs of $f$: the lines at $30°$, $90°$ and $150°$ through the origin divide the plane into six sectors, and $f$ is positive on the shaded ones.
:::

## Lines are not enough

To show that a critical point is a strict local minimum, it is tempting to check each line through it. If $f$ has a strict minimum at $\mathbf{a}$ along each line through $\mathbf{a}$, must $f$ have a strict local minimum at $\mathbf{a}$? An example of Peano shows that the answer is no.

::: example ex:ext-peano (A minimum on each line, but no minimum)
Let
$$ f(x, y) = (y - x^2)(y - 2x^2) = y^2 - 3x^2 y + 2x^4 . $$
The gradient $(-6xy + 8x^3, \ 2y - 3x^2)$ is zero at the origin, and $H_f(\mathbf{0}) = \operatorname{diag}(0, 2)$, so the origin is a degenerate critical point. On the line $y = mx$ with $m \ne 0$,
$$ f(t, mt) = t^2 (m - t)(m - 2t) , $$
which is positive for $0 < |t| < |m|/2$. On the $x$-axis $f = 2x^4$, and on the $y$-axis $f = y^2$. So on each line through the origin, $f$ has a strict local minimum at the origin. But on the parabola $y = \tfrac32 x^2$, between the two parabolas $y = x^2$ and $y = 2x^2$,
$$ f\big(x, \tfrac32 x^2\big) = \tfrac12 x^2 \cdot \big(-\tfrac12 x^2\big) = -\tfrac14 x^4 < 0 . $$
So each ball around the origin holds points with $f < 0 = f(\mathbf{0})$, and the origin is a saddle point.
:::

::: pitfall pit:ext-lines-not-enough
A strict minimum on each line through $\mathbf{a}$ does not give a local minimum at $\mathbf{a}$. In @ex:ext-peano, the interval on the line $y = mx$ where $f > 0$ has the length $|m|$, which shrinks to zero as the line turns toward the $x$-axis. No single ball works for all lines. When the Hessian matrix is positive definite, @lem:ext-definite-bound gives a bound that is uniform in the direction, and this is why @thm:second-derivative-test-rn holds.
:::

A local minimum still forces the Hessian matrix to be positive semidefinite (@exr:ext-hessian-necessary). If the Hessian matrix is indefinite, the point is a saddle point by part 3 of @thm:second-derivative-test-rn, even when it is degenerate. So the hard case is a semidefinite Hessian matrix that is not definite.

::: check chk:ext-saddle
1. Show that the origin is a saddle point of $x^4 - y^4$.
2. Show that the origin is a saddle point of $x^3 + y^2$. What is its Hessian matrix there?
:::
