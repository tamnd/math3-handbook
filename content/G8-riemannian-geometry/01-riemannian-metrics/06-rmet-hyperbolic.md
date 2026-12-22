---
title: Hyperbolic space
---

The sphere is the set $x \cdot x = 1$ in $\mathbb{R}^{n+1}$. Change one sign in the dot product. On $\mathbb{R}^{n+1}$ let
$$ \langle x, y \rangle_{\mathrm{L}} = x_1 y_1 + \dots + x_n y_n - x_{n+1} y_{n+1} . $$ {#eq:rmet-lorentz}
This is the symmetric bilinear form of signature $(n, 1)$ (@def:form-signature). The set $\langle x, x \rangle_{\mathrm{L}} = -1$ is a hyperboloid with two sheets, $x_{n+1} \ge 1$ and $x_{n+1} \le -1$. We write $x = (x', x_{n+1})$ with $x' \in \mathbb{R}^n$.

::: definition def:rmet-hyperbolic-space (Hyperbolic space)
**Hyperbolic space** $\mathbb{H}^n$ is the upper sheet
$$ \mathbb{H}^n = \{ x \in \mathbb{R}^{n+1} : \langle x, x \rangle_{\mathrm{L}} = -1, \ x_{n+1} > 0 \} $$ {#eq:rmet-hyperboloid}
with the metric that is the restriction of $\langle \cdot, \cdot \rangle_{\mathrm{L}}$ to its tangent spaces.
:::

The form @eq:rmet-lorentz is not positive on $\mathbb{R}^{n+1}$, so we must check that it is positive on the tangent spaces. The sheet is the graph of $x_{n+1} = \sqrt{1 + |x'|^2}$, a manifold of dimension $n$. A tangent vector $v$ at $x$ satisfies $\langle x, v \rangle_{\mathrm{L}} = 0$, so $x' \cdot v' = x_{n+1} v_{n+1}$. By the Cauchy-Schwarz inequality,
$$ x_{n+1}^2 v_{n+1}^2 \le |x'|^2 |v'|^2 = (x_{n+1}^2 - 1) |v'|^2 . $$
So $v_{n+1}^2 < |v'|^2$ if $v' \ne 0$. If $v' = 0$, then $v_{n+1} = 0$ too. Hence $\langle v, v \rangle_{\mathrm{L}} > 0$ for $v \ne 0$.

The map $(r, \omega) \mapsto (\sinh r \, \omega, \cosh r)$ covers $\mathbb{H}^n$. Its derivative in $r$ is $(\cosh r \, \omega, \sinh r)$, with the square $\cosh^2 r - \sinh^2 r = 1$. A vector tangent to $S^{n-1}$ is multiplied by $\sinh r$. So
$$ g = dr^2 + \sinh^2 r \, ds^2 , $$ {#eq:rmet-hyperbolic-polar}
the rotational metric with $f = \mathrm{sn}_{-1}$ of @sec:rmet-warped, now on a manifold that covers all $r \ge 0$. By @eq:rmet-radial-distance, $r$ is the distance from $e_{n+1}$.

## The ball and the half-space

Let $e = (0, \dots, 0, 1) \in \mathbb{R}^n$. The ball model is the unit ball $\{ |b| < 1 \}$ of $\mathbb{R}^n$, and the half-space model is $\{ y \in \mathbb{R}^n : y_n > 0 \}$, with the metrics
$$ g_{\mathrm{ball}} = \frac{4 (db_1^2 + \dots + db_n^2)}{(1 - |b|^2)^2} , \qquad g_{\mathrm{half}} = \frac{dy_1^2 + \dots + dy_n^2}{y_n^2} . $$ {#eq:rmet-models}

::: proposition prop:rmet-hyperbolic-models (Three models)
The following maps are isometries:
$$ \sigma \colon \mathbb{H}^n \to \text{ball}, \quad \sigma(x) = \frac{x'}{1 + x_{n+1}} , \qquad \kappa \colon \text{ball} \to \text{half-space}, \quad \kappa(b) = -e + \frac{2(b + e)}{|b + e|^2} . $$ {#eq:rmet-model-maps}
:::

::: proof
*The map $\sigma$.* It is the projection from $(0, -1)$ onto the hyperplane $x_{n+1} = 0$. In polar form, $\sigma(\sinh r \, \omega, \cosh r) = \rho \omega$ with $\rho = \frac{\sinh r}{1 + \cosh r} = \tanh \frac{r}{2}$. This is a bijection from $r \ge 0$ onto $0 \le \rho < 1$. The inverse of $\sigma$ is
$$ b \mapsto \Big( \frac{2b}{1 - |b|^2}, \frac{1 + |b|^2}{1 - |b|^2} \Big) , $$ {#eq:rmet-sigma-inverse}
so $\sigma$ is a diffeomorphism. Now $d\rho = \frac{dr}{2\cosh^2(r/2)} = \frac{1 - \rho^2}{2} dr$ and $\sinh r = \frac{2\rho}{1 - \rho^2}$. So away from the centre
$$ dr^2 + \sinh^2 r \, ds^2 = \frac{4}{(1 - \rho^2)^2} \big( d\rho^2 + \rho^2 ds^2 \big) , $$
and the bracket is the flat metric. At the centre the equality holds by continuity.

*The map $\kappa$.* Let $\iota(z) = \frac{2z}{|z|^2}$ for $z \ne 0$. Its derivative is
$$ d\iota_z v = \frac{2}{|z|^2} \Big( v - 2 \frac{z \cdot v}{|z|^2} z \Big) , \qquad |d\iota_z v| = \frac{2|v|}{|z|^2} , $$ {#eq:rmet-inversion}
since the bracket is the reflection of $v$ in the hyperplane $z^\perp$. We have $\kappa(b) = \iota(b + e) - e$, and $\iota \circ \iota = \mathrm{id}$, so $\kappa \circ \kappa = \mathrm{id}$ where both sides are defined. The last coordinate of $\kappa(b)$ is
$$ -1 + \frac{2(b_n + 1)}{|b + e|^2} = \frac{2b_n + 2 - |b|^2 - 2b_n - 1}{|b + e|^2} = \frac{1 - |b|^2}{|b + e|^2} . $$ {#eq:rmet-kappa-height}
So $\kappa(b)$ is in the half-space exactly if $b$ is in the ball. Since $\kappa$ is its own inverse, it is a diffeomorphism from the ball onto the half-space. By @eq:rmet-inversion and @eq:rmet-kappa-height,
$$ \frac{|d\kappa_b v|}{\kappa(b)_n} = \frac{2|v|}{|b + e|^2} \cdot \frac{|b + e|^2}{1 - |b|^2} = \frac{2|v|}{1 - |b|^2} . $$
The left side is the length of $d\kappa_b v$ in $g_{\mathrm{half}}$, and the right side is the length of $v$ in $g_{\mathrm{ball}}$.
:::

For $n = 2$ the half-space model is the hyperbolic plane of @def:ccs-hyperbolic-plane, so $\mathbb{H}^2$ is isometric to it and has $K = -1$ (@thm:ccs-hyperbolic-curvature). Both the ball and the half-space model are conformal to the flat metric, so they show angles correctly. @fig:rmet-models shows three geodesics in each model, with the geodesics of the half-plane taken from @thm:ccs-hyperbolic-geodesics.

::: figure fig:rmet-models {fig=g8-rmet-models width=1.0}
Three geodesics (solid, dashed, dotted) in the three models of $\mathbb{H}^2$. Left: on the hyperboloid each lies in a plane through $0$. Middle: in the disc they are two diameters and an arc that meets the unit circle at right angles. Right: in the half-plane they are a vertical line and two half-circles with centres on the $x$-axis.
:::

Each model is good for one task. The hyperboloid shows the symmetries, the ball shows the directions at one point, and the half-space gives the shortest formulas.

::: example ex:rmet-half-plane-distance (A segment that is not shortest)
In the half-plane let $p = (-1, 1)$ and $q = (1, 1)$. The horizontal segment has the height $1$, so its length is $\int_{-1}^1 \frac{dx}{1} = 2$. The two points also lie on the half-circle of radius $\sqrt2$ about $0$. With $x = \sqrt2 \cos\theta$, $y = \sqrt2 \sin\theta$ the speed is $\frac{1}{\sin\theta}$, so the arc from $\theta = \frac{\pi}{4}$ to $\frac{3\pi}{4}$ has the length
$$ \int_{\pi/4}^{3\pi/4} \frac{d\theta}{\sin\theta} = \Big[ \ln \tan \frac{\theta}{2} \Big]_{\pi/4}^{3\pi/4} = 2 \ln(1 + \sqrt2) = 1.76275 . $$
This is the distance, by the formula @eq:rmet-half-space-distance of the next section, which gives $\operatorname{arcosh} 3$. It pays to go up, where lengths are smaller, and come down again.
:::

::: check chk:rmet-hyperbolic
1. Which point of the ball does $\sigma$ give for $(\sinh 1, 0, \dots, 0, \cosh 1)$?
2. Where does $\kappa$ map the centre of the ball?
3. What is the length of the vertical segment from $(0, 1)$ to $(0, 5)$ in the half-plane?
:::
