---
title: The covariant derivative
---

A vector field along a curve in the plane is parallel when it is constant, that is, when its derivative is zero. On a surface a tangent field cannot be constant in space unless the tangent planes along the curve agree. The derivative of a tangent field has a part along the normal, which comes from the bending of the surface in space, and a tangent part. A bug on the surface sees only the tangent part. We show that this part is intrinsic, and we use it to say when a tangent field does not turn.

In this chapter $S$ is a regular surface and all curves and fields are smooth, unless we say that they are piecewise smooth. For a curve $\boldsymbol{\alpha} \colon I \to S$, a **tangent field along** $\boldsymbol{\alpha}$ is a smooth map $\mathbf{w} \colon I \to \mathbb{R}^3$ with $\mathbf{w}(t) \in T_{\boldsymbol{\alpha}(t)}S$ for all $t$. The velocity $\boldsymbol{\alpha}'$ is an example.

## The tangent part of the derivative

::: definition def:geo-covariant-derivative (Covariant derivative)
Let $\mathbf{w}$ be a tangent field along a curve $\boldsymbol{\alpha} \colon I \to S$, and let $\mathbf{N}$ be a unit normal of $S$ at the points of $\boldsymbol{\alpha}$. The **covariant derivative** of $\mathbf{w}$ is the orthogonal projection of $\mathbf{w}'(t)$ onto $T_{\boldsymbol{\alpha}(t)}S$,
$$ \frac{D\mathbf{w}}{dt} = \mathbf{w}' - \langle \mathbf{w}', \mathbf{N} \rangle \, \mathbf{N} . $$ {#eq:geo-covariant}
:::

The projection does not depend on the sign of $\mathbf{N}$, so we need no orientation of $S$. On a plane the normal is constant and $\langle \mathbf{w}, \mathbf{N} \rangle = 0$, so $\langle \mathbf{w}', \mathbf{N} \rangle = 0$ and $D\mathbf{w}/dt = \mathbf{w}'$. On a curved surface the two differ. Along the equator $\boldsymbol{\alpha}(t) = (\cos t, \sin t, 0)$ of the unit sphere, the velocity has the derivative $\boldsymbol{\alpha}'' = -\boldsymbol{\alpha}$, which is normal, so $D\boldsymbol{\alpha}'/dt = \mathbf{0}$. The equator does not turn as seen from the sphere, although it turns in space.

The definition uses the normal, an extrinsic object. The next theorem shows that the result depends only on $E$, $F$, $G$.

::: theorem thm:geo-covariant-intrinsic (The covariant derivative in a chart)
Let $\mathbf{x}$ be a chart, let $\boldsymbol{\alpha}(t) = \mathbf{x}(u(t), v(t))$, and let $\mathbf{w} = a\,\mathbf{x}_u + b\,\mathbf{x}_v$ be a tangent field along $\boldsymbol{\alpha}$, with smooth functions $a$, $b$ of $t$. Then
$$ \begin{aligned} \frac{D\mathbf{w}}{dt} &= \big( a' + \Gamma^1_{11}\,a u' + \Gamma^1_{12}\,(a v' + b u') + \Gamma^1_{22}\,b v' \big)\,\mathbf{x}_u \\ &\quad + \big( b' + \Gamma^2_{11}\,a u' + \Gamma^2_{12}\,(a v' + b u') + \Gamma^2_{22}\,b v' \big)\,\mathbf{x}_v , \end{aligned} $$ {#eq:geo-covariant-chart}
with the Christoffel symbols at $(u(t), v(t))$. So $D\mathbf{w}/dt$ depends only on the curve, on $a$, $b$, and on $E$, $F$, $G$ and their first derivatives.
:::

::: proof
By the chain rule, $(\mathbf{x}_u)' = u'\,\mathbf{x}_{uu} + v'\,\mathbf{x}_{uv}$ and $(\mathbf{x}_v)' = u'\,\mathbf{x}_{uv} + v'\,\mathbf{x}_{vv}$. So
$$ \mathbf{w}' = a'\,\mathbf{x}_u + b'\,\mathbf{x}_v + a u'\,\mathbf{x}_{uu} + (a v' + b u')\,\mathbf{x}_{uv} + b v'\,\mathbf{x}_{vv} . $$
Replace the second derivatives by @eq:egr-frame. The terms with $\mathbf{N}$ are the normal part of $\mathbf{w}'$, and the projection removes them. The other terms are @eq:geo-covariant-chart. The symbols depend only on $E$, $F$, $G$ and their first derivatives, by @prop:egr-christoffel-formulas.
:::

With the index notation of Chapter 7, write $x^1 = u$, $x^2 = v$ and $\mathbf{w} = w^1\mathbf{x}_u + w^2\mathbf{x}_v$. Then @eq:geo-covariant-chart reads
$$ \Big( \frac{D\mathbf{w}}{dt} \Big)^k = (w^k)' + \sum_{i, j = 1}^{2} \Gamma^k_{ij}\,(x^i)'\,w^j , \qquad k = 1, 2 . $$ {#eq:geo-covariant-index}
For an abstract surface (@def:egr-abstract-metric) there is no normal, and we take @eq:geo-covariant-index as the definition of the covariant derivative of a field $(w^1, w^2)$ along a curve $(u(t), v(t))$ in $U$.

Let $\boldsymbol{\varphi}$ be a local isometry and let $\bar{\mathbf{x}} = \boldsymbol{\varphi} \circ \mathbf{x}$. The two charts have the same Christoffel symbols. A field $\mathbf{w} = a\,\mathbf{x}_u + b\,\mathbf{x}_v$ along $\boldsymbol{\alpha}$ goes to the field $d\boldsymbol{\varphi}(\mathbf{w}) = a\,\bar{\mathbf{x}}_u + b\,\bar{\mathbf{x}}_v$ along $\boldsymbol{\varphi} \circ \boldsymbol{\alpha}$, with the same $a$ and $b$. So @eq:geo-covariant-chart gives
$$ \frac{D}{dt}\, d\boldsymbol{\varphi}(\mathbf{w}) = d\boldsymbol{\varphi}\Big( \frac{D\mathbf{w}}{dt} \Big) . $$ {#eq:geo-covariant-isometry}
A local isometry keeps covariant derivatives, like all intrinsic quantities.

The covariant derivative follows the rules of the ordinary derivative.

::: proposition prop:geo-covariant-rules (Rules of the covariant derivative)
Let $\mathbf{v}$ and $\mathbf{w}$ be tangent fields along $\boldsymbol{\alpha}$, and let $f$ be a smooth function on $I$. Then
$$ \frac{D(\mathbf{v} + \mathbf{w})}{dt} = \frac{D\mathbf{v}}{dt} + \frac{D\mathbf{w}}{dt} , \qquad \frac{D(f\mathbf{w})}{dt} = f'\,\mathbf{w} + f\,\frac{D\mathbf{w}}{dt} , \qquad \frac{d}{dt} \langle \mathbf{v}, \mathbf{w} \rangle = \Big\langle \frac{D\mathbf{v}}{dt}, \mathbf{w} \Big\rangle + \Big\langle \mathbf{v}, \frac{D\mathbf{w}}{dt} \Big\rangle . $$ {#eq:geo-covariant-rules}
:::

::: proof
The projection onto $T_{\boldsymbol{\alpha}(t)}S$ is linear, so the first rule follows from $(\mathbf{v} + \mathbf{w})' = \mathbf{v}' + \mathbf{w}'$. The second follows from $(f\mathbf{w})' = f'\mathbf{w} + f\mathbf{w}'$, since $f'\mathbf{w}$ is tangent. For the third, $\langle \mathbf{v}, \mathbf{w} \rangle' = \langle \mathbf{v}', \mathbf{w} \rangle + \langle \mathbf{v}, \mathbf{w}' \rangle$. The vector $\mathbf{w}$ is tangent, so $\langle \mathbf{v}', \mathbf{w} \rangle = \langle D\mathbf{v}/dt, \mathbf{w} \rangle$, and in the same way $\langle \mathbf{v}, \mathbf{w}' \rangle = \langle \mathbf{v}, D\mathbf{w}/dt \rangle$.
:::

## Parallel fields and parallel transport

::: definition def:geo-parallel-field (Parallel field)
A tangent field $\mathbf{w}$ along $\boldsymbol{\alpha}$ is **parallel** if $D\mathbf{w}/dt = \mathbf{0}$ at all $t$.
:::

A parallel field changes only in the normal direction, so a bug on the surface sees it as constant. On a plane the parallel fields are the constant fields. The velocity of the equator of the sphere is parallel along the equator. By @eq:geo-covariant-chart, a field $\mathbf{w} = a\,\mathbf{x}_u + b\,\mathbf{x}_v$ is parallel exactly when
$$ \begin{aligned} a' &= -\Gamma^1_{11}\,a u' - \Gamma^1_{12}\,(a v' + b u') - \Gamma^1_{22}\,b v' , \\ b' &= -\Gamma^2_{11}\,a u' - \Gamma^2_{12}\,(a v' + b u') - \Gamma^2_{22}\,b v' . \end{aligned} $$ {#eq:geo-transport-system}
For a given curve this is a linear system for $(a, b)$, with coefficients that are smooth functions of $t$.

::: proposition prop:geo-transport-exists (Parallel fields exist)
Let $\boldsymbol{\alpha} \colon [t_0, t_1] \to S$ be a curve and $\mathbf{w}_0 \in T_{\boldsymbol{\alpha}(t_0)}S$. There is exactly one parallel field $\mathbf{w}$ along $\boldsymbol{\alpha}$ with $\mathbf{w}(t_0) = \mathbf{w}_0$.
:::

::: proof
First let $\boldsymbol{\alpha}$ lie in the image of one chart. Then @eq:geo-transport-system is a linear system on $[t_0, t_1]$, and @thm:scv-linear-ode gives exactly one solution with the given value at $t_0$. In general, each point $\boldsymbol{\alpha}(t)$ lies in the image of a chart, and the preimages under $\boldsymbol{\alpha}$ of these images are open sets that cover $[t_0, t_1]$. Since $[t_0, t_1]$ is compact, there are points $t_0 = s_0 < s_1 < \dots < s_m = t_1$ such that $\boldsymbol{\alpha}([s_{i-1}, s_i])$ lies in the image of one chart for each $i$. Solve on $[s_0, s_1]$, then on $[s_1, s_2]$ with the value at $s_1$ that the first solution gives, and so on. The field that results is smooth, because near each $s_i$ it is the solution of one linear system in a chart that contains $\boldsymbol{\alpha}(s_i)$. On the overlap of two charts the two solutions agree, since the condition $D\mathbf{w}/dt = \mathbf{0}$ does not depend on the chart. So the field is unique.
:::

::: definition def:geo-parallel-transport (Parallel transport)
Let $\boldsymbol{\alpha} \colon [t_0, t_1] \to S$ be a curve from $\mathbf{p} = \boldsymbol{\alpha}(t_0)$ to $\mathbf{q} = \boldsymbol{\alpha}(t_1)$. The **parallel transport** along $\boldsymbol{\alpha}$ is the map $P_{\boldsymbol{\alpha}} \colon T_{\mathbf{p}}S \to T_{\mathbf{q}}S$ that sends $\mathbf{w}_0$ to $\mathbf{w}(t_1)$, where $\mathbf{w}$ is the parallel field with $\mathbf{w}(t_0) = \mathbf{w}_0$. For a piecewise smooth curve, transport along each smooth piece in turn.
:::

::: theorem thm:geo-transport-isometry (Transport keeps inner products)
The parallel transport $P_{\boldsymbol{\alpha}}$ is a linear isometry of $T_{\mathbf{p}}S$ onto $T_{\mathbf{q}}S$.
:::

::: proof
If $\mathbf{v}$ and $\mathbf{w}$ are parallel, then so is $c\mathbf{v} + \mathbf{w}$ for each number $c$, by @eq:geo-covariant-rules. By uniqueness it is the parallel field with the initial value $c\mathbf{v}_0 + \mathbf{w}_0$, so $P_{\boldsymbol{\alpha}}$ is linear. By the third rule of @eq:geo-covariant-rules, $\langle \mathbf{v}, \mathbf{w} \rangle' = 0$, so $\langle \mathbf{v}(t_1), \mathbf{w}(t_1) \rangle = \langle \mathbf{v}_0, \mathbf{w}_0 \rangle$. A linear map that keeps inner products is one to one, and $T_{\mathbf{p}}S$ and $T_{\mathbf{q}}S$ have the same dimension, so $P_{\boldsymbol{\alpha}}$ is onto.
:::

So a parallel field keeps its length, and two parallel fields keep the angle between them. On a plane the transport along every curve from $\mathbf{p}$ to $\mathbf{q}$ is the identity. On a curved surface the transport depends on the curve, and transport around a closed curve can turn a vector.

## Transport around a circle of latitude

::: example ex:geo-transport-latitude (Around a circle of latitude)
Take the chart $\mathbf{x}(u, v) = (\cos v\cos u, \cos v\sin u, \sin v)$ of the unit sphere, with the longitude $u$ and the latitude $v$. It is the chart of a surface of revolution with $\varphi = \cos v$, so by @ex:egr-revolution the symbols that are not zero are $\Gamma^1_{12} = -\tan v$ and $\Gamma^2_{11} = \sin v\cos v$. Let $0 < v_0 < \pi/2$, and let $\boldsymbol{\alpha}(t) = \mathbf{x}(t, v_0)$ for $0 \le t \le 2\pi$. Then $u' = 1$ and $v' = 0$, and @eq:geo-transport-system becomes
$$ a' = \tan v_0 \, b , \qquad b' = -\sin v_0\cos v_0 \, a . $$
The vectors $\mathbf{e}_1 = \mathbf{x}_u/\cos v_0$ and $\mathbf{e}_2 = \mathbf{x}_v$ are an orthonormal basis of the tangent plane along $\boldsymbol{\alpha}$, and $\mathbf{w} = A\,\mathbf{e}_1 + B\,\mathbf{e}_2$ with $A = a\cos v_0$ and $B = b$. With $s = \sin v_0$ the system becomes $A' = sB$, $B' = -sA$, so
$$ \begin{pmatrix} A(t) \\ B(t) \end{pmatrix} = \begin{pmatrix} \cos st & \sin st \\ -\sin st & \cos st \end{pmatrix} \begin{pmatrix} A(0) \\ B(0) \end{pmatrix} . $$ {#eq:geo-latitude-rotation}
The field turns at the constant rate $s$ against the basis $\mathbf{e}_1$, $\mathbf{e}_2$, which itself returns to its start after one turn. After one turn the vector has turned by the angle $-2\pi\sin v_0$. On the equator it does not turn, and near the pole it turns by almost a full turn.
:::

A cone explains the angle. Let $C$ be the cone that touches the sphere along the circle, with its vertex on the axis at the height $1/\sin v_0$. Along the circle the cone and the sphere have the same tangent planes. The covariant derivative of a field along the circle uses only the field and these tangent planes, so a field is parallel along the circle on the sphere exactly when it is parallel on the cone. The distance from the vertex to the circle along the cone is $\cos v_0/\sin v_0$, and the circle has the length $2\pi\cos v_0$. So the cone, cut along a line from the vertex and unrolled, is a sector of the plane with radius $\cot v_0$ and the angle $2\pi\cos v_0/\cot v_0 = 2\pi\sin v_0$ (@exr:ffm-cone). Unrolling is a local isometry, so by @eq:geo-covariant-isometry it maps parallel fields on the cone to parallel fields in the plane, which are constant. @fig:geo-transport-latitude shows the constant field on the sector. When we roll the sector back, the two edges meet, and the direction toward the vertex at the end differs from the one at the start by the angle of the sector.

::: figure fig:geo-transport-latitude {fig=g3-geo-transport-latitude width=1.0}
Left: a vector of the unit sphere carried by parallel transport around the circle of latitude $v_0 = 0.6$, drawn at twelve points, and the cone that touches the sphere along the circle. The vector at the end differs from the vector at the start by the angle $2\pi\sin v_0$. Right: the cone laid flat as a sector of radius $\cot v_0$ and angle $2\pi\sin v_0$, on which the parallel field is constant. The computer solved @eq:geo-transport-system by the Runge-Kutta method of @alg:geo-transport and checked @eq:geo-latitude-rotation to $10^{-9}$.
:::

The area of the cap of the sphere above the circle is $2\pi(1 - \sin v_0)$. Up to a multiple of $2\pi$, the angle $-2\pi\sin v_0$ of the transport equals this area, which is the integral of $K = 1$ over the cap. This is no accident. Chapter 9 proves that the angle by which transport around the boundary of a small region turns a vector is the integral of $K$ over the region.

::: check chk:geo-covariant
1. Let $\mathbf{w}$ be a tangent field along a curve in the $xy$-plane. Show that $D\mathbf{w}/dt = \mathbf{w}'$.
2. Is the field $\mathbf{x}_v$ parallel along the equator $v = 0$ of the sphere chart of @ex:geo-transport-latitude? Is it parallel along the circle $v = \pi/4$?
3. At which latitude does transport once around the circle turn each vector into its negative?
:::
