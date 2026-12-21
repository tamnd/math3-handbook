---
title: Area
---

N2 defined the [[surface-area|surface area]] of a patch as the integral of $\lVert \mathbf{x}_u \times \mathbf{x}_v \rVert$ (@def:surface-area). By @eq:ffm-gram this integrand is $\sqrt{EG - F^2}$. So the area of a region on a surface is a function of the first fundamental form, and it does not depend on the chart.

## The area of a region

A small rectangle $[u, u + \Delta u] \times [v, v + \Delta v]$ of parameters goes to a piece of $S$ close to the parallelogram on $\Delta u\,\mathbf{x}_u$ and $\Delta v\,\mathbf{x}_v$, as in @fig:ffm-area. Its area is $\lVert \mathbf{x}_u \times \mathbf{x}_v \rVert \, \Delta u \, \Delta v = \sqrt{EG - F^2}\,\Delta u\,\Delta v$.

::: figure fig:ffm-area {fig=g3-ffm-area width=0.8}
A region $R$ on a torus, the image of a rectangle $Q$ of parameters. A small cell of $Q$ goes to a piece of $R$ close to the parallelogram on $\Delta u\,\mathbf{x}_u$ and $\Delta v\,\mathbf{x}_v$.
:::

::: definition def:ffm-area (Area of a region)
Let $\mathbf{x} \colon U \to S$ be a chart, and let $Q \subseteq U$ be a closed and bounded region on which double integrals are defined. The area of $R = \mathbf{x}(Q)$ is
$$ A(R) = \iint_Q \sqrt{EG - F^2} \, du \, dv . $$ {#eq:ffm-area}
:::

::: lean def:ffm-area
:::

::: theorem thm:ffm-area-invariant (Area does not depend on the chart)
Let $\bar{\mathbf{x}} \colon \bar U \to S$ be a second chart and $\bar Q \subseteq \bar U$ a region with $\bar{\mathbf{x}}(\bar Q) = R$. Then @eq:ffm-area gives the same number for $\bar{\mathbf{x}}$ and $\bar Q$ as for $\mathbf{x}$ and $Q$.
:::

::: proof
The change of parameters $\boldsymbol{\phi} = \mathbf{x}^{-1} \circ \bar{\mathbf{x}}$ is a diffeomorphism of an open set that contains $\bar Q$ onto an open set that contains $Q$, by @thm:rsf-change-of-parameters, and $\boldsymbol{\phi}(\bar Q) = Q$. By @eq:ffm-change,
$$ \sqrt{\bar E \bar G - \bar F^2} = \big( \sqrt{EG - F^2} \circ \boldsymbol{\phi} \big) \, \lvert \det D\boldsymbol{\phi} \rvert . $$
The change of variables theorem (@thm:change-of-variables) turns the integral of the right side over $\bar Q$ into the integral of $\sqrt{EG - F^2}$ over $Q$.
:::

This is @thm:surface-area-reparametrization of N2 in the language of this chapter. A region that is not inside one chart is cut into pieces that are, and whose common edges are curves. The edges have area $0$, so the sum of the areas of the pieces does not depend on the cut.

::: example ex:ffm-torus-area (The torus and the catenoid)
1. The torus of @prop:ffm-revolution has $EG - F^2 = R^2 (A + R\cos v)^2$. A chart covers it up to two circles, which have area $0$. So its area is $\int_0^{2\pi}\!\int_0^{2\pi} R(A + R\cos v)\,du\,dv = 4\pi^2 AR$.
2. The piece $\lvert v \rvert \le c$ of the catenoid of @ex:ffm-catenoid has $\sqrt{EG - F^2} = \cosh^2 v$. Since $\cosh^2 v = (1 + \cosh 2v)/2$, its area is
$$ 2\pi \int_{-c}^{c} \cosh^2 v \, dv = 2\pi \big( c + \sinh c \cosh c \big) . $$
The piece $0 \le u \le 2\pi$, $\lvert v \rvert \le c$ of the helicoid $\mathbf{y}$ has the same coefficients, so it has the same area.
:::

::: example ex:ffm-cap (A spherical cap)
The cap of the unit sphere above the latitude $\varphi_0$ is, up to a half meridian of area $0$, the image of $[0, 2\pi] \times [\varphi_0, \pi/2]$ in the chart @eq:rsf-spherical. By @eq:ffm-sphere, $\sqrt{EG - F^2} = \cos\varphi$, and
$$ A = \int_0^{2\pi} \!\! \int_{\varphi_0}^{\pi/2} \cos\varphi \, d\varphi \, d\theta = 2\pi \, (1 - \sin\varphi_0) . $$
The cap has the height $h = 1 - \sin\varphi_0$, so its area is $2\pi h$. N2 met this rule of Archimedes, and @thm:ffm-archimedes explains it.
:::

## Area by computer

The midpoint rule applied to @eq:ffm-area gives a second way to compute areas, beside the mesh of @alg:rsf-mesh.

```go file=examples/G3/surface/form.go region=area
// Area returns the area of x on [u0, u1] x [v0, v1] by the midpoint rule on an nu x nv grid, with the integrand
// sqrt(EG - F^2).
func Area(x Patch, u0, u1, v0, v1 float64, nu, nv int, h float64) float64 {
    du, dv := (u1-u0)/float64(nu), (v1-v0)/float64(nv)
    sum := 0.0
    for i := 0; i < nu; i++ {
        for j := 0; j < nv; j++ {
            e, f, g := FirstForm(x, u0+(float64(i)+0.5)*du, v0+(float64(j)+0.5)*dv, h)
            sum += math.Sqrt(math.Max(e*g-f*f, 0))
        }
    }
    return sum * du * dv
}
```

On the sphere with $2n \times n$ cells the midpoint rule gives $4\pi + 8.27 \cdot 10^{-3}$ for $n = 25$ and $4\pi + 1.29 \cdot 10^{-4}$ for $n = 200$. The error is close to $\pi^3/(6n^2)$, about a fifth of the error of the mesh and of the other sign (@exr:ffm-mesh-area). On the torus the integrand is a trigonometric polynomial in $v$, and a $60 \times 30$ grid gives $4\pi^2 AR$ to $10^{-7}$.

::: check chk:ffm-area
1. Find the area of the part $0 < u < 1$, $0 < v < 1$ of the graph chart $\mathbf{x}(u, v) = (u, v, uv)$ as an integral, and say why it is more than $1$.
2. What fraction of the unit sphere lies between the latitudes $-30^\circ$ and $30^\circ$?
:::
