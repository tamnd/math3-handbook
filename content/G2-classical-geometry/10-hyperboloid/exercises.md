---
title: Exercises
---

::: exercise exr:hyb-distance-example {level=1}
Lift the points $(1, 0)$ and $(0, 1)$ of the plane to $\mathbf{H}^2$, and find their distance.
:::

::: exercise exr:hyb-vector-type {level=1}
Sort $(1, 2, 2)$, $(2, 1, 3)$ and $(0, 3, 3)$ into timelike, spacelike and lightlike. Scale the timelike one to a point of $\mathbf{H}^2$.
:::

::: exercise exr:hyb-reflection-branch {level=1}
Let $n = (\cosh s, 0, \sinh s)$. Show that $r_n$ maps $p(t)$ to $p(2s - t)$.
:::

::: exercise exr:hyb-lightlike-product {level=2}
Let $\ell$ and $\ell'$ be lightlike with positive last coordinates. Show that $\langle \ell, \ell' \rangle \le 0$, with equality exactly when $\ell' = a \ell$.
:::

::: exercise exr:hyb-transitive {level=2}
Find a matrix of $\mathrm{O}^+(2,1)$ that maps $e_3$ to $(1, 1, \sqrt{3})$.
:::

::: exercise exr:hyb-translation-distance {level=2}
Let $x = (0, \sinh y, \cosh y)$, a point at the distance $y$ from the axis of $B_t$. Show that $\cosh d(x, B_t x) = 1 + \cosh^2 y \, (\cosh t - 1)$. Which points move the least?
:::

::: exercise exr:hyb-pythagoras-compare {level=2}
Show that a hyperbolic right triangle has $c^2 > a^2 + b^2$. Use the function $f(u) = \ln \cosh \sqrt{u}$, and the fact that $\tanh(s) / s$ decreases.
:::

::: exercise exr:hyb-equilateral {level=2}
Find the side of the equilateral triangle with three angles of $\pi / 4$, and its defect.
:::

::: exercise exr:hyb-two-reflections-type {level=2}
Let $m = (1, 0, 0)$. Name the kind of $r_m r_n$, and its angle or distance, for $n = (\cosh 1, 0, \sinh 1)$, $n = (0, 1, 0)$ and $n = (1, 1, 1)$.
:::

::: exercise exr:hyb-solve-sss {level=2 compute=true}
Solve the triangle with the sides $1$, $1.5$ and $2$. Find its defect, compare with the Euclidean triangle with the same sides, and check the law of sines.
:::

::: exercise exr:hyb-classification-proof {level=3}
Prove parts 2 and 3 of @thm:hyb-classification. For a translation, show that $A$ maps each of the two ends of its axis to a multiple of itself. For a parabolic $A$, show first that all three eigenvalues are $1$.
:::

::: exercise exr:hyb-ultraparallel-distance {level=3}
Let $|\langle m, n \rangle| > 1$. Show that the line $L_k$ with $k$ a multiple of $J(m \times n)$ is perpendicular to $L_m$ and $L_n$, and that its points on them lie at the distance $\delta$ with $\cosh \delta = |\langle m, n \rangle|$.
:::

::: exercise exr:hyb-aaa {level=3}
Show that $\cosh c = (\cos \gamma + \cos \alpha \cos \beta) / (\sin \alpha \sin \beta)$. Deduce that two hyperbolic triangles with the same angles are congruent.
:::

::: exercise exr:hyb-plane-separation {level=3}
Let $L_n$ be a line. Show that a segment with ends off $L_n$ meets $L_n$ exactly when $\langle x, n \rangle$ has opposite signs at its ends. Deduce axiom B4 for $\mathbf{H}^2$.
:::

::: exercise exr:hyb-lobachevsky-unit {level=4 source=lobachevsky1840}
Show that $\Pi$ is a decreasing bijection from $(0, \infty)$ onto $(0, \pi / 2)$, and that $\tan(\Pi(d_1 + d_2) / 2) = \tan(\Pi(d_1) / 2) \tan(\Pi(d_2) / 2)$. Lobachevsky wrote $\tan(\Pi(x) / 2) = a^{-x}$. Find $a$ when the unit of length is $k$ of our units.
:::

::: exercise exr:hyb-circle-length {level=4 source=bolyai1832}
The length of a curve $\gamma$ in $\mathbf{H}^2$ is $\int \sqrt{\langle \gamma'(t), \gamma'(t) \rangle} \, dt$. Show that the circle of radius $r$ about $e_3$ has the length $2 \pi \sinh r$. Compare with $2 \pi r$.
:::

::: exercise exr:hyb-stereographic {level=4 source=reynolds1993}
Let $\sigma(x) = (x_1, x_2) / (1 + x_3)$, the projection of $\mathbf{H}^2$ from $(0, 0, -1)$ to the plane $x_3 = 0$. Show that $\sigma$ maps $\mathbf{H}^2$ onto the open unit disc, and each line to a diameter or to an arc of a circle that meets the unit circle at right angles.
:::

## Talk about it

- In physics a point of $\mathbf{H}^2$ is the velocity of an observer, and $B_t$ changes the observer. Why does adding velocities near the speed of light look like adding distances in $\mathbf{H}^2$?
- Each map of $\mathbf{H}^2$ to the flat disc distorts something. Which maps in this chapter keep lines, and which keep angles? Compare with the maps of the Earth.
