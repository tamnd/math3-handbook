---
title: Graphs and the local shape
---

Near each point a surface is a graph over its tangent plane (@prop:rsf-local-graph). So the formulas for a graph describe all surfaces near a point, and at a critical point of the height they take a short form.

## The curvatures of a graph

::: proposition prop:gcv-graph (Curvatures of a graph)
Let $h$ be a smooth function on an open set of $\mathbb{R}^2$, and let $\mathbf{x}(u, v) = (u, v, h(u, v))$ with the chart normal $\mathbf{N} = (-h_u, -h_v, 1)/w$, where $w = \sqrt{1 + h_u^2 + h_v^2}$. Then
$$ K = \frac{h_{uu}h_{vv} - h_{uv}^2}{w^4} , \qquad H = \frac{(1 + h_v^2)\,h_{uu} - 2h_uh_v\,h_{uv} + (1 + h_u^2)\,h_{vv}}{2w^3} . $$ {#eq:gcv-graph}
At a [[critical-point-rn|critical point]] of $h$, $K$ is the [[determinant|determinant]] of the [[hessian-matrix|Hessian matrix]] of $h$, and $H$ is half its trace.
:::

::: proof
From $\mathbf{x}_u = (1, 0, h_u)$ and $\mathbf{x}_v = (0, 1, h_v)$ we get $E = 1 + h_u^2$, $F = h_uh_v$, $G = 1 + h_v^2$, and $EG - F^2 = 1 + h_u^2 + h_v^2 = w^2$. By @exr:gmap-graph, $e = h_{uu}/w$, $f = h_{uv}/w$ and $g = h_{vv}/w$. Put these into @eq:gcv-formulas. At a critical point $h_u = h_v = 0$ and $w = 1$.
:::

::: lean prop:gcv-graph
:::

@fig:gcv-graph shows the graph of $h(x, y) = x^2/2 - y^2/2 + x^3/3$. Its Hessian matrix is $\operatorname{diag}(1 + 2x, -1)$, so $K = -(1 + 2x)/w^4$. The origin is a critical point with $K = -1$. The surface crosses its tangent plane $z = 0$ there, and near the origin the level curves of $h$ look like those of its quadratic part.

::: figure fig:gcv-graph {fig=g3-gcv-graph width=1.0}
Left: the graph of $h(x, y) = x^2/2 - y^2/2 + x^3/3$, and the curve where it meets its tangent plane $z = 0$ at the origin (thick). Right: the level curves $h = c$ (solid) and those of the quadratic part $x^2/2 - y^2/2$ (dashed), for $c = 0, \pm 0.15, \pm 0.3$. Near the critical point they agree to second order.
:::

## The local shape

The sign of $K$ decides on which side of its tangent plane the surface lies near a point. @fig:gcv-three-shapes shows the three cases.

::: figure fig:gcv-three-shapes {fig=g3-gcv-three-shapes width=1.0}
Three graphs with the tangent plane $z = 0$ at the origin. Left: the paraboloid $z = (x^2 + y^2)/2$, with $K = 1$, lies on one side. Middle: the saddle $z = (x^2 - y^2)/2$, with $K = -1$, lies on both sides. Right: the cylinder $z = x^2/2$, with $K = 0$, touches the plane along a line.
:::

::: theorem thm:gcv-local-shape (The sign of K and the tangent plane)
Let $\mathbf{p}$ be a point of $S$, and let $P = \mathbf{p} + T_{\mathbf{p}}S$ be the tangent plane at $\mathbf{p}$.

1. If $K(\mathbf{p}) > 0$, then $\mathbf{p}$ has a neighbourhood $V$ in $S$ such that all points of $V$ other than $\mathbf{p}$ lie strictly on one side of $P$. It is the side to which $\mathbf{N}(\mathbf{p})$ points when $H(\mathbf{p}) > 0$, and the other side when $H(\mathbf{p}) < 0$.
2. If $K(\mathbf{p}) < 0$, then each neighbourhood of $\mathbf{p}$ in $S$ has points strictly on both sides of $P$.
:::

::: proof
Choose coordinates as in @prop:gmap-height, with $\mathbf{p} = \mathbf{0}$, $T_{\mathbf{p}}S$ the $xy$-plane and $\mathbf{N}(\mathbf{p}) = (0, 0, 1)$. Near $\mathbf{p}$ the surface is a graph $z = h(x, y)$ with $h(0, 0) = 0$ and $\nabla h(0, 0) = \mathbf{0}$. A point $(x, y, h(x, y))$ lies on the side of $\mathbf{N}(\mathbf{p})$ when $h(x, y) > 0$. By @prop:gcv-graph, the Hessian matrix $\operatorname{Hess} h(0, 0)$ has the determinant $K(\mathbf{p})$ and the trace $2H(\mathbf{p})$.

If $K(\mathbf{p}) > 0$, both eigenvalues of the Hessian have the same sign, the sign of $H(\mathbf{p})$. So the Hessian is positive definite when $H(\mathbf{p}) > 0$, and $h$ has a strict local minimum $0$ at the origin by @thm:second-derivative-test-rn. Then $h > 0$ near the origin, except at the origin. When $H(\mathbf{p}) < 0$ the Hessian is negative definite, and $h < 0$ near the origin in the same way.

If $K(\mathbf{p}) < 0$, the eigenvalues have opposite signs and the Hessian is indefinite. By part 3 of @thm:second-derivative-test-rn there are directions in which $h > 0$ and directions in which $h < 0$, at points as close to the origin as we like.
:::

The theorem says nothing when $K(\mathbf{p}) = 0$, and all cases occur. The surface $z = x^4 + y^4$ has a planar point at the origin and lies above its tangent plane. The surface $z = y^2 + x^3$ has a parabolic point there, and it takes both signs on the $x$-axis. The monkey saddle $z = x^3 - 3xy^2$ of @fig:gmap-monkey has a planar point and takes both signs in six sectors. The cylinder of @fig:gcv-three-shapes lies on one side and touches its tangent plane along a whole line.

A point of $S$ where $K > 0$ is elliptic, and near it $S$ looks like a cap. So a surface on which $K > 0$ at all points bends the same way at each point, like a sphere. A surface on which $K < 0$ at all points is a saddle at each point. It contains no cap, and so it cannot touch a plane from one side at any point.

::: check chk:gcv-graphs
1. Find $K$ and $H$ of the graph $z = x^2 + xy + 2y^2$ at the origin, and decide on which side of its tangent plane it lies near the origin.
2. Show that $(\pi/2, \pi/2)$ and $(0, 0)$ are critical points of $h(x, y) = \sin x \sin y$, and find $K$ at the two points of its graph.
:::
