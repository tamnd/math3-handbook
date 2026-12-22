---
title: Along a curve
---

A vector that is carried along a curve is defined at the points of the curve only. This section shows that a connection still differentiates it. The equation "the derivative is $0$" is then a linear differential equation, and its solutions carry vectors from one fibre to another.

## The derivative along a curve

Let $c \colon I \to M$ be a smooth curve. A section of $E$ along $c$ is a smooth map $s \colon I \to E$ with $s(t) \in E_{c(t)}$. The velocity $c'$ is a section of $TM$ along $c$. Not every section along $c$ comes from a section on $M$: where $c$ crosses itself, $s$ can have two values.

::: theorem thm:lcc-along-curve (Covariant derivative along a curve)
Let $\nabla$ be a connection on $E \to M$, and let $c \colon I \to M$ be a smooth curve. There is exactly one map $D_t$ from sections along $c$ to sections along $c$ that is additive and has these properties:

1. $D_t(fs) = f' s + f D_t s$ for each smooth function $f \colon I \to \mathbb{R}$;
2. if $s(t) = \tilde{s}(c(t))$ for a section $\tilde{s}$ of $E$ on an open set of $M$, then $D_t s = \nabla_{c'(t)} \tilde{s}$.
:::

The map $D_t$ is the **covariant derivative along a curve**.

::: proof
Uniqueness. By rule 1 and a bump function on $I$, as in @lem:lcc-local, the value $(D_t s)(t_0)$ depends only on $s$ near $t_0$. Take a frame $s_1, \dots, s_r$ of $E$ near $c(t_0)$ with the connection forms $\omega^i_j$, and write $s(t) = y^j(t) \, s_j(c(t))$. The rules force
$$ D_t s = \big( \dot{y}^i + \omega^i_j(c'(t)) \, y^j \big) \, s_i(c(t)) . $$ {#eq:lcc-along-curve}

Existence. On an interval that $c$ maps into the domain of a frame, define $D_t s$ by @eq:lcc-along-curve. It is additive, and rule 1 is the product rule. Rule 2 holds, because for $y^j(t) = \tilde{y}^j(c(t))$ the chain rule gives $\dot{y}^j = c'(t) \tilde{y}^j$, and then @eq:lcc-along-curve is @eq:lcc-local-formula. On the intersection of two such intervals the two definitions agree, by uniqueness. So they fit together on all of $I$.
:::

In a chart of $M$, the derivative of a vector field $V = V^k \partial_k$ along $c$ is
$$ D_t V = \big( \dot{V}^k + \Gamma^k_{ij} \, \dot{c}^i V^j \big) \partial_k . $$ {#eq:lcc-along-chart}
The curve may stand still. Along a constant curve, $s$ is a curve in one vector space, and $D_t s$ is its ordinary derivative. For the connection by projection of @ex:lcc-projection, $D_t V$ is the projection of $V'(t)$ to $T_{c(t)}M$.

## Parallel transport

::: definition def:lcc-parallel (Parallel section)
A **parallel section** along $c$ is a section $s$ along $c$ with $D_t s = 0$. A section $s$ of $E$ over an open set is parallel when $\nabla_X s = 0$ for each vector field $X$.
:::

::: figure fig:lcc-transport {fig=g8-lcc-transport width=1.0}
Transport on the ellipsoid with the half axes $2$, $1.5$ and $1$. (a) A closed curve and one vector, carried around it in the direction of the arrow. At each point the vector is tangent, and it has the same length. (b) The point where the curve starts and ends, seen from nearer. The vector comes back turned by $37.6^\circ$.
:::

::: theorem thm:lcc-parallel-transport (Parallel transport)
Let $\nabla$ be a connection on $E$, let $c \colon [a, b] \to M$ be a piecewise smooth curve, and let $v \in E_{c(a)}$. There is exactly one parallel section $s$ along $c$ with $s(a) = v$. The map
$$ P_c \colon E_{c(a)} \to E_{c(b)} , \qquad v \mapsto s(b) $$ {#eq:lcc-transport}
is a linear isomorphism.
:::

::: proof
The interval $[a, b]$ is compact. So it is a union of finitely many intervals $[t_{m-1}, t_m]$, on each of which $c$ is smooth and stays in the domain of a frame. In the frame, $D_t s = 0$ says
$$ \dot{y}(t) = -\omega(c'(t)) \, y(t) . $$ {#eq:lcc-parallel-equation}
This is a linear equation with a continuous matrix on a compact interval. Its right side is Lipschitz in $y$, with the maximum of the norm of $\omega(c'(t))$ as a constant. By @thm:cmap-picard-lindelof there is exactly one solution on all of $[t_{m-1}, t_m]$ for each initial value. Start with $v$ at $t_0 = a$, and use the value at the end of each interval as the initial value for the next one.

A linear combination of solutions is a solution. So $P_c$ is linear by uniqueness. Transport along the reversed curve is the inverse of $P_c$, since $s(a + b - t)$ is parallel along it.
:::

The map $P_c$ is parallel transport along $c$, as for surfaces in G3 (@def:geo-parallel-transport). A change of the parameter of $c$ multiplies both sides of @eq:lcc-parallel-equation by the same factor, so $P_c$ depends only on the path and its direction. If $c$ is followed by $c_1$, the transport along both is $P_{c_1} P_c$. The solution of a linear equation also depends smoothly on parameters in the coefficients (@lem:vff-smooth-dependence, with the parameters as extra variables that stay constant).

Transport compares vectors in different fibres. This recovers the connection.

::: proposition prop:lcc-from-transport (The connection from its transport)
Let $c$ be a smooth curve with $c(0) = p$ and $c'(0) = v$, and let $P_t$ be the transport along $c$ from $E_p$ to $E_{c(t)}$. For each section $s$ of $E$ near $p$
$$ \nabla_v s = \frac{d}{dt} \Big|_{t = 0} P_t^{-1} \big( s(c(t)) \big) . $$ {#eq:lcc-from-transport}
:::

::: proof
Take a basis of $E_p$ and carry it along $c$. This gives parallel sections $u_1(t), \dots, u_r(t)$ that form a basis of $E_{c(t)}$ for each $t$. Write $s(c(t)) = y^i(t) \, u_i(t)$. Then $D_t(s \circ c) = \dot{y}^i u_i$, since $D_t u_i = 0$. And $P_t^{-1}(s(c(t))) = y^i(t) \, u_i(0)$, whose derivative at $0$ is $\dot{y}^i(0) \, u_i(0) = \nabla_v s$.
:::

## Around a circle of latitude

::: example ex:lcc-latitude (The circles of latitude)
Take the connection by projection on the unit sphere, and the circle $\varphi = \text{const}$ with $\theta = t$. By @eq:lcc-sphere-forms the components of a parallel field in the frame $e_1, e_2$ satisfy
$$ \dot{y}^1 = \cos\varphi \; y^2 , \qquad \dot{y}^2 = -\cos\varphi \; y^1 . $$
So the vector turns with constant speed $\cos\varphi$ against the frame, from $e_2$ towards $e_1$. After one round it has turned by $-2\pi\cos\varphi$, and this is the same rotation as by
$$ 2\pi (1 - \cos\varphi) . $$ {#eq:lcc-latitude-angle}
For $\varphi = 60^\circ$ the angle is $\pi$: every vector comes back as its negative. For $\varphi = 30^\circ$ it is $0.8418$, or $48.2^\circ$. On the equator it is $2\pi$, which is no rotation. The number in @eq:lcc-latitude-angle is also the area of the cap inside the circle, as @thm:lgb-holonomy says for $K = 1$.
:::

::: figure fig:lcc-latitude {fig=g8-lcc-latitude width=1.0}
Transport around three circles of latitude, at $30^\circ$, $60^\circ$ and $90^\circ$ from the pole. The vector starts at the front and points north, and it goes east around the circle. The thick arrow is the vector when it is back. It has turned by $48.2^\circ$, by $180^\circ$ and not at all.
:::

You can see the angle without an equation. The connection by projection along $c$ uses only the tangent planes at the points of $c$. The cone that touches the sphere along the circle has the same tangent planes there, so it gives the same transport. A cone without its tip rolls out flat, and in the plane a parallel vector is constant. The slant length of the cone is $\tan\varphi$ and the length of the circle is $2\pi\sin\varphi$. So the cone rolls out to a sector with the angle $2\pi \sin\varphi / \tan\varphi = 2\pi\cos\varphi$, and the missing angle is $2\pi(1 - \cos\varphi)$.

::: figure fig:lcc-cone {fig=g8-lcc-cone width=1.0}
The same transport on a flat piece of paper. (a) The cone that touches the sphere along the circle at $60^\circ$ from the pole. (b) The cone cut open along the thick line and rolled out: a sector with the angle $2\pi\cos 60^\circ = \pi$. The arrows are parallel in the plane. At the first edge the arrow points to the tip, and at the last edge it points away from the tip. The two edges are the same line on the cone.
:::

::: pitfall pit:lcc-depends-on-path
"Transport from $p$ to $q$" has no meaning without a curve. On the sphere, carry a vector from the north pole down two different meridians to the equator, and then along the equator to one point. The results differ by the angle between the meridians.
:::

::: check chk:lcc-curves
1. Let $c$ be constant, $c(t) = p$, and let $s(t) = (\cos t) u + (\sin t) v$ with $u, v \in E_p$. Compute $D_t s$. Which sections along $c$ are parallel?
2. At which angles $\varphi$ from the pole does each vector come back to itself after one round of the circle of latitude? After two rounds?
3. Let $E = M \times \mathbb{R}$ with $\nabla_X s = Xs + \alpha(X) s$ for a $1$-form $\alpha$. Compute $P_c$ for a curve $c$.
:::
