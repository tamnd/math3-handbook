---
title: The first fundamental form
---

A surface inherits the inner product of $\mathbb{R}^3$ on each tangent plane. In a chart this inner product becomes a $2 \times 2$ matrix of functions, and all the measurements of this chapter come from it.

## The form and its coefficients

The tangent plane $T_{\mathbf{p}}S$ of @def:rsf-tangent-plane is a plane through $\mathbf{0}$ in $\mathbb{R}^3$, so the [[inner-product|inner product]] $\langle \mathbf{w}_1, \mathbf{w}_2 \rangle = \mathbf{w}_1 \cdot \mathbf{w}_2$ of $\mathbb{R}^3$ restricts to it.

::: definition def:ffm-first-fundamental-form (First fundamental form)
Let $S$ be a regular surface and $\mathbf{p} \in S$. The **first fundamental form** of $S$ at $\mathbf{p}$ is the [[quadratic-form|quadratic form]] $I_{\mathbf{p}}(\mathbf{w}) = \langle \mathbf{w}, \mathbf{w} \rangle = \lVert \mathbf{w} \rVert^2$ on $T_{\mathbf{p}}S$.
:::

::: lean def:ffm-first-fundamental-form
:::

The form $I_{\mathbf{p}}$ determines the inner product on $T_{\mathbf{p}}S$ by $2\langle \mathbf{w}_1, \mathbf{w}_2 \rangle = I_{\mathbf{p}}(\mathbf{w}_1 + \mathbf{w}_2) - I_{\mathbf{p}}(\mathbf{w}_1) - I_{\mathbf{p}}(\mathbf{w}_2)$. We call both of them the first fundamental form.

Let $\mathbf{x} \colon U \to S$ be a parametrization with $\mathbf{x}(u, v) = \mathbf{p}$. By @thm:rsf-tangent-plane each $\mathbf{w} \in T_{\mathbf{p}}S$ is $a\,\mathbf{x}_u + b\,\mathbf{x}_v$ for one pair $(a, b)$, and
$$ I_{\mathbf{p}}(a\,\mathbf{x}_u + b\,\mathbf{x}_v) = E a^2 + 2F ab + G b^2 , \qquad E = \langle \mathbf{x}_u, \mathbf{x}_u \rangle , \quad F = \langle \mathbf{x}_u, \mathbf{x}_v \rangle , \quad G = \langle \mathbf{x}_v, \mathbf{x}_v \rangle . $$ {#eq:ffm-efg}
The three smooth functions $E$, $F$, $G$ on $U$ are the **coefficients of the first fundamental form** in the chart $\mathbf{x}$. In matrix form,
$$ I_{\mathbf{p}}(\mathbf{w}) = \begin{pmatrix} a & b \end{pmatrix} M \begin{pmatrix} a \\ b \end{pmatrix} , \qquad M = \begin{pmatrix} E & F \\ F & G \end{pmatrix} = J^{\mathsf{T}} J , $$ {#eq:ffm-matrix}
where $J$ is the $3 \times 2$ matrix with the columns $\mathbf{x}_u$ and $\mathbf{x}_v$. The columns are independent, so $M$ is [[positive-definite|positive definite]]. Its determinant is
$$ EG - F^2 = \lVert \mathbf{x}_u \rVert^2 \lVert \mathbf{x}_v \rVert^2 - \langle \mathbf{x}_u, \mathbf{x}_v \rangle^2 = \lVert \mathbf{x}_u \times \mathbf{x}_v \rVert^2 > 0 . $$ {#eq:ffm-gram}
The middle equality is the identity of Lagrange for the [[cross-product|cross product]]. @exr:ffm-lean checks it in Lean. Classical books write the form as $ds^2 = E\,du^2 + 2F\,du\,dv + G\,dv^2$, the square of the length of a small step $(du, dv)$ in the parameters.

## First examples

::: example ex:ffm-plane (The plane and the cylinder)
1. The chart $\mathbf{x}(u, v) = \mathbf{p}_0 + u\,\mathbf{e}_1 + v\,\mathbf{e}_2$ of a plane, with $\mathbf{e}_1$, $\mathbf{e}_2$ orthonormal, has $E = 1$, $F = 0$, $G = 1$.
2. The plane in [[polar-coordinates|polar coordinates]], $\mathbf{x}(r, \theta) = (r\cos\theta, r\sin\theta, 0)$ with $r > 0$, has $\mathbf{x}_r = (\cos\theta, \sin\theta, 0)$ and $\mathbf{x}_\theta = (-r\sin\theta, r\cos\theta, 0)$. So $E = 1$, $F = 0$ and $G = r^2$.
3. The cylinder $\mathbf{x}(u, v) = (\cos u, \sin u, v)$ has $\mathbf{x}_u = (-\sin u, \cos u, 0)$ and $\mathbf{x}_v = (0, 0, 1)$. So $E = 1$, $F = 0$, $G = 1$, the same as for the plane.
:::

The same surface has different coefficients in different charts, as the plane shows. Two different surfaces can have the same coefficients, as the plane and the cylinder show. @sec:ffm-isometries explains the second fact.

::: example ex:ffm-sphere (The sphere)
The chart @eq:rsf-spherical by longitude $\theta$ and latitude $\varphi$ has $\mathbf{x}_\theta = (-\cos\varphi\sin\theta, \cos\varphi\cos\theta, 0)$ and $\mathbf{x}_\varphi = (-\sin\varphi\cos\theta, -\sin\varphi\sin\theta, \cos\varphi)$. So
$$ E = \cos^2\varphi , \qquad F = 0 , \qquad G = 1 . $$ {#eq:ffm-sphere}
A step $d\varphi$ along a meridian has the length $d\varphi$, and a step $d\theta$ along a parallel has the length $\cos\varphi\,d\theta$, since the parallel is a circle of radius $\cos\varphi$. The stereographic chart @eq:rsf-stereo-inverse has $E = G = 4/(1 + u^2 + v^2)^2$ and $F = 0$ by @eq:rsf-stereo-metric.
:::

## Surfaces of revolution, the helicoid and the catenoid

::: proposition prop:ffm-revolution (Surfaces of revolution)
The chart @eq:rsf-revolution of a surface of revolution with the profile curve $(f(v), g(v))$ has
$$ E = f^2 , \qquad F = 0 , \qquad G = f'^2 + g'^2 . $$
If the profile curve has unit speed, then $G = 1$.
:::

::: proof
We have $\mathbf{x}_u = (-f\sin u, f\cos u, 0)$ and $\mathbf{x}_v = (f'\cos u, f'\sin u, g')$. So $E = f^2$, $F = -ff'\sin u\cos u + ff'\sin u\cos u = 0$ and $G = f'^2 + g'^2$.
:::

::: lean prop:ffm-revolution
:::

The sphere is the case $f = \cos v$, $g = \sin v$, and the [[torus|torus]] with $f = A + R\cos v$ and $g = R\sin v$ has $E = (A + R\cos v)^2$, $F = 0$ and $G = R^2$.

::: example ex:ffm-catenoid (The catenoid and the helicoid)
The catenoid $\mathbf{x}(u, v) = (\cosh v\cos u, \cosh v\sin u, v)$ is the surface of revolution with $f = \cosh v$ and $g = v$. By @prop:ffm-revolution it has $E = \cosh^2 v$, $F = 0$ and $G = \sinh^2 v + 1 = \cosh^2 v$.

The helicoid of @ex:rsf-ruled with $c = 1$ and the parameter $\sinh v$ in place of $v$ is $\mathbf{y}(u, v) = (\sinh v\cos u, \sinh v\sin u, u)$. It has
$$ \mathbf{y}_u = (-\sinh v\sin u, \ \sinh v\cos u, \ 1) , \qquad \mathbf{y}_v = (\cosh v\cos u, \ \cosh v\sin u, \ 0) . $$
So $E = \sinh^2 v + 1 = \cosh^2 v$, $F = 0$ and $G = \cosh^2 v$. The two charts have the same coefficients.
:::

## Change of chart

Let $\bar{\mathbf{x}} = \mathbf{x} \circ \boldsymbol{\phi}$ be a second chart, where $\boldsymbol{\phi}(\bar u, \bar v) = (u, v)$ is the change of parameters of @thm:rsf-change-of-parameters with the [[jacobian-matrix|Jacobian matrix]] $D\boldsymbol{\phi}$. The chain rule gives $\bar J = J\,D\boldsymbol{\phi}$ for the matrices of partial derivatives, so by @eq:ffm-matrix
$$ \bar M = (D\boldsymbol{\phi})^{\mathsf{T}} M \, D\boldsymbol{\phi} , \qquad \bar E \bar G - \bar F^2 = (EG - F^2) \, (\det D\boldsymbol{\phi})^2 . $$ {#eq:ffm-change}
For the plane, $\boldsymbol{\phi}(r, \theta) = (r\cos\theta, r\sin\theta)$ takes the identity matrix $M$ to the matrix with the diagonal $1, r^2$ of @ex:ffm-plane. The second formula of @eq:ffm-change is the reason why areas do not depend on the chart (@sec:ffm-area).

::: check chk:ffm-definition
1. Find $E$, $F$, $G$ for the graph chart $\mathbf{x}(u, v) = (u, v, h(u, v))$.
2. The cone $\mathbf{x}(r, \theta) = (r\cos\theta, r\sin\theta, r)$, $r > 0$, is a surface of revolution. Find its coefficients.
:::
