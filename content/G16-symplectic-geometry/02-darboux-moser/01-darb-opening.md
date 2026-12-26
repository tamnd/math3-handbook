---
title: What a map of the earth can keep
---

A map of a part of the earth is a map from a piece of the sphere to the plane. We would like it to keep distances, or at least areas. The two wishes have different answers.

## Distances: no

Take the point $P$ of the unit sphere and the circle of all the points at the distance $r < \pi$ from $P$, measured along the sphere. Its radius in space is $\sin r$, so its length is $2\pi \sin r$. Suppose that a map $f$ from a neighborhood of $P$ to the plane keeps distances. Then $f$ takes the small circle into the circle of radius $r$ around $f(P)$ in the plane. A continuous one-to-one map from a circle to a circle is onto, so the image is the whole circle. The map keeps the lengths of curves, because the length is the limit of sums of distances. But the circle in the plane has the length $2\pi r$, and $\sin r < r$. So no such map exists, however small the neighborhood is. The number behind this is the curvature, which a later volume of this shelf treats for all metrics. It is a function on the manifold that each distance-preserving map must respect.

## Areas: yes

::: example ex:darb-cylinder (The projection to the cylinder)
Let $\theta$ be the longitude and $h$ the height on the unit sphere $S^2 \subset \mathbb{R}^3$. Away from the poles
$$ x = \sqrt{1 - h^2}\,\cos\theta , \quad y = \sqrt{1 - h^2}\,\sin\theta , \quad z = h . $$
The tangent vectors are $\partial_\theta = \sqrt{1 - h^2}\,(-\sin\theta, \cos\theta, 0)$ and $\partial_h = \bigl(-\frac{h\cos\theta}{\sqrt{1 - h^2}}, -\frac{h\sin\theta}{\sqrt{1 - h^2}}, 1\bigr)$. They are orthogonal, and their lengths are $\sqrt{1 - h^2}$ and $1/\sqrt{1 - h^2}$. So the parallelogram that they span has the area $1$. The area form of the sphere, with the orientation of the outer normal, is
$$ \sigma = d\theta \wedge dh . $$ {#eq:darb-sphere-area}
The map $(\theta, h)$ to the unrolled cylinder keeps all areas. The whole sphere goes to a rectangle of the area $2\pi \cdot 2 = 4\pi$, as in @prop:stk-sphere-area. The region between two heights has the area $2\pi(h_2 - h_1)$, so a belt at the equator has the same area as a cap of the same height.
:::

This is the coordinate system of @ex:cano-sphere. In fact each area form is flat in this sense: near each point, an area form $f \, dx \wedge dy$ with $f > 0$ becomes $dX \wedge dY$ in the coordinates $X = x$ and $Y = \int f(x, s) \, ds$ (@prop:cano-darboux-planar). So two area forms cannot be told apart near a point.

## The question in dimension four

A symplectic form on $\mathbb{R}^4$ has six coefficients. New coordinates are four functions, so a first count says that we cannot give all six coefficients their standard values. A metric has the same problem, with ten coefficients, and there the curvature is the obstruction. But a symplectic form is closed, and this changes the count. Near a point it is $d\beta$ for a $1$-form $\beta$ with four coefficients, and adding $df$ to $\beta$ changes nothing.

::: example ex:darb-not-closed (Why the form must be closed)
On $\mathbb{R}^4$ let $\eta = dq_1 \wedge dp_1 + e^{q_1} dq_2 \wedge dp_2$. This form is nondegenerate at each point. But $d\eta = e^{q_1} dq_1 \wedge dq_2 \wedge dp_2$ is nowhere $0$. In coordinates with constant coefficients the exterior derivative would be $0$. So $\eta$ has no such coordinates near any point.
:::

So $d\omega = 0$ is necessary for coordinates in which $\omega$ is $\omega_0$. @thm:darb-darboux says that it is also sufficient, in every dimension. A symplectic form has no local shape, although for $n \ge 2$ it is much more than a volume: @sec:slin-opening shows linear maps that keep the volume and not the form.

## What is visible from far away

The sphere of radius $1$ and the sphere of radius $2$ look the same near each point, when we see only the area forms. But the areas are $4\pi$ and $16\pi$, and a diffeomorphism that takes one form to the other keeps the total area. So there are global data. On a closed manifold we find two sorts of them in this chapter. The first is the topology of the manifold, which must allow a symplectic form at all. The second is the cohomology class of the form, which contains the total area in dimension $2$. For a path of forms on a closed manifold the class is the only thing that matters (@thm:darb-moser-stability). In general there is more, and most of the later chapters look for it. The size of a ball that fits into the manifold is one example.

::: check chk:darb-opening
1. Find the height $h_0$ for which the cap $h \ge h_0$ of the unit sphere has a third of the whole area.
2. Which coordinates $(X, Y)$ near $0$ give $(1 + x^2 + y^2)\, dx \wedge dy = dX \wedge dY$ with $X = x$ and $Y(x, 0) = 0$?
3. Is the form $dq_1 \wedge dp_1 + (1 + p_2^2)\, dq_2 \wedge dp_2$ on $\mathbb{R}^4$ closed? Is it nondegenerate?
:::
