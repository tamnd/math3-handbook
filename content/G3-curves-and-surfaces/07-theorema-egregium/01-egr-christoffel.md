---
title: The frame of a chart and the Christoffel symbols
---

A curve in space has the Frenet frame, and the Frenet equations of Chapter 1 give the derivative of the frame in the frame itself. A chart of a surface has a frame too. At each point of a chart $\mathbf{x}$, the vectors $\mathbf{x}_u$, $\mathbf{x}_v$ and the chart normal $\mathbf{N}$ are a basis of $\mathbb{R}^3$. We write the derivatives of these three vectors in this basis. In this chapter all charts are smooth, so that we can take derivatives of any order and change their order by @thm:schwarz.

## The derivatives of the frame

The derivatives of $\mathbf{N}$ are tangent, since $\langle \mathbf{N}, \mathbf{N} \rangle = 1$, and @eq:gmap-weingarten gives them in the basis $\mathbf{x}_u$, $\mathbf{x}_v$. The derivatives of $\mathbf{x}_u$ and $\mathbf{x}_v$ are the second derivatives $\mathbf{x}_{uu}$, $\mathbf{x}_{uv} = \mathbf{x}_{vu}$ and $\mathbf{x}_{vv}$. They have a normal part and a tangent part. The normal parts are $e$, $f$, $g$ by @eq:gmap-efg, since $\langle \mathbf{N}, \mathbf{x}_u \rangle = \langle \mathbf{N}, \mathbf{x}_v \rangle = 0$. We give names to the coefficients of the tangent parts.

::: definition def:egr-christoffel (Christoffel symbols)
Let $\mathbf{x} \colon U \to S$ be a chart with the chart normal $\mathbf{N}$. The **Christoffel symbols** of $\mathbf{x}$ are the six functions $\Gamma^k_{ij}$ on $U$, with $k = 1, 2$ and $ij = 11, 12, 22$, for which
$$ \begin{aligned} \mathbf{x}_{uu} &= \Gamma^1_{11}\,\mathbf{x}_u + \Gamma^2_{11}\,\mathbf{x}_v + e\,\mathbf{N} , \\ \mathbf{x}_{uv} &= \Gamma^1_{12}\,\mathbf{x}_u + \Gamma^2_{12}\,\mathbf{x}_v + f\,\mathbf{N} , \\ \mathbf{x}_{vv} &= \Gamma^1_{22}\,\mathbf{x}_u + \Gamma^2_{22}\,\mathbf{x}_v + g\,\mathbf{N} . \end{aligned} $$ {#eq:egr-frame}
We also write $\Gamma^k_{21} = \Gamma^k_{12}$, since $\mathbf{x}_{vu} = \mathbf{x}_{uv}$.
:::

::: lean def:egr-christoffel
:::

The index $1$ stands for $u$ and the index $2$ for $v$. So $\Gamma^k_{ij}$ is the coefficient of the $k$-th basis vector in the derivative of the $i$-th basis vector in the $j$-th direction. Together, @eq:egr-frame and @eq:gmap-weingarten give the derivatives of the whole frame. They are the [Gauss-Weingarten equations]{.idx}, and they play the part of the Frenet equations. @fig:egr-frame shows the frame along a coordinate curve.

::: figure fig:egr-frame {fig=g3-egr-frame width=1.0}
The frame $\mathbf{x}_u$ (blue), $\mathbf{x}_v$ (orange) and $\mathbf{N}$ (green) of the torus chart at five points of the coordinate curve $v = 0.6$ (left). The frame turns and its vectors change length along the curve. Right: the three components of $\mathbf{x}_{uu}$ in the frame, $\Gamma^1_{11} = 0$, $\Gamma^2_{11} = (A + R\cos v)\sin v/R$ and $e$, as functions of $v$, for $A = 2$ and $R = 0.8$. They do not depend on $u$, since the torus is a surface of revolution, so they are constant along the curve on the left. The dots mark $v = 0.6$.
:::

## The symbols from the first fundamental form

The Gauss-Weingarten equations look like extrinsic data. The coefficients $e$, $f$, $g$ and $a_{ij}$ depend on the normal. The Christoffel symbols do not: they are fixed by $E$, $F$, $G$ and their first derivatives.

::: proposition prop:egr-christoffel-formulas (The Christoffel symbols from E, F, G)
The Christoffel symbols of a chart are the solutions of the three linear systems
$$ \begin{aligned} E\,\Gamma^1_{11} + F\,\Gamma^2_{11} &= \tfrac12 E_u , & F\,\Gamma^1_{11} + G\,\Gamma^2_{11} &= F_u - \tfrac12 E_v , \\ E\,\Gamma^1_{12} + F\,\Gamma^2_{12} &= \tfrac12 E_v , & F\,\Gamma^1_{12} + G\,\Gamma^2_{12} &= \tfrac12 G_u , \\ E\,\Gamma^1_{22} + F\,\Gamma^2_{22} &= F_v - \tfrac12 G_u , & F\,\Gamma^1_{22} + G\,\Gamma^2_{22} &= \tfrac12 G_v . \end{aligned} $$ {#eq:egr-christoffel-systems}
Each system has the matrix $M$ of @eq:ffm-matrix, so it has exactly one solution. If $F = 0$, then
$$ \Gamma^1_{11} = \frac{E_u}{2E} , \quad \Gamma^2_{11} = -\frac{E_v}{2G} , \quad \Gamma^1_{12} = \frac{E_v}{2E} , \quad \Gamma^2_{12} = \frac{G_u}{2G} , \quad \Gamma^1_{22} = -\frac{G_u}{2E} , \quad \Gamma^2_{22} = \frac{G_v}{2G} . $$ {#eq:egr-christoffel-orthogonal}
:::

::: proof
Take the inner product of each line of @eq:egr-frame with $\mathbf{x}_u$ and with $\mathbf{x}_v$. The normal term drops out, and the left sides of @eq:egr-christoffel-systems remain. For the right sides we need the six products of the second derivatives with $\mathbf{x}_u$ and $\mathbf{x}_v$. The derivatives of $E = \langle \mathbf{x}_u, \mathbf{x}_u \rangle$ and $G = \langle \mathbf{x}_v, \mathbf{x}_v \rangle$ give
$$ \langle \mathbf{x}_{uu}, \mathbf{x}_u \rangle = \tfrac12 E_u , \quad \langle \mathbf{x}_{uv}, \mathbf{x}_u \rangle = \tfrac12 E_v , \quad \langle \mathbf{x}_{uv}, \mathbf{x}_v \rangle = \tfrac12 G_u , \quad \langle \mathbf{x}_{vv}, \mathbf{x}_v \rangle = \tfrac12 G_v . $$
The derivatives of $F = \langle \mathbf{x}_u, \mathbf{x}_v \rangle$ give $F_u = \langle \mathbf{x}_{uu}, \mathbf{x}_v \rangle + \langle \mathbf{x}_u, \mathbf{x}_{uv} \rangle$ and $F_v = \langle \mathbf{x}_{uv}, \mathbf{x}_v \rangle + \langle \mathbf{x}_u, \mathbf{x}_{vv} \rangle$. So
$$ \langle \mathbf{x}_{uu}, \mathbf{x}_v \rangle = F_u - \tfrac12 E_v , \qquad \langle \mathbf{x}_{vv}, \mathbf{x}_u \rangle = F_v - \tfrac12 G_u . $$ {#eq:egr-second-products}
This gives @eq:egr-christoffel-systems. The determinant of each system is $EG - F^2 > 0$. When $F = 0$ each system splits into two equations with one unknown each, and their solutions are @eq:egr-christoffel-orthogonal.
:::

::: lean prop:egr-christoffel-formulas
:::

::: example ex:egr-polar (The plane in polar coordinates)
The chart $\mathbf{x}(r, \theta) = (r\cos\theta, r\sin\theta, 0)$ with $r > 0$ has $E = 1$, $F = 0$, $G = r^2$. By @eq:egr-christoffel-orthogonal the only symbols that are not zero are
$$ \Gamma^1_{22} = -r , \qquad \Gamma^2_{12} = \frac1r . $$
We can see this directly: $\mathbf{x}_{\theta\theta} = -(r\cos\theta, r\sin\theta, 0) = -r\,\mathbf{x}_r$ and $\mathbf{x}_{r\theta} = (-\sin\theta, \cos\theta, 0) = \frac1r\,\mathbf{x}_\theta$. So the Christoffel symbols of a flat surface need not be zero. They depend on the coordinates as well as on the surface.
:::

::: example ex:egr-revolution (Surfaces of revolution)
For the chart $\mathbf{x}(u, v) = (\varphi(v)\cos u, \varphi(v)\sin u, \psi(v))$ of @prop:gcv-revolution, $E = \varphi^2$, $F = 0$, $G = 1$. So $E_u = 0$ and $E_v = 2\varphi\varphi'$, and @eq:egr-christoffel-orthogonal gives
$$ \Gamma^1_{12} = \frac{\varphi'}{\varphi} , \qquad \Gamma^2_{11} = -\varphi\varphi' , $$
with the other four symbols zero. For the torus, $\varphi(v) = A + R\cos v$ is a function of the angle $v$ that is not arc length. Then $G = R^2$, and the second symbol is $-\varphi\varphi'/R^2$.
:::

A local isometry $\boldsymbol{\varphi}$ takes a chart $\mathbf{x}$ to a chart $\bar{\mathbf{x}} = \boldsymbol{\varphi} \circ \mathbf{x}$ with the same $E$, $F$, $G$ (@thm:ffm-isometry-criterion). By @prop:egr-christoffel-formulas, the two charts also have the same Christoffel symbols. A bug that lives on the surface and can only measure lengths can compute them. Chapter 8 shows what they mean for the bug: they give the tangent part of the acceleration of a curve.

## Computing the symbols

The proposition gives an algorithm that needs only the three functions $E$, $F$, $G$. It does not need a map into space.

::: algorithm alg:egr-christoffel (Christoffel symbols from a metric)
Input: functions $E$, $F$, $G$ on $U$, a point $(u, v)$ and a step $h$.

1. Compute the six first derivatives of $E$, $F$, $G$ at $(u, v)$ by central differences with the step $h$.
2. For each $ij = 11, 12, 22$, form the right sides of @eq:egr-christoffel-systems and solve the system with the matrix $M$ by Cramer's rule.
3. Return the six symbols.
:::

::: lean alg:egr-christoffel
:::

```go file=examples/G3/surface/intrinsic.go region=christoffel
// Christoffel returns the symbols Gamma^k_ij at (u, v) as gam[k][i][j], where the index 0 stands for u and
// 1 for v. For each pair i, j it solves the two equations E Gamma^1 + F Gamma^2 = a, F Gamma^1 + G Gamma^2 = b,
// whose right sides a, b are the derivatives of E, F, G, found by central differences with the step h.
func Christoffel(m Metric, u, v, h float64) (gam [2][2][2]float64) {
    s := sample(m, u, v, h)
    E, F, G := s[1][1][0], s[1][1][1], s[1][1][2]
    Eu, Fu, Gu := s.du(0, h), s.du(1, h), s.du(2, h)
    Ev, Fv, Gv := s.dv(0, h), s.dv(1, h), s.dv(2, h)
    rhs := [2][2][2]float64{
        {{Eu / 2, Fu - Ev/2}, {Ev / 2, Gu / 2}},
        {{Ev / 2, Gu / 2}, {Fv - Gu/2, Gv / 2}},
    }
    det := E*G - F*F
    for i := 0; i < 2; i++ {
        for j := 0; j < 2; j++ {
            a, b := rhs[i][j][0], rhs[i][j][1]
            gam[0][i][j] = (G*a - F*b) / det
            gam[1][i][j] = (E*b - F*a) / det
        }
    }
    return gam
}
```

A `Metric` is a Go function that returns $E$, $F$, $G$ at a point. The function `Induced` turns a chart into the metric that @alg:ffm-coefficients computes. The tests check the polar plane of @ex:egr-polar to $10^{-7}$. On the torus they also check @eq:egr-frame: the vector $\mathbf{x}_{uu} - \Gamma^1_{11}\mathbf{x}_u - \Gamma^2_{11}\mathbf{x}_v$ is normal to the surface.

::: check chk:egr-christoffel
1. Find the Christoffel symbols of the chart $(u, v, 0)$ of the plane and of the chart $(\cos u, \sin u, v)$ of the cylinder.
2. A chart has $E = G = \lambda(u, v)$ and $F = 0$. Write its six Christoffel symbols with $\lambda$ and its derivatives.
:::
