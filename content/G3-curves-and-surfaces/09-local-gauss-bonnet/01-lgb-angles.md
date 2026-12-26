---
title: Angles along a curve
---

The theorem of turning tangents (@thm:gpc-hopf) measures the angle of the tangent of a plane curve against a fixed direction. On a surface there is no fixed direction. In this section we choose one in a chart: a field of unit tangent vectors $\mathbf{e}_1$, with a second field $\mathbf{e}_2$ at a right angle to it. The angle of a vector field along a curve against $\mathbf{e}_1$ then has a derivative, and this derivative splits into two parts. One part is the covariant derivative of the field. The other part depends only on the frame and on the velocity of the curve, and in @sec:lgb-theorem Green's theorem turns it into the integral of the Gauss curvature.

## The frame of a chart

Let $S$ be an oriented surface with the Gauss map $\mathbf{N}$ (@def:gmap-gauss-map). A chart $\mathbf{x} \colon U \to S$ is a [positive chart]{.idx} when its chart normal @eq:rsf-chart-normal is $\mathbf{N}$. If $U$ is connected, a chart is positive or becomes positive when we exchange $u$ and $v$. On a positive chart put
$$ \mathbf{e}_1 = \frac{\mathbf{x}_u}{\sqrt{E}} , \qquad \mathbf{e}_2 = \mathbf{N} \times \mathbf{e}_1 , $$ {#eq:lgb-frame}
as functions of $(u, v)$. They are smooth unit tangent vectors with $\mathbf{e}_1 \cdot \mathbf{e}_2 = 0$ and $\mathbf{e}_1 \times \mathbf{e}_2 = \mathbf{N}$. The vector $\mathbf{e}_2$ is the vector that the Gram-Schmidt process makes from $\mathbf{x}_v$, since
$$ \mathbf{x}_v \cdot \mathbf{e}_2 = \mathbf{x}_v \cdot (\mathbf{N} \times \mathbf{e}_1) = \mathbf{N} \cdot (\mathbf{e}_1 \times \mathbf{x}_v) = \frac{\lVert \mathbf{x}_u \times \mathbf{x}_v \rVert}{\sqrt{E}} = \frac{\sqrt{EG - F^2}}{\sqrt{E}} > 0 . $$
The derivatives of $\mathbf{e}_1$ have no part along $\mathbf{e}_1$, because $\mathbf{e}_1$ is a unit vector. Their parts along $\mathbf{e}_2$ are the two functions
$$ a = (\mathbf{e}_1)_u \cdot \mathbf{e}_2 , \qquad b = (\mathbf{e}_1)_v \cdot \mathbf{e}_2 , $$ {#eq:lgb-connection}
which tell how fast $\mathbf{e}_1$ turns toward $\mathbf{e}_2$ along the two families of coordinate curves. They depend only on the first fundamental form. Indeed $(\mathbf{e}_1)_u$ is $\mathbf{x}_{uu}/\sqrt{E}$ plus a multiple of $\mathbf{x}_u$, and $\mathbf{x}_u \cdot \mathbf{e}_2 = 0$. With $\mathbf{e}_2 = (E\mathbf{x}_v - F\mathbf{x}_u)/\sqrt{E(EG - F^2)}$ and the formulas $\mathbf{x}_{uu} \cdot \mathbf{x}_u = \frac12 E_u$, $\mathbf{x}_{uu} \cdot \mathbf{x}_v = F_u - \frac12 E_v$ and $\mathbf{x}_{uv} \cdot \mathbf{x}_u = \frac12 E_v$, $\mathbf{x}_{uv} \cdot \mathbf{x}_v = \frac12 G_u$, we get
$$ a = \frac{2EF_u - EE_v - FE_u}{2E\sqrt{EG - F^2}} , \qquad b = \frac{EG_u - FE_v}{2E\sqrt{EG - F^2}} . $$ {#eq:lgb-ab}
For orthogonal coordinates, with $F = 0$, this is $a = -E_v/(2\sqrt{EG})$ and $b = G_u/(2\sqrt{EG})$.

## The angle of a field

Chapter 8 defines the covariant derivative $D\mathbf{w}/dt$ of a tangent vector field $\mathbf{w}$ along a curve on $S$ as the tangent part of $\mathbf{w}'$. We need one fact about it. If $\mathbf{w}$ is a unit field, then $\mathbf{w}' \cdot \mathbf{w} = 0$, so $D\mathbf{w}/dt$ is a multiple of $\mathbf{N} \times \mathbf{w}$, the unit tangent vector at a right angle to $\mathbf{w}$ on its left. The factor is the algebraic value
$$ \Big[ \frac{D\mathbf{w}}{dt} \Big] = \mathbf{w}' \cdot (\mathbf{N} \times \mathbf{w}) . $$ {#eq:lgb-algebraic}
It tells how fast $\mathbf{w}$ turns to the left in the surface, and it is $0$ for a parallel field. For the unit tangent $\boldsymbol{\alpha}'$ of a curve with arc length $s$, it is the geodesic curvature $\kappa_g$ of the curve.

Let $\boldsymbol{\alpha}(t) = \mathbf{x}(u(t), v(t))$ be a differentiable curve in $\mathbf{x}(U)$, and let $\mathbf{w}$ be a differentiable unit tangent field along it. The map $t \mapsto (\mathbf{w} \cdot \mathbf{e}_1, \ \mathbf{w} \cdot \mathbf{e}_2)$ goes into the unit circle, so by @thm:gpc-lifting it has an angle function $\psi$ (@def:gpc-angle-function), and
$$ \mathbf{w} = \cos\psi \, \mathbf{e}_1 + \sin\psi \, \mathbf{e}_2 . $$ {#eq:lgb-angle}
The function $\psi$ is differentiable, since it is the integral of $w_1 w_2' - w_2 w_1'$ for the two coordinates $w_1$ and $w_2$, as in the proof of @prop:gpc-angle-derivative. We call $\psi$ an angle of $\mathbf{w}$ against $\mathbf{e}_1$. Two of them differ by a constant multiple of $2\pi$. @fig:lgb-frame shows the frame and a field along a curve.

::: figure fig:lgb-frame {fig=g3-lgb-frame width=0.8}
The frame $\mathbf{e}_1$, $\mathbf{e}_2$ (dark arrows) of the chart $\mathbf{x}(u, v) = (u, v, \frac14(u^2 - v^2))$ at four points of a curve, and a unit field $\mathbf{w}$ along the curve (coloured arrows). At each point $\psi$ is the angle from $\mathbf{e}_1$ to $\mathbf{w}$ in the tangent plane.
:::

::: lemma lem:lgb-frame (The frame lemma) {lean="none: this library has only part 1 at one point, not part 2 with the curvature"}
Let $\mathbf{x} \colon U \to S$ be a positive chart with the frame @eq:lgb-frame and the functions $a$ and $b$ of @eq:lgb-connection.

1. Let $\boldsymbol{\alpha}(t) = \mathbf{x}(u(t), v(t))$ be a differentiable curve, $\mathbf{w}$ a differentiable unit tangent field along it and $\psi$ an angle of $\mathbf{w}$ against $\mathbf{e}_1$. Then
$$ \Big[ \frac{D\mathbf{w}}{dt} \Big] = \psi' + a\,u' + b\,v' . $$ {#eq:lgb-frame-derivative}
2. The functions $a$ and $b$ satisfy
$$ b_u - a_v = -K\sqrt{EG - F^2} . $$ {#eq:lgb-frame-curvature}
:::

::: proof
1. Along $\boldsymbol{\alpha}$ the frame vectors are functions of $t$, with $\mathbf{e}_1' = (\mathbf{e}_1)_u u' + (\mathbf{e}_1)_v v'$. So $\mathbf{e}_1' \cdot \mathbf{e}_2 = a u' + b v'$. From $\mathbf{e}_1 \cdot \mathbf{e}_2 = 0$ we get $\mathbf{e}_2' \cdot \mathbf{e}_1 = -(a u' + b v')$, and $\mathbf{e}_1' \cdot \mathbf{e}_1 = \mathbf{e}_2' \cdot \mathbf{e}_2 = 0$. The derivative of @eq:lgb-angle is
$$ \mathbf{w}' = \psi' \big( -\sin\psi \, \mathbf{e}_1 + \cos\psi \, \mathbf{e}_2 \big) + \cos\psi \, \mathbf{e}_1' + \sin\psi \, \mathbf{e}_2' , $$
and $\mathbf{N} \times \mathbf{w} = -\sin\psi \, \mathbf{e}_1 + \cos\psi \, \mathbf{e}_2$. The dot product of the two is
$$ \psi' + \cos^2\psi \, (\mathbf{e}_1' \cdot \mathbf{e}_2) - \sin^2\psi \, (\mathbf{e}_2' \cdot \mathbf{e}_1) = \psi' + a u' + b v' . $$
2. The chart is smooth, so $(\mathbf{e}_1)_{uv} = (\mathbf{e}_1)_{vu}$, and the derivatives of @eq:lgb-connection give
$$ b_u - a_v = (\mathbf{e}_1)_v \cdot (\mathbf{e}_2)_u - (\mathbf{e}_1)_u \cdot (\mathbf{e}_2)_v . $$
Write each derivative in the frame $\mathbf{e}_1$, $\mathbf{e}_2$, $\mathbf{N}$. The vector $(\mathbf{e}_1)_v$ has no part along $\mathbf{e}_1$, and $(\mathbf{e}_2)_u$ has no part along $\mathbf{e}_2$. So their dot product is the product of their parts along $\mathbf{N}$, and the same holds for the second product. Since $\mathbf{e}_i \cdot \mathbf{N} = 0$, the part of $(\mathbf{e}_i)_u$ along $\mathbf{N}$ is $-\mathbf{e}_i \cdot \mathbf{N}_u$, and the same with $v$. So
$$ b_u - a_v = (\mathbf{e}_1 \cdot \mathbf{N}_v)(\mathbf{e}_2 \cdot \mathbf{N}_u) - (\mathbf{e}_1 \cdot \mathbf{N}_u)(\mathbf{e}_2 \cdot \mathbf{N}_v) = -\det \begin{pmatrix} \mathbf{e}_1 \cdot \mathbf{N}_u & \mathbf{e}_1 \cdot \mathbf{N}_v \\ \mathbf{e}_2 \cdot \mathbf{N}_u & \mathbf{e}_2 \cdot \mathbf{N}_v \end{pmatrix} . $$
The matrix is the matrix of the linear map $(\xi, \eta) \mapsto d\mathbf{N}(\xi\mathbf{x}_u + \eta\mathbf{x}_v)$ in the basis $\mathbf{e}_1$, $\mathbf{e}_2$. It is the product $AB$ of the matrix $A$ of $d\mathbf{N}_{\mathbf{p}}$ in this basis and the matrix $B$ whose columns are $\mathbf{x}_u$ and $\mathbf{x}_v$ in this basis. Now $\det A = \det(-W_{\mathbf{p}}) = K$ by @def:gcv-gauss-curvature, and
$$ \det B = (\mathbf{x}_u \cdot \mathbf{e}_1)(\mathbf{x}_v \cdot \mathbf{e}_2) - (\mathbf{x}_v \cdot \mathbf{e}_1)(\mathbf{x}_u \cdot \mathbf{e}_2) = (\mathbf{x}_u \times \mathbf{x}_v) \cdot (\mathbf{e}_1 \times \mathbf{e}_2) = \sqrt{EG - F^2} , $$
since $\mathbf{e}_1 \times \mathbf{e}_2 = \mathbf{N}$ and the chart is positive.
:::

By @eq:lgb-ab the left side of @eq:lgb-frame-curvature depends only on $E$, $F$ and $G$. So the lemma gives a second proof that $K$ depends only on the first fundamental form, the Theorema Egregium of Chapter 7. For isothermal coordinates, with $E = G = \lambda^2$ and $F = 0$, @eq:lgb-ab gives $a = -\lambda_v/\lambda$ and $b = \lambda_u/\lambda$, and @eq:lgb-frame-curvature becomes
$$ K = -\frac{\Delta \log\lambda}{\lambda^2} , \qquad \Delta = \frac{\partial^2}{\partial u^2} + \frac{\partial^2}{\partial v^2} , $$ {#eq:lgb-isothermal}
the formula for $K$ in isothermal coordinates of Chapter 7.

## Two fields, and the geodesic curvature

Part 1 of the lemma compares one field with the frame. Two fields along the same curve can be compared without a frame. Let $\mathbf{v}$ and $\mathbf{w}$ be unit tangent fields along a curve. A differentiable function $\varphi$ with
$$ \mathbf{w} = \cos\varphi \, \mathbf{v} + \sin\varphi \, (\mathbf{N} \times \mathbf{v}) $$
is an angle from $\mathbf{v}$ to $\mathbf{w}$.

::: theorem thm:lgb-angle-derivative (The derivative of the angle between two fields)
Let $\mathbf{v}$ and $\mathbf{w}$ be differentiable unit tangent fields along a curve on an oriented surface, and let $\varphi$ be a differentiable angle from $\mathbf{v}$ to $\mathbf{w}$. Then
$$ \Big[ \frac{D\mathbf{w}}{dt} \Big] - \Big[ \frac{D\mathbf{v}}{dt} \Big] = \frac{d\varphi}{dt} . $$ {#eq:lgb-angle-derivative}
:::

::: proof
We prove the theorem for a curve in the image of one positive chart, and @exr:lgb-angle-derivative gives a proof without charts. Let $\psi$ be an angle of $\mathbf{v}$ against $\mathbf{e}_1$. Then $\mathbf{N} \times \mathbf{v} = -\sin\psi \, \mathbf{e}_1 + \cos\psi \, \mathbf{e}_2$, and the addition formulas give $\mathbf{w} = \cos(\psi + \varphi)\,\mathbf{e}_1 + \sin(\psi + \varphi)\,\mathbf{e}_2$. So $\psi + \varphi$ is an angle of $\mathbf{w}$ against $\mathbf{e}_1$. By @eq:lgb-frame-derivative the two algebraic values are $(\psi + \varphi)' + au' + bv'$ and $\psi' + au' + bv'$, and their difference is $\varphi'$.
:::

::: lean thm:lgb-angle-derivative
:::

If $\mathbf{v}$ is parallel, the theorem says that $[D\mathbf{w}/dt]$ is the rate at which $\mathbf{w}$ turns against a parallel field. Take for $\mathbf{w}$ the unit tangent $\boldsymbol{\alpha}'$ of a curve with arc length $s$, and let $\varphi$ be an angle of $\boldsymbol{\alpha}'$ against $\mathbf{e}_1$. Then @eq:lgb-frame-derivative gives
$$ \kappa_g = \frac{d\varphi}{ds} + a\frac{du}{ds} + b\frac{dv}{ds} . $$ {#eq:lgb-kappa-g}
In the plane chart $\mathbf{x}(u, v) = (u, v, 0)$ the frame is constant, $a = b = 0$, and @eq:lgb-kappa-g is @prop:gpc-angle-derivative: the geodesic curvature of a plane curve is its signed curvature. For a parallel field $\mathbf{w}$ the same lemma gives
$$ \psi' = -(a u' + b v') . $$ {#eq:lgb-parallel}

::: example ex:lgb-latitude (Latitudes of the sphere)
Let $\mathbf{x}(u, v) = (\cos v\cos u, \ \cos v\sin u, \ \sin v)$ be the unit sphere in longitude $u$ and latitude $v$, with $-\pi/2 < v < \pi/2$. Its chart normal is $\mathbf{x}$, the outward normal, and $E = \cos^2 v$, $F = 0$, $G = 1$. By @eq:lgb-ab, $a = \sin v$ and $b = 0$. The frame vector $\mathbf{e}_1$ points east and $\mathbf{e}_2$ points north.

Run the latitude $v = v_0$ to the east with unit speed, so $u = s/\cos v_0$. Its tangent is $\mathbf{e}_1$, so $\varphi = 0$, and @eq:lgb-kappa-g gives $\kappa_g = \sin v_0/\cos v_0 = \tan v_0$. The equator is a geodesic, and the other latitudes turn toward the nearer pole. A parallel field along the latitude has $\psi' = -\sin v_0 \, u'$ by @eq:lgb-parallel. After one turn around the latitude, as $u$ goes from $0$ to $2\pi$, its angle against the east direction has changed by $-2\pi\sin v_0$. In the northern hemisphere a parallel field turns to the right against the east direction, and on the equator it does not turn.
:::

Chapter 8 finds the same turn of a parallel field around a latitude from the cone that touches the sphere along it. In @sec:lgb-holonomy we see that $2\pi\sin v_0$ is $2\pi$ minus the area of the cap north of the latitude.

::: check chk:lgb-angles
1. Let $\mathbf{x}(r, \theta) = (r\cos\theta, \ r\sin\theta, \ 0)$ be the plane in polar coordinates, with $r > 0$. Find $\mathbf{e}_1$, $\mathbf{e}_2$, $a$ and $b$.
2. Use @eq:lgb-kappa-g with the chart of item 1 to find $\kappa_g$ of the circle $r = r_0$ run counterclockwise.
3. Show from @eq:lgb-algebraic that $[D(-\mathbf{w})/dt] = [D\mathbf{w}/dt]$.
:::
