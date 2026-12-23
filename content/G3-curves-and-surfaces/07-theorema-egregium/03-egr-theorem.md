---
title: The Theorema Egregium
---

The Gauss equation of @sec:egr-compatibility gives the Gauss curvature through the Christoffel symbols, and these come from the first fundamental form. This section states the result, proves it a second time with a formula that Brioschi published, and specializes the formula to orthogonal and to isothermal coordinates.

## The theorem

::: theorem thm:egr-theorema-egregium (Theorema Egregium)
The Gauss curvature of a regular surface depends only on its first fundamental form. In a chart, $K$ is a function of $E$, $F$, $G$ and of their first and second derivatives. If $\boldsymbol{\varphi} \colon V \to \bar S$ is a local isometry of an open set $V \subseteq S$, then
$$ \bar K(\boldsymbol{\varphi}(\mathbf{p})) = K(\mathbf{p}) \quad\text{for all } \mathbf{p} \in V . $$ {#eq:egr-keeps-k}
:::

::: proof
By @eq:egr-gauss, $K = -\frac1E\big( (\Gamma^2_{12})_u - (\Gamma^2_{11})_v + \Gamma^1_{12}\Gamma^2_{11} + \Gamma^2_{12}\Gamma^2_{12} - \Gamma^1_{11}\Gamma^2_{12} - \Gamma^2_{11}\Gamma^2_{22} \big)$. By @prop:egr-christoffel-formulas, the symbols are functions of $E$, $F$, $G$ and their first derivatives, so $K$ is a function of $E$, $F$, $G$ and their derivatives up to order two. Now let $\mathbf{p} \in V$. As we saw after @def:ffm-local-isometry, $\boldsymbol{\varphi}$ is a diffeomorphism of an open neighbourhood $V_0 \subseteq V$ of $\mathbf{p}$ onto an open set of $\bar S$. Take a chart $\mathbf{x} \colon U \to V_0$ at $\mathbf{p}$. Then $\bar{\mathbf{x}} = \boldsymbol{\varphi} \circ \mathbf{x}$ is a chart of $\bar S$, and by @thm:ffm-isometry-criterion it has the same $E$, $F$, $G$ as $\mathbf{x}$. So the formula gives the same value at $\mathbf{x}^{-1}(\mathbf{p})$ for both charts, and $\bar K(\boldsymbol{\varphi}(\mathbf{p})) = K(\mathbf{p})$.
:::

This is the **Theorema Egregium**. So $K$ is a property of the surface as its inhabitants see it. They can measure lengths of curves on the surface, and from these $E$, $F$, $G$ in any chart, and then $K$. The principal curvatures are not such properties: the plane and the cylinder are locally isometric (@sec:ffm-isometries), but the plane has $k_1 = k_2 = 0$ and the cylinder has $k_2 = -1/r$. Only their product is fixed. @fig:egr-helicoid-catenoid shows the family of @prop:ffm-helicoid-catenoid. All its surfaces are locally isometric, and $K$ has the same value at corresponding points.

::: figure fig:egr-helicoid-catenoid {fig=g3-egr-helicoid-catenoid width=1.0}
The surfaces $\mathbf{x}_t$ of @eq:ffm-family for $t = 0$ (the catenoid), $t = \pi/4$ and $t = \pi/2$ (the helicoid), over $0 \le u \le 2\pi$ and $-1.2 \le v \le 1.2$. The colour shows $K = -1/\cosh^4 v$, the same on all three. The principal curvatures $\pm 1/\cosh^2 v$ are also the same, but their directions turn as $t$ grows.
:::

## Brioschi's formula

The proof through the Gauss equation needs the Christoffel symbols. Brioschi wrote $K$ with $E$, $F$, $G$ in one formula, and the proof of his formula is a second proof of the theorem.

::: theorem thm:egr-brioschi (Brioschi's formula)
In a chart with $D = EG - F^2$,
$$ K = \frac{1}{D^2} \left( \begin{vmatrix} -\frac12 E_{vv} + F_{uv} - \frac12 G_{uu} & \frac12 E_u & F_u - \frac12 E_v \\ F_v - \frac12 G_u & E & F \\ \frac12 G_v & F & G \end{vmatrix} - \begin{vmatrix} 0 & \frac12 E_v & \frac12 G_u \\ \frac12 E_v & E & F \\ \frac12 G_u & F & G \end{vmatrix} \right) . $$ {#eq:egr-brioschi}
:::

::: proof
Write $[\mathbf{a}, \mathbf{b}, \mathbf{c}]$ for the determinant with the rows $\mathbf{a}$, $\mathbf{b}$, $\mathbf{c}$, which is $\langle \mathbf{a}, \mathbf{b} \times \mathbf{c} \rangle$. The chart normal is $\mathbf{N} = \mathbf{x}_u \times \mathbf{x}_v / \sqrt{D}$, since $\lvert \mathbf{x}_u \times \mathbf{x}_v \rvert^2 = EG - F^2$. So @eq:gmap-efg gives $e = [\mathbf{x}_{uu}, \mathbf{x}_u, \mathbf{x}_v]/\sqrt{D}$, and the same for $f$ and $g$. By @eq:gcv-formulas,
$$ K = \frac{eg - f^2}{D} = \frac{[\mathbf{x}_{uu}, \mathbf{x}_u, \mathbf{x}_v]\,[\mathbf{x}_{vv}, \mathbf{x}_u, \mathbf{x}_v] - [\mathbf{x}_{uv}, \mathbf{x}_u, \mathbf{x}_v]^2}{D^2} . $$
For two matrices $P$ and $Q$, $\det P \det Q = \det(PQ^{\mathsf T})$, and $PQ^{\mathsf T}$ is the matrix of the inner products of the rows of $P$ with the rows of $Q$. With @eq:egr-second-products and the four products before it, this gives
$$ \begin{gathered} [\mathbf{x}_{uu}, \mathbf{x}_u, \mathbf{x}_v]\,[\mathbf{x}_{vv}, \mathbf{x}_u, \mathbf{x}_v] = \begin{vmatrix} \langle \mathbf{x}_{uu}, \mathbf{x}_{vv} \rangle & \frac12 E_u & F_u - \frac12 E_v \\ F_v - \frac12 G_u & E & F \\ \frac12 G_v & F & G \end{vmatrix} , \\[6pt] [\mathbf{x}_{uv}, \mathbf{x}_u, \mathbf{x}_v]^2 = \begin{vmatrix} \lvert \mathbf{x}_{uv} \rvert^2 & \frac12 E_v & \frac12 G_u \\ \frac12 E_v & E & F \\ \frac12 G_u & F & G \end{vmatrix} . \end{gathered} $$
The two determinants are linear in their top left entry, and in both the cofactor of this entry is $EG - F^2$. So their difference does not change when we subtract $\lvert \mathbf{x}_{uv} \rvert^2$ from both top left entries. The first entry becomes $\langle \mathbf{x}_{uu}, \mathbf{x}_{vv} \rangle - \lvert \mathbf{x}_{uv} \rvert^2$, and the second becomes $0$. It remains to show that
$$ \langle \mathbf{x}_{uu}, \mathbf{x}_{vv} \rangle - \lvert \mathbf{x}_{uv} \rvert^2 = -\tfrac12 E_{vv} + F_{uv} - \tfrac12 G_{uu} . $$
The derivative of $\langle \mathbf{x}_{uu}, \mathbf{x}_v \rangle = F_u - \frac12 E_v$ in $v$ is $\langle \mathbf{x}_{uuv}, \mathbf{x}_v \rangle + \langle \mathbf{x}_{uu}, \mathbf{x}_{vv} \rangle = F_{uv} - \frac12 E_{vv}$. The derivative of $\langle \mathbf{x}_{uv}, \mathbf{x}_v \rangle = \frac12 G_u$ in $u$ is $\langle \mathbf{x}_{uvu}, \mathbf{x}_v \rangle + \lvert \mathbf{x}_{uv} \rvert^2 = \frac12 G_{uu}$. Since $\mathbf{x}_{uuv} = \mathbf{x}_{uvu}$ by @thm:schwarz, the difference of the two equations is the claim.
:::

The result is **Brioschi's formula**. It is long, but it needs nothing but $E$, $F$, $G$, their first and second derivatives and the rules for a $3 \times 3$ [[determinant|determinant]]. In orthogonal coordinates it becomes much shorter.

::: theorem thm:egr-orthogonal (K in orthogonal coordinates)
If $F = 0$, then
$$ K = -\frac{1}{2\sqrt{EG}} \left[ \left( \frac{E_v}{\sqrt{EG}} \right)_v + \left( \frac{G_u}{\sqrt{EG}} \right)_u \right] . $$ {#eq:egr-orthogonal}
:::

::: proof
With $F = 0$ the expansion of the two determinants of @eq:egr-brioschi along their first rows gives
$$ \det{}_1 - \det{}_2 = -\tfrac12 (E_{vv} + G_{uu})\,EG + \tfrac14 \big( E_uG_uG + E_vG_vE + E_v^2G + G_u^2E \big) . $$
We divide by $D^2 = E^2G^2$:
$$ K = -\frac{1}{2EG} \left[ E_{vv} + G_{uu} - \frac{E_v^2}{2E} - \frac{E_vG_v}{2G} - \frac{E_uG_u}{2E} - \frac{G_u^2}{2G} \right] . $$
On the other side, let $W = \sqrt{EG}$. Then $W_v/W = \frac12(E_v/E + G_v/G)$, so $(E_v/W)_v = \frac1W\big(E_{vv} - \frac{E_v^2}{2E} - \frac{E_vG_v}{2G}\big)$. In the same way $(G_u/W)_u = \frac1W\big(G_{uu} - \frac{E_uG_u}{2E} - \frac{G_u^2}{2G}\big)$. Their sum times $-1/(2W)$ is the bracket above times $-1/(2EG)$.
:::

::: lean thm:egr-orthogonal
:::

::: theorem thm:egr-isothermal (K in isothermal coordinates)
If $E = G = \lambda$ and $F = 0$, then
$$ K = -\frac{\Delta (\log\lambda)}{2\lambda} , \qquad \Delta = \frac{\partial^2}{\partial u^2} + \frac{\partial^2}{\partial v^2} . $$ {#eq:egr-isothermal}
:::

::: proof
Here $\sqrt{EG} = \lambda$, $E_v/\lambda = (\log\lambda)_v$ and $G_u/\lambda = (\log\lambda)_u$. So @eq:egr-orthogonal is $K = -\frac{1}{2\lambda}\big( (\log\lambda)_{vv} + (\log\lambda)_{uu} \big)$.
:::

::: lean thm:egr-isothermal
:::

By @thm:ffm-isothermal-existence each point has a chart with isothermal coordinates, so the [[laplacian|Laplacian]] formula applies on any surface. In particular, an isothermal chart has $K = 0$ exactly where $\log\lambda$ satisfies $\Delta(\log\lambda) = 0$, so the flat metrics among them come from the [[harmonic-function|harmonic functions]].

::: example ex:egr-sphere-stereo (The sphere in stereographic coordinates)
The stereographic chart has $E = G = \lambda = 4/(1 + r^2)^2$ with $r^2 = u^2 + v^2$, and $F = 0$. So $\log\lambda = \log 4 - 2\log(1 + r^2)$. For a function $h$ of $r$ only, $\Delta h = \frac1r (r h')'$, and
$$ \Delta \log(1 + r^2) = \frac1r \left( \frac{2r^2}{1 + r^2} \right)' = \frac1r \cdot \frac{4r}{(1 + r^2)^2} = \frac{4}{(1 + r^2)^2} . $$
So $\Delta(\log\lambda) = -8/(1 + r^2)^2$, and @eq:egr-isothermal gives $K = \frac{8}{(1 + r^2)^2} \cdot \frac{(1 + r^2)^2}{8} = 1$.
:::

## Curvature by computer

Brioschi's formula gives an algorithm that needs only the metric. It needs the second derivatives $E_{vv}$, $F_{uv}$ and $G_{uu}$, and these come from second differences.

::: algorithm alg:egr-brioschi (Gauss curvature from a metric)
Input: functions $E$, $F$, $G$ on $U$, a point $(u, v)$ and a step $h$.

1. Evaluate $E$, $F$, $G$ at the nine points $(u + ih, v + jh)$ with $i, j \in \{ -1, 0, 1 \}$.
2. Compute the first derivatives by central differences, and $E_{vv}$, $G_{uu}$ and $F_{uv}$ by the second differences $(a_{+} - 2a_0 + a_{-})/h^2$ and $(a_{++} - a_{+-} - a_{-+} + a_{--})/(4h^2)$.
3. Return the value of @eq:egr-brioschi.
:::

::: lean alg:egr-brioschi
:::

```go file=examples/G3/surface/intrinsic.go region=brioschi
// BrioschiK returns the Gauss curvature at (u, v) from E, F, G and their first and second derivatives, by
// Brioschi's formula. The derivatives are central differences with the step h, so the error is of order h^2
// plus the rounding error of the second differences, of order eps/h^2.
func BrioschiK(m Metric, u, v, h float64) float64 {
    s := sample(m, u, v, h)
    E, F, G := s[1][1][0], s[1][1][1], s[1][1][2]
    Eu, Fu, Gu := s.du(0, h), s.du(1, h), s.du(2, h)
    Ev, Fv, Gv := s.dv(0, h), s.dv(1, h), s.dv(2, h)
    Evv := (s[1][2][0] - 2*E + s[1][0][0]) / (h * h)
    Guu := (s[2][1][2] - 2*G + s[0][1][2]) / (h * h)
    Fuv := (s[2][2][1] - s[2][0][1] - s[0][2][1] + s[0][0][1]) / (4 * h * h)
    a := det3([3][3]float64{
        {-Evv/2 + Fuv - Guu/2, Eu / 2, Fu - Ev/2},
        {Fv - Gu/2, E, F},
        {Gv / 2, F, G},
    })
    b := det3([3][3]float64{
        {0, Ev / 2, Gu / 2},
        {Ev / 2, E, F},
        {Gu / 2, F, G},
    })
    d := E*G - F*F
    return (a - b) / (d * d)
}

func det3(m [3][3]float64) float64 {
    return m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1]) -
        m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0]) +
        m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0])
}
```

The choice of $h$ matters. The second differences have an error of order $h^2$ from the Taylor series. They also divide a rounding error of order $\varepsilon \approx 10^{-16}$ by $h^2$. The table gives the error of `BrioschiK` for the torus metric $E = (2 + 0.8\cos v)^2$, $F = 0$, $G = 0.64$ at $(0.3, 2.0)$.

| $h$ | $10^{-1}$ | $10^{-2}$ | $10^{-3}$ | $10^{-4}$ | $10^{-5}$ | $10^{-6}$ |
|---|---|---|---|---|---|---|
| error | $7.0 \cdot 10^{-4}$ | $7.0 \cdot 10^{-6}$ | $7.0 \cdot 10^{-8}$ | $6.9 \cdot 10^{-9}$ | $8.2 \cdot 10^{-7}$ | $2.1 \cdot 10^{-4}$ |

The error falls by $100$ for each factor $10$ in $h$ down to $h = 10^{-3}$, and it grows like $\varepsilon/h^2$ below $10^{-4}$. The best step is near $\varepsilon^{1/4} \approx 10^{-4}$. The tests of the package compute $K$ in this way for the half plane with $E = G = 1/v^2$, the polar plane, the sphere and a saddle. They also take the induced metric of the sphere, a torus, the catenoid, the helicoid and an ellipsoid, and compare with @alg:gcv-curvatures. All agree to $10^{-4}$.

::: check chk:egr-theorem
1. Use @eq:egr-orthogonal to find $K$ for $E = 1$, $F = 0$, $G = r^2$.
2. A chart has $E = G = e^{2\mu(u, v)}$ and $F = 0$. Write $K$ with $\mu$. For which $\mu$ is $K = 0$?
:::
