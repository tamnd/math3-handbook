---
title: Two numbers from the shape operator
---

Let $S$ be an oriented regular surface with the unit normal field $\mathbf{N}$, and let $W_{\mathbf{p}} = -d\mathbf{N}_{\mathbf{p}}$ be its shape operator at $\mathbf{p}$ (@def:gmap-shape-operator). It is a self-adjoint map of the plane $T_{\mathbf{p}}S$, and its eigenvalues are the principal curvatures $k_1 \ge k_2$ (@def:gmap-principal-curvatures). A linear map of a plane has two numbers that do not depend on a basis: its determinant and its trace.

## The definitions

::: definition def:gcv-gauss-curvature (Gauss curvature)
The **Gauss curvature** of $S$ at $\mathbf{p}$ is $K(\mathbf{p}) = \det W_{\mathbf{p}} = k_1 k_2$.
:::

::: lean def:gcv-gauss-curvature
:::

::: definition def:gcv-mean-curvature (Mean curvature)
The **mean curvature** of $S$ at $\mathbf{p}$ is $H(\mathbf{p}) = \frac{1}{2}\operatorname{tr} W_{\mathbf{p}} = \frac{1}{2}(k_1 + k_2)$.
:::

::: lean def:gcv-mean-curvature
:::

So a point is elliptic when $K > 0$, hyperbolic when $K < 0$, and parabolic or planar when $K = 0$ (@def:gmap-point-types). When we change $\mathbf{N}$ to $-\mathbf{N}$, the shape operator changes to $-W_{\mathbf{p}}$. The determinant of a $2 \times 2$ matrix does not change when the matrix changes sign, and the trace does. So $K$ does not depend on the orientation, and it is defined on each regular surface, oriented or not. The mean curvature changes sign with $\mathbf{N}$, and only $\lvert H \rvert$ is defined without a choice of normal.

A homothety $\mathbf{p} \mapsto \lambda\mathbf{p}$ with $\lambda > 0$ divides the principal curvatures by $\lambda$, as for a sphere of radius $\lambda r$. So it divides $H$ by $\lambda$ and $K$ by $\lambda^2$. The mean curvature has the unit of an inverse length, and the Gauss curvature the unit of an inverse area.

## The formulas in a chart

::: theorem thm:gcv-formulas (Gauss and mean curvature in a chart)
Let $\mathbf{x}$ be a chart with the chart normal, and let $E$, $F$, $G$ and $e$, $f$, $g$ be the coefficients of the two fundamental forms. Then
$$ K = \frac{eg - f^2}{EG - F^2} , \qquad H = \frac{eG - 2fF + gE}{2\,(EG - F^2)} . $$ {#eq:gcv-formulas}
Both are smooth functions on the image of the chart.
:::

::: proof
By @thm:gmap-weingarten the matrix of $W$ in the basis $\mathbf{x}_u$, $\mathbf{x}_v$ is $M^{-1}B$, with $M$ of @eq:ffm-matrix and $B$ of @eq:gmap-matrix. The determinant of $M^{-1}B$ is $\det B/\det M = (eg - f^2)/(EG - F^2)$. With $M^{-1} = \frac{1}{EG - F^2}\begin{pmatrix} G & -F \\ -F & E \end{pmatrix}$, the diagonal entries of $M^{-1}B$ are $(Ge - Ff)/(EG - F^2)$ and $(-Ff + Eg)/(EG - F^2)$, and their sum is twice the formula for $H$. This is @eq:gmap-det-trace. The six coefficients are smooth and $EG - F^2 > 0$, so $K$ and $H$ are smooth.
:::

::: lean thm:gcv-formulas
:::

The principal curvatures are the roots of a quadratic equation, and so they need not be smooth where they are equal. We can get them back from $K$ and $H$.

::: proposition prop:gcv-principal-from-kh (Principal curvatures from K and H)
At each point $H^2 \ge K$, with equality exactly at the umbilical points, and
$$ k_{1,2} = H \pm \sqrt{H^2 - K} . $$ {#eq:gcv-principal-from-kh}
So $k_1$ and $k_2$ are continuous functions on $S$. They are smooth on the open set where $H^2 > K$, which is the set of points that are not umbilics.
:::

::: proof
The [[characteristic-polynomial|characteristic polynomial]] of $W_{\mathbf{p}}$ is $\lambda^2 - (\operatorname{tr} W_{\mathbf{p}})\lambda + \det W_{\mathbf{p}} = \lambda^2 - 2H\lambda + K$. Its roots are $k_1$ and $k_2$, and they are $H \pm \sqrt{H^2 - K}$. Also $H^2 - K = \frac14 (k_1 + k_2)^2 - k_1k_2 = \frac14 (k_1 - k_2)^2 \ge 0$, and it is $0$ exactly when $k_1 = k_2$, at an umbilic (@def:gmap-umbilical). The functions $H$ and $K$ are smooth by @thm:gcv-formulas, the square root is continuous on $[0, \infty)$ and smooth on $(0, \infty)$, and the set $H^2 > K$ is open.
:::

::: lean prop:gcv-principal-from-kh
:::

::: example ex:gcv-basic (Five surfaces)
1. A plane has $W = 0$, so $K = H = 0$.
2. The sphere of radius $r$ with the outward normal has $W = -\frac1r\,\mathrm{id}$ (@ex:gmap-forms). So $K = 1/r^2$ and $H = -1/r$ at all points.
3. The cylinder of radius $r$ with the outward normal has $k_1 = 0$ and $k_2 = -1/r$. So $K = 0$ and $H = -1/(2r)$.
4. The saddle $z = (x^2 - y^2)/2$ has $k_{1,2} = \pm 1$ at the origin. So $K = -1$ and $H = 0$ there.
5. The torus of @eq:gmap-torus has, by @eq:gcv-formulas,
$$ K = \frac{\cos v}{R\,(A + R\cos v)} , \qquad H = -\frac{A + 2R\cos v}{2R\,(A + R\cos v)} . $$ {#eq:gcv-torus}
:::

With the outward normal, the sphere has a negative mean curvature. Many books choose the inward normal on closed surfaces, so that the sphere has $H = 1/r$. The sign of $H$ is a convention, and the sign of $K$ is not.

## Curvatures by computer

The package `examples/G3/surface` of Chapter 5 computes the two fundamental forms by central differences. @eq:gcv-formulas then gives $K$ and $H$.

::: algorithm alg:gcv-curvatures (Gauss and mean curvature in a chart)
Input: a chart $\mathbf{x}$, a point $(u, v)$ and a step $h$.

1. Compute $E$, $F$, $G$ as in @alg:ffm-coefficients and $e$, $f$, $g$ as in @alg:gmap-principal.
2. Return $K = (eg - f^2)/(EG - F^2)$ and $H = (eG - 2fF + gE)/(2(EG - F^2))$.
:::

::: lean alg:gcv-curvatures
:::

```go file=examples/G3/surface/curvature.go region=curvatures
// Curvatures returns the Gauss curvature K = (eg - f^2) / (EG - F^2) and the mean curvature
// H = (eG - 2fF + gE) / (2(EG - F^2)) of x at (u, v), for the chart normal x_u x x_v / |x_u x x_v|. The six
// coefficients come from FirstForm and SecondForm with the step h. K does not depend on the normal; H changes sign
// with it.
func Curvatures(x Patch, u, v, h float64) (K, H float64) {
    E, F, G := FirstForm(x, u, v, h)
    e, f, g := SecondForm(x, u, v, h)
    det := E*G - F*F
    return (e*g - f*f) / det, (e*G - 2*f*F + g*E) / (2 * det)
}
```

Unlike @alg:gmap-principal, this needs no square root, so it has no trouble at umbilics. The tests of the package check the unit sphere, the cylinder of radius $2$ and the torus at five values of $v$. They also check the catenoid and the helicoid of @ex:ffm-catenoid, a graph, and the ellipsoid with the semi-axes $3$, $2$, $1$. All agree with the exact values to $10^{-5}$ or better.

::: check chk:gcv-definitions
1. At a point the principal curvatures are $3$ and $-1$. Find $K$ and $H$, and find them again for the opposite normal.
2. At a point $K = 4$ and $H = -2$. Show that the point is an umbilic, and find $W_{\mathbf{p}}$.
:::
