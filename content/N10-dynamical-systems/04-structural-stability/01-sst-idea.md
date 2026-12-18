---
title: Which maps are stable
---

A model is never exact. The coefficients of a differential equation are measured, and the equation itself leaves out small effects. A conclusion drawn from the model is useful only if it survives a small change of the model. This section makes "small change" and "survives" precise for maps, and shows that the size of a change must be measured with derivatives.

## The C^1 distance

We work with maps of a closed interval, of the circle $S^1 = \mathbb{R}/\mathbb{Z}$, of the torus $T^2 = \mathbb{R}^2/\mathbb{Z}^2$, and of open sets of $\mathbb{R}^n$. On the circle and the torus a map is described by a lift (@def:orb-lift), and two maps of the same degree have lifts whose difference is periodic.

::: definition def:sst-c1-distance (The C^1 distance)
Let $f$ and $g$ be $C^1$ maps of a closed interval or of an open set $U \subseteq \mathbb{R}^n$. Their **C^1 distance** is
$$ d_1(f, g) = \sup_x \lVert f(x) - g(x) \rVert + \sup_x \lVert Df(x) - Dg(x) \rVert , $$ {#eq:sst-c1-distance}
with the supremum over the domain, which may be infinite. For maps of $S^1$ or $T^2$, $d_1(f, g)$ is the least value of @eq:sst-c1-distance over the lifts $F$ of $f$ and $G$ of $g$ with $F - G$ periodic. If no such lifts exist, $d_1(f, g) = \infty$.
:::

The first term measures how far the values move and the second how far the derivatives move. For maps of an interval with $f(x) = \frac x2$ and $g(x) = \frac x2 + 0.01 \sin 10x$, the first term is $0.01$ and the second is $0.1$ (@exr:sst-c1-distance). The second term usually dominates when the change wiggles fast. For the circle, the condition on the lifts says that $f$ and $g$ have the same degree, and the least value over the lifts removes the choice of an integer.

## Structural stability

By @thm:orb-conjugacy-keeps, a conjugacy carries orbits to orbits and periodic points to periodic points with the same periods, and it keeps density and convergence. Two conjugate maps have the same dynamics, read in different coordinates. A map is stable when every map near it has the same dynamics in this sense.

::: definition def:sst-structurally-stable (Structural stability)
Let $M$ be a closed interval, $S^1$ or $T^2$. A $C^1$ map $f$ of $M$ is **structurally stable** if there is an $\varepsilon > 0$ such that every $C^1$ map $g$ of $M$ with $d_1(f, g) < \varepsilon$ is conjugate to $f$ by a homeomorphism of $M$ (@def:orb-conjugacy). For diffeomorphisms, $g$ ranges over the diffeomorphisms of $M$.
:::

Some authors also ask that the conjugacy be close to the identity when $g$ is close to $f$. The conjugacies built in this chapter have this property, but the definition does not need it. The conjugacy is a homeomorphism and not a diffeomorphism. A smooth conjugacy would keep the multipliers of all the periodic points, and a small change of $f$ changes them, so smooth conjugacy is too strict to be stable.

A rotation of the circle is not structurally stable. If $\alpha$ is rational, every point of $R_\alpha$ is periodic, and if $\alpha$ is irrational, no point is (@thm:orb-irrational-rotation). Every rotation $R_\alpha$ has rotations $R_\beta$ with $\beta$ of the other kind arbitrarily near it, at the distance $d_1(R_\alpha, R_\beta) = |\alpha - \beta|$ when $|\alpha - \beta| \le \frac12$. The identity map of $[0, 1]$ is not stable either: every point is fixed, and $x \mapsto x + \varepsilon x(1 - x)$ has only $0$ and $1$ as fixed points.

## Why the derivative must be close

Could one measure the change of $f$ by the first term of @eq:sst-c1-distance only? The next example shows that this distance, the $C^0$ distance, allows changes that no reasonable notion of stability can absorb.

::: example ex:sst-c0-too-weak (Close values, many fixed points)
Let $f(x) = \frac x2$ on $\mathbb{R}$, and for $0 < \varepsilon < 1$ let
$$ g_\varepsilon(x) = \frac x2 + \varepsilon \sin \frac{x}{\varepsilon^2} . $$
Then $\sup |g_\varepsilon - f| = \varepsilon$, so $g_\varepsilon \to f$ in the $C^0$ distance. The map $f$ has one fixed point, the sink $0$. A fixed point of $g_\varepsilon$ solves $\frac x2 = \varepsilon \sin(x/\varepsilon^2)$, so it lies in $[-2\varepsilon, 2\varepsilon]$. On this interval the sine runs through about $4\varepsilon / (2\pi\varepsilon^2) = 2/(\pi\varepsilon)$ periods. The line $\frac x2$ crosses each period twice, apart from the periods at the ends, so $g_\varepsilon$ has about $4/(\pi\varepsilon)$ fixed points. A conjugacy keeps the number of fixed points, so $g_\varepsilon$ is not conjugate to $f$. The derivative $g_\varepsilon'(x) = \frac12 + \varepsilon^{-1} \cos(x/\varepsilon^2)$ is as large as $\varepsilon^{-1}$, and $d_1(f, g_\varepsilon) = \varepsilon + \varepsilon^{-1}$ is large.
:::

So the $C^0$ distance is too weak for stability: near every map with a fixed point, the same construction gives maps with as many new fixed points as we like. The $C^1$ distance forbids this, because a small change of the derivative cannot turn a map with $|f'| \le \frac12$ into a map with slopes $\pm\varepsilon^{-1}$.

## The plan of the chapter

The first step is local. @sec:sst-persistence shows that a hyperbolic fixed point survives a small $C^1$ change of the map, and moves only a little. This gives structural stability on an interval, where the dynamics is decided by the fixed points. The next two sections give two maps with infinitely many periodic points that are nevertheless stable. The cat map of the torus (@sec:sst-cat-map) is hyperbolic at every point, and its stability follows from the contraction that proved the Hartman-Grobman theorem in Chapter 2. Expanding maps of the circle (@sec:sst-expanding) are conjugate to $x \mapsto dx$. The last two sections turn to flows in the plane and on surfaces, where the conditions for stability are known completely (@sec:sst-peixoto), and to the Morse-Smale systems, which extend these conditions to all dimensions (@sec:sst-morse-smale).

::: check chk:sst-idea
1. Find $d_1(f, g)$ for $f(x) = x^2$ and $g(x) = x^2 + 0.1x$ on $[0, 1]$.
2. Is the map $x \mapsto 2x$ on $\mathbb{R}$ conjugate to $x \mapsto 3x$? Does this contradict the remark that a smooth conjugacy keeps multipliers?
3. Show that every rotation of the circle has rotations arbitrarily near it, in the $C^1$ distance, that are not conjugate to it.
:::
