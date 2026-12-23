---
title: Killing fields
---

For harmonic forms the curvature enters with the sign $+$. For Killing fields it enters with the sign $-$, and the method works for $\operatorname{Ric} \le 0$.

## The formula

::: lemma lem:boch-killing (The rough Laplacian of a Killing field)
A [[killing-field|Killing field]] $X$ satisfies $\operatorname{div} X = 0$ and
$$ \nabla^*\nabla X = \operatorname{Ric}(X) , \qquad \tfrac12 \Delta|X|^2 = |\nabla X|^2 - \operatorname{Ric}(X, X) . $$ {#eq:boch-killing}
:::

::: proof
By @prop:lcc-killing the map $v \mapsto \nabla_v X$ is skew at each point, so its trace is $0$. Take a frame that is parallel at $p$. Differentiate $\langle \nabla_{e_i} X, e_j \rangle = -\langle \nabla_{e_j} X, e_i \rangle$ in the direction $e_i$, and use @eq:boch-commute:
$$ \langle \nabla^2_{ii} X, e_j \rangle = -\langle \nabla^2_{ij} X, e_i \rangle = -\langle \nabla^2_{ji} X, e_i \rangle - \langle R(e_i, e_j) X, e_i \rangle . $$
Sum over $i$. The left side gives $-\langle \nabla^*\nabla X, e_j \rangle$. The first sum on the right is $-e_j(\operatorname{div} X) = 0$, and the second one is $-\operatorname{Ric}(e_j, X)$. The last formula is @eq:boch-rough.
:::

On $S^2$ the rotation field $X = \partial_\theta$ has $|X|^2 = \sin^2\varphi = 1 - z^2$. At the pole $X = 0$ and $|\nabla X|^2 = 2$, since $\nabla X$ is the rotation by $90°$ there. And $\frac12 \Delta(1 - z^2) = -|\nabla z|^2 - z \Delta z = 3z^2 - 1 = 2$. So the signs are right.

::: proposition prop:boch-killing-number (The number of Killing fields)
Let $M$ be connected. A Killing field $X$ is determined by $X_p$ and $(\nabla X)_p$ at one point $p$. So the Killing fields of $M$ form a space of dimension at most $n + \frac12 n(n-1) = \frac12 n(n+1)$.
:::

::: proof
Let $X_p = 0$ and $(\nabla X)_p = 0$. Along a geodesic $\gamma$ from $p$ the field $X$ is a Jacobi field with $J(0) = 0$ and $J'(0) = \nabla_{\gamma'(0)} X = 0$ (@prop:jac-killing). So $X = 0$ along $\gamma$, and $X = 0$ near $p$. Hence the set of the points where $X$ and $\nabla X$ are $0$ is open. It is closed too, and $M$ is connected. So $X = 0$. The pair $(X_p, (\nabla X)_p)$ lies in $T_pM$ times the skew maps of $T_pM$.
:::

The rotations of $S^n$ give $\frac12 n(n+1)$ independent Killing fields. So the bound is reached.

## Nonpositive Ricci curvature

::: theorem thm:boch-killing (Bochner's theorem for Killing fields)
Let $M$ be a compact connected Riemannian manifold with $\operatorname{Ric} \le 0$.

1. Each Killing field is parallel. So the Killing fields form a space of dimension at most $n$.
2. If $\operatorname{Ric}(v, v) < 0$ for all $v \ne 0$ at one point, then $0$ is the only Killing field.
3. In the case 2 the isometry group $\operatorname{Iso}(M)$ is finite.
:::

::: proof
1. The integral of @eq:boch-killing is
$$ \int_M |\nabla X|^2 \, dV_g = \int_M \operatorname{Ric}(X, X) \, dV_g \le 0 . $$ {#eq:boch-killing-integral}
So $\nabla X = 0$. A parallel field is known from its value at one point.

2. By 1 the length $|X|$ is constant, and both sides of @eq:boch-killing-integral are $0$. So $\operatorname{Ric}(X, X) = 0$ everywhere, and $X_p = 0$ at the given point.

3. We use the fact that Section 6.8 states without a proof: $\operatorname{Iso}(M)$ is a Lie group that acts smoothly on $M$. A one-parameter subgroup of it is the flow of a field $X$ on $M$. This flow consists of isometries, so $X$ is a Killing field, and by 2 $X = 0$. So $\operatorname{Iso}(M)$ has no one-parameter subgroups except the trivial one, and its dimension is $0$. By @prop:hori-isometry-compact it is compact. A compact discrete space is finite.
:::

@fig:boch-killing shows a Killing field on three surfaces.

::: figure fig:boch-killing {fig=g8-boch-killing width=1.0}
Flow lines of Killing fields. (a) The sphere has a space of dimension $3$. Here is a rotation. It has two zeros, and its length changes. (b) A torus of revolution has dimension $1$. The length still changes. (c) The flat torus has dimension $2$. All Killing fields are parallel and have constant length.
:::

::: example ex:boch-killing (Four surfaces)
- On $S^2$ the Killing fields are the rotation fields (@thm:tlie-killing-sphere). Each has a zero, so none is parallel except $0$. Here $\operatorname{Ric} > 0$.
- A torus of revolution has the Killing fields $c \, \partial_u$ (@ex:tlie-killing-tori). They are not parallel. This is no contradiction, since $K$ is positive on the outer half.
- On the flat torus they are parallel, as the theorem says.
- A compact connected surface $\Sigma$ with $K < 0$ has no Killing field except $0$, and $\operatorname{Iso}(\Sigma)$ is finite. This holds for each genus $\ge 2$ with a hyperbolic metric (@ex:scc-octagon), and for each other metric with $K < 0$.
:::

The finite group can be large, and it depends on the metric. A manifold with $\operatorname{Ric} < 0$ can still have many local isometries: $\mathbb{H}^n$ has as many Killing fields as $S^n$. They do not go down to a compact quotient.

::: check chk:boch-killing
1. Show that a compact $M$ with $\operatorname{Ric} \le 0$ and a Killing field $X \ne 0$ has $\chi(M) = 0$. You may use that a field without zeros gives $\chi(M) = 0$.
2. Which part of the proof fails for $M = \mathbb{H}^n$?
3. Can the circle act on $\Sigma_2$ by isometries of some metric, such that not all of its elements act as the identity?
:::
