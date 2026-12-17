---
title: The equations of Gauss and of Codazzi and Mainardi
---

The Frenet equations of a curve hold for any curvature and torsion, and @thm:scv-fundamental builds a curve from any two such functions. For surfaces this fails. The six functions $E$, $F$, $G$, $e$, $f$, $g$ cannot be chosen freely, because the third derivatives of $\mathbf{x}$ must not depend on the order of differentiation. This section turns this condition into three equations.

## Mixed derivatives of the frame

By @thm:schwarz, applied to each coordinate of $\mathbf{x}_u$ and of $\mathbf{x}_v$,
$$ (\mathbf{x}_{uu})_v = (\mathbf{x}_{uv})_u , \qquad (\mathbf{x}_{uv})_v = (\mathbf{x}_{vv})_u . $$ {#eq:egr-mixed}
We expand both sides with @eq:egr-frame and @eq:gmap-weingarten. For the first equation, the product rule gives
$$ (\mathbf{x}_{uu})_v = (\Gamma^1_{11})_v\,\mathbf{x}_u + \Gamma^1_{11}\,\mathbf{x}_{uv} + (\Gamma^2_{11})_v\,\mathbf{x}_v + \Gamma^2_{11}\,\mathbf{x}_{vv} + e_v\,\mathbf{N} + e\,\mathbf{N}_v , $$
$$ (\mathbf{x}_{uv})_u = (\Gamma^1_{12})_u\,\mathbf{x}_u + \Gamma^1_{12}\,\mathbf{x}_{uu} + (\Gamma^2_{12})_u\,\mathbf{x}_v + \Gamma^2_{12}\,\mathbf{x}_{uv} + f_u\,\mathbf{N} + f\,\mathbf{N}_u . $$
Now we write $\mathbf{x}_{uu}$, $\mathbf{x}_{uv}$, $\mathbf{x}_{vv}$ with @eq:egr-frame, and $\mathbf{N}_u = a_{11}\mathbf{x}_u + a_{21}\mathbf{x}_v$, $\mathbf{N}_v = a_{12}\mathbf{x}_u + a_{22}\mathbf{x}_v$. Then both sides are combinations of $\mathbf{x}_u$, $\mathbf{x}_v$, $\mathbf{N}$. These three vectors are a basis, so the coefficients on the two sides are equal. The coefficients of $\mathbf{x}_v$ and of $\mathbf{N}$ give the two theorems of this section.

## The Gauss equation

::: theorem thm:egr-gauss-equation (The Gauss equation)
The Christoffel symbols of a chart and the Gauss curvature satisfy
$$ (\Gamma^2_{12})_u - (\Gamma^2_{11})_v + \Gamma^1_{12}\Gamma^2_{11} + \Gamma^2_{12}\Gamma^2_{12} - \Gamma^1_{11}\Gamma^2_{12} - \Gamma^2_{11}\Gamma^2_{22} = -E\,K . $$ {#eq:egr-gauss}
:::

::: proof
In $(\mathbf{x}_{uu})_v$ the vector $\mathbf{x}_v$ comes from four terms: $(\Gamma^2_{11})_v\,\mathbf{x}_v$, the part $\Gamma^1_{11}\Gamma^2_{12}\,\mathbf{x}_v$ of $\Gamma^1_{11}\mathbf{x}_{uv}$, the part $\Gamma^2_{11}\Gamma^2_{22}\,\mathbf{x}_v$ of $\Gamma^2_{11}\mathbf{x}_{vv}$, and $e\,a_{22}\,\mathbf{x}_v$. In $(\mathbf{x}_{uv})_u$ it comes from $(\Gamma^2_{12})_u$, $\Gamma^1_{12}\Gamma^2_{11}$, $\Gamma^2_{12}\Gamma^2_{12}$ and $f a_{21}$. So @eq:egr-mixed gives
$$ (\Gamma^2_{12})_u - (\Gamma^2_{11})_v + \Gamma^1_{12}\Gamma^2_{11} + \Gamma^2_{12}\Gamma^2_{12} - \Gamma^1_{11}\Gamma^2_{12} - \Gamma^2_{11}\Gamma^2_{22} = e\,a_{22} - f\,a_{21} . $$
By @thm:gmap-weingarten, with $D = EG - F^2$,
$$ e\,a_{22} - f\,a_{21} = \frac{e(fF - gE) - f(eF - fE)}{D} = -E\,\frac{eg - f^2}{D} = -E\,K , $$
by @eq:gcv-formulas.
:::

We call @eq:egr-gauss the **Gauss equation** of the chart. Its left side contains only Christoffel symbols and their first derivatives, and $E > 0$. So it gives $K$ through $E$, $F$, $G$ and their derivatives up to order two. This is the Theorema Egregium, and @sec:egr-theorem draws the consequences. The coefficient of $\mathbf{x}_u$ in the same equation gives, in the same way,
$$ (\Gamma^1_{12})_u - (\Gamma^1_{11})_v + \Gamma^2_{12}\Gamma^1_{12} - \Gamma^2_{11}\Gamma^1_{22} = F\,K , $$ {#eq:egr-gauss-f}
since $e\,a_{12} - f\,a_{11} = FK$. The second equation of @eq:egr-mixed gives two more such formulas, for $GK$ and again for $FK$. They hold for every chart, and we use only @eq:egr-gauss.

::: example ex:egr-gauss-revolution (The Gauss equation for a surface of revolution)
By @ex:egr-revolution the chart of @prop:gcv-revolution has $\Gamma^1_{12} = \varphi'/\varphi$, $\Gamma^2_{11} = -\varphi\varphi'$ and all other symbols zero. The left side of @eq:egr-gauss is
$$ 0 + (\varphi\varphi')' - \frac{\varphi'}{\varphi}\,\varphi\varphi' = \varphi'^2 + \varphi\varphi'' - \varphi'^2 = \varphi\varphi'' . $$
With $E = \varphi^2$ the equation reads $\varphi\varphi'' = -\varphi^2 K$, so $K = -\varphi''/\varphi$. This is @eq:gcv-revolution again, now found without the normal.
:::

## The Codazzi-Mainardi equations

::: theorem thm:egr-codazzi (The Codazzi-Mainardi equations)
The coefficients of the second fundamental form of a chart satisfy
$$ \begin{aligned} e_v - f_u &= e\,\Gamma^1_{12} + f\,(\Gamma^2_{12} - \Gamma^1_{11}) - g\,\Gamma^2_{11} , \\ f_v - g_u &= e\,\Gamma^1_{22} + f\,(\Gamma^2_{22} - \Gamma^1_{12}) - g\,\Gamma^2_{12} . \end{aligned} $$ {#eq:egr-codazzi}
:::

::: proof
The vector $\mathbf{N}$ appears only in the terms of @eq:egr-frame and in $e_v\mathbf{N}$, $f_u\mathbf{N}$, since $\mathbf{N}_u$ and $\mathbf{N}_v$ are tangent. In $(\mathbf{x}_{uu})_v$ its coefficient is $\Gamma^1_{11} f + \Gamma^2_{11} g + e_v$, and in $(\mathbf{x}_{uv})_u$ it is $\Gamma^1_{12} e + \Gamma^2_{12} f + f_u$. They are equal, and this is the first line of @eq:egr-codazzi. In the second equation of @eq:egr-mixed,
$$ (\mathbf{x}_{uv})_v = (\Gamma^1_{12})_v\,\mathbf{x}_u + \Gamma^1_{12}\,\mathbf{x}_{uv} + (\Gamma^2_{12})_v\,\mathbf{x}_v + \Gamma^2_{12}\,\mathbf{x}_{vv} + f_v\,\mathbf{N} + f\,\mathbf{N}_v , $$
$$ (\mathbf{x}_{vv})_u = (\Gamma^1_{22})_u\,\mathbf{x}_u + \Gamma^1_{22}\,\mathbf{x}_{uu} + (\Gamma^2_{22})_u\,\mathbf{x}_v + \Gamma^2_{22}\,\mathbf{x}_{uv} + g_u\,\mathbf{N} + g\,\mathbf{N}_u . $$
The coefficients of $\mathbf{N}$ are $\Gamma^1_{12} f + \Gamma^2_{12} g + f_v$ and $\Gamma^1_{22} e + \Gamma^2_{22} f + g_u$, and they are equal. This is the second line.
:::

The equations @eq:egr-codazzi are the **Codazzi-Mainardi equations**. They are linear in $e$, $f$, $g$, and their coefficients are fixed by the first fundamental form. The equation of the mixed derivatives of $\mathbf{N}$ gives nothing new: it follows from the three equations above. Together, @eq:egr-gauss and @eq:egr-codazzi are the [compatibility equations]{.idx} of the surface. @sec:egr-bonnet shows that they are all the conditions there are.

::: example ex:egr-codazzi-lines (Codazzi along lines of curvature)
Suppose that the coordinate curves are lines of curvature, so that $F = f = 0$, and let $k_1 = e/E$ and $k_2 = g/G$ be the principal curvatures along them. With @eq:egr-christoffel-orthogonal, the first line of @eq:egr-codazzi is
$$ e_v = \frac{E_v}{2}\Big( \frac{e}{E} + \frac{g}{G} \Big) = \frac{E_v}{2}\,(k_1 + k_2) . $$
Since $e_v = (k_1E)_v = (k_1)_v E + k_1E_v$, this is $(k_1)_v = \frac{E_v}{2E}(k_2 - k_1)$. In the same way, $(k_2)_u = \frac{G_u}{2G}(k_1 - k_2)$. So a principal curvature can change along the other family of lines of curvature only where the metric changes too.
:::

## A gap between curves and surfaces

For a curve, any smooth $\kappa > 0$ and $\tau$ occur. For a surface, the six coefficients must satisfy three equations of the second order, and most choices fail.

::: example ex:egr-not-compatible (Forms that belong to no surface)
Take $E = G = 1$, $F = 0$ and $e = 1$, $f = 0$, $g = 0$ on a disc. All Christoffel symbols are zero, so @eq:egr-gauss demands $K = 0$, and indeed $eg - f^2 = 0$. The Codazzi equations demand $e_v = f_u$ and $f_v = g_u$, and they hold too. These are the forms of a cylinder of radius $1$ with the inner normal. Now change $g$ to $1$. Then $eg - f^2 = 1$, but @eq:egr-gauss still says that $K = 0$. So no surface has these two forms.
:::

::: check chk:egr-compatibility
1. For the polar plane of @ex:egr-polar, check @eq:egr-gauss with $K = 0$.
2. A chart has $E = G = 1$ and $F = 0$. What do the Codazzi-Mainardi equations say about $e$, $f$, $g$?
:::
