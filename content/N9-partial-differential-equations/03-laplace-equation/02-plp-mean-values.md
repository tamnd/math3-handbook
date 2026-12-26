---
title: Mean values
---

## The divergence theorem in $\mathbb{R}^n$

Let $V$ be a bounded open set in $\mathbb{R}^n$ with a smooth boundary, and let $\nu$ be its outward unit normal. Let $F$ be a vector field of class $C^1$ on an open set that contains the closure $\bar V$. Then
$$ \int_V \operatorname{div} F \, dx = \int_{\partial V} F \cdot \nu \, dS . $$ {#eq:plp-divergence}
Here $dS$ is the surface measure of the boundary, which has dimension $n - 1$. This is the [[divergence-theorem]]. N2 states it for solids in $\mathbb{R}^3$ in @thm:gauss-general, and says that it holds in $\mathbb{R}^n$. We take the general form without proof. This volume uses it from here on, and the proofs of this chapter use it only for balls. For $F = \nabla u$ we have $\operatorname{div} F = \Delta u$ and $F \cdot \nu = \partial_\nu u$, the derivative in the direction of the normal.

On the sphere $\partial B(x, r)$ the measure $dS$ is $r^{n-1}$ times the measure $\sigma$ of the unit sphere $S^{n-1}$ (@def:cvar-surface-measure). For continuous $f$,
$$ \int_{\partial B(x, r)} f \, dS = r^{n-1} \int_{S^{n-1}} f(x + r\xi) \, d\sigma(\xi) . $$ {#eq:plp-sphere-scaling}
With $f = 1$ the area is $n \omega_n r^{n-1}$.

## Means over spheres

::: definition def:plp-spherical-mean (Spherical mean)
Let $u$ be continuous on the sphere $\partial B(x, r)$ with $r > 0$. The **spherical mean** of $u$ over it is
$$ M_u(x, r) = \frac{1}{n \omega_n} \int_{S^{n-1}} u(x + r\xi) \, d\sigma(\xi) = \frac{1}{n \omega_n r^{n-1}} \int_{\partial B(x, r)} u \, dS . $$ {#eq:plp-spherical-mean}
If $u$ is defined at $x$, we put $M_u(x, 0) = u(x)$.
:::

::: lean def:plp-spherical-mean
:::

If $u$ is continuous on $\bar B(x, R)$, then $M_u(x, r)$ is a continuous function of $r \in [0, R]$. Indeed $u$ is uniformly continuous on this compact ball. So $u(x + r\xi)$ changes by less than $\varepsilon$ for all $\xi$ at once, when $r$ changes by less than some $\delta$.

::: lemma lem:plp-mean-derivative (The derivative of the mean) {lean="none: Mathlib has no derivative of the spherical mean in the radius and no Gauss divergence theorem on a ball"}
Let $u$ be of class $C^2$ on an open set that contains $\bar B(x, R)$. For $0 < r < R$,
$$ \frac{\partial}{\partial r} M_u(x, r) = \frac{1}{n \omega_n r^{n-1}} \int_{B(x, r)} \Delta u \, dy . $$ {#eq:plp-mean-derivative}
:::

::: proof
The derivative of $u(x + r\xi)$ with respect to $r$ is $\nabla u(x + r\xi) \cdot \xi$. It is continuous on the compact set $[0, R] \times S^{n-1}$, so a constant bounds it. The measure $\sigma$ is finite. So @thm:mct-parameter-derivative allows the derivative under the integral sign, and
$$ \frac{\partial}{\partial r} M_u(x, r) = \frac{1}{n \omega_n} \int_{S^{n-1}} \nabla u(x + r\xi) \cdot \xi \, d\sigma(\xi) = \frac{1}{n \omega_n r^{n-1}} \int_{\partial B(x, r)} \nabla u \cdot \nu \, dS , $$
because $\nu = \xi$ at the point $x + r\xi$. The divergence theorem @eq:plp-divergence for the ball and $F = \nabla u$ gives the claim.
:::

::: theorem thm:plp-mean-value (Mean value property) {lean="none: this library has only the circle mean in the plane, not the case of `ℝⁿ` or the converse"}
Let $u$ be of class $C^2$ on the open set $U \subseteq \mathbb{R}^n$.

1. If $u$ is harmonic on $U$, then for each closed ball $\bar B(x, r) \subseteq U$
$$ u(x) = M_u(x, r) = \frac{1}{\omega_n r^n} \int_{B(x, r)} u \, dy . $$ {#eq:plp-mean-value}
2. If $u(x) = M_u(x, r)$ for each closed ball $\bar B(x, r) \subseteq U$, then $u$ is harmonic on $U$.

The formula @eq:plp-mean-value also holds if $u$ is continuous on $\bar B(x, r)$ and harmonic on $B(x, r)$.
:::

::: proof
*Part 1.* The closed ball is compact, so some larger ball $\bar B(x, R)$ with $R > r$ lies in $U$. By @lem:plp-mean-derivative the derivative of $s \mapsto M_u(x, s)$ is $0$ on $(0, R)$. So the mean is constant there. As $s \to 0$ it tends to $u(x)$, and hence $M_u(x, s) = u(x)$ for $0 < s < R$. For the ball, polar coordinates around $x$ (@thm:cvar-polar) give
$$ \int_{B(x, r)} u \, dy = \int_0^r n \omega_n s^{n-1} M_u(x, s) \, ds = u(x) \int_0^r n \omega_n s^{n-1} \, ds = \omega_n r^n u(x) . $$ {#eq:plp-ball-from-spheres}

*The last claim.* For $0 < s < r$, part 1 in the open set $B(x, r)$ gives $M_u(x, s) = u(x)$. Let $s \to r$. The mean is continuous in $s \in [0, r]$, so $M_u(x, r) = u(x)$. Then @eq:plp-ball-from-spheres holds as before.

*Part 2.* Suppose that $\Delta u(x) > 0$ for some $x \in U$. By continuity $\Delta u > 0$ on a ball $B(x, R)$ with $\bar B(x, R) \subseteq U$. By @lem:plp-mean-derivative the mean $M_u(x, r)$ increases strictly for $0 < r < R$. But by hypothesis it has the constant value $u(x)$. This is a contradiction. If $\Delta u(x) < 0$, use $-u$.
:::

In the plane the first formula is @thm:harm-mean-value. @fig:plp-mean-value shows an example.

::: figure fig:plp-mean-value {fig=n9-plp-mean-value width=0.95}
The harmonic function $u = e^x \cos y$. (a) Curves of equal value, and the circle with center $(0.3, 0.4)$ and radius $1$. (b) The values of $u$ along the circle against the angle. Their mean is the value $1.2433$ at the center.
:::

The function $|x|^2$ is not harmonic, and its mean over $\partial B(x, r)$ is $|x|^2 + r^2$. The difference $r^2$ fits @lem:plp-mean-derivative, since $\Delta |x|^2 = 2n$ and $\int_0^r \frac{2n \omega_n s^n}{n \omega_n s^{n-1}} \, ds = r^2$.

::: example ex:plp-shell (Newton's theorem on shells)
Let $a \in \mathbb{R}^3$, $a \ne 0$, and let $u(x) = \frac{1}{|x - a|}$. What is the mean of $u$ over the sphere $|x| = r$? By @prop:plp-radial, $u$ is harmonic outside the point $a$. For $r < |a|$ the ball does not contain $a$, so the mean is $u(0) = \frac{1}{|a|}$.

For $r > |a|$ there is a singular point inside, and we compute. Turn the axes so that $a$ lies on the third axis. For $x = r\xi$ let $t = \xi_3$, so that $|x - a|^2 = r^2 + |a|^2 - 2r|a|t$. In spherical coordinates (@thm:spherical-integral), $t = \cos \theta$ and the mean of a function of $t$ is $\frac12 \int_{-1}^1 \dots \, dt$. So
$$ M_u(0, r) = \frac12 \int_{-1}^1 \frac{dt}{\sqrt{r^2 + |a|^2 - 2r|a|t}} = \frac{(r + |a|) - \big| r - |a| \big|}{2r|a|} = \frac{1}{\max(r, |a|)} . $$ {#eq:plp-newton}
The integral converges for $r = |a|$ too, and the formula holds.

The mean is symmetric in the two roles. So @eq:plp-newton is also the potential at the point $a$ of a shell of radius $r$ with total mass $1$, spread evenly. Outside, the shell acts as if its mass were at the center. Inside, the potential is constant, so the shell exerts no force (@fig:plp-shell). Newton proved this for the forces with geometry [@newton1687].
:::

::: figure fig:plp-shell {fig=n9-plp-shell width=0.7}
The mean of $1/|x - a|$ over the sphere $|x| = r$ in $\mathbb{R}^3$, for $a = (0, 0.6, 0.8)$, so $|a| = 1$. It is $1$ for $r \le 1$ and $1/r$ after that. The dots are means that the product rule of @alg:plp-means computes.
:::

## The converse for continuous functions

Part 2 of the theorem assumes that $u$ has second derivatives. We now remove this hypothesis.

::: theorem thm:plp-converse (Converse of the mean value property) {lean="none: Mathlib has no converse of the mean value property in R^n"}
Let $u$ be continuous on $U$, and let $u(x) = M_u(x, r)$ for each closed ball $\bar B(x, r) \subseteq U$. Then $u$ has continuous derivatives of all orders on $U$, and $u$ is harmonic.
:::

::: proof
The plan has three steps. Smooth $u$ with a radial mollifier. Show that this does not change $u$. Then use part 2 of @thm:plp-mean-value.

*Step 1.* Let $\varphi$ be a [[mollifier]] on $\mathbb{R}^n$ that depends only on $|x|$, such as the standard example after @def:lsp-mollifier. Write $\varphi_\varepsilon(x) = \varepsilon^{-n} \varphi(x/\varepsilon) = \psi_\varepsilon(|x|)$. It vanishes for $|x| \ge \varepsilon$. Let $x_0 \in U$, and choose $\varepsilon > 0$ with $\bar B(x_0, 3\varepsilon) \subseteq U$. Let $g = u$ on $\bar B(x_0, 3\varepsilon)$ and $g = 0$ elsewhere. Then $g$ is integrable on $\mathbb{R}^n$. So $g * \varphi_\varepsilon$ has continuous derivatives of all orders, as the text after @prop:lsp-mollify in @sec:lsp-convolution shows.

*Step 2.* Let $|x - x_0| < \varepsilon$. Then $\bar B(x, \varepsilon) \subseteq \bar B(x_0, 3\varepsilon)$. Polar coordinates around $x$ and the hypothesis give
$$ (g * \varphi_\varepsilon)(x) = \int_{B(x, \varepsilon)} u(y) \varphi_\varepsilon(x - y) \, dy = \int_0^\varepsilon \psi_\varepsilon(s) \, n \omega_n s^{n-1} M_u(x, s) \, ds = u(x) . $$ {#eq:plp-mollified}
In the last step $M_u(x, s) = u(x)$, and $\int_0^\varepsilon \psi_\varepsilon(s) n \omega_n s^{n-1} \, ds = \int \varphi_\varepsilon = 1$.

*Step 3.* So $u = g * \varphi_\varepsilon$ on $B(x_0, \varepsilon)$, and $u$ has continuous derivatives of all orders there. The point $x_0$ was arbitrary. In particular $u$ is of class $C^2$, and part 2 of @thm:plp-mean-value shows that $u$ is harmonic.
:::

::: corollary cor:plp-smooth (Harmonic functions are smooth) {lean="none: this library has only the case of the plane, not that of `ℝⁿ`"}
A harmonic function on $U$ has continuous derivatives of all orders on $U$, and each partial derivative is again harmonic.
:::

::: proof
By part 1 of @thm:plp-mean-value a harmonic function satisfies the hypothesis of @thm:plp-converse. The partial derivatives commute (@thm:schwarz), so $\Delta (D^\alpha u) = D^\alpha (\Delta u) = 0$.
:::

For the wave equation this is false: $u(x, t) = F(x - ct)$ is no smoother than $F$.

## Means on a computer

A mean over a sphere in $\mathbb{R}^3$ is an integral over the height $t = \xi_3$ and the angle $\phi$ around the axis.

::: algorithm alg:plp-means (Means over spheres by a product rule)
Input: a function $u$, a center $c \in \mathbb{R}^3$, a radius $r$ and a number $m \ge 1$. Output: an approximation of $M_u(c, r)$.

1. Compute the $m$ nodes $t_i$ and weights $w_i$ of the Gauss-Legendre rule on $[-1, 1]$, with $\sum w_i = 2$.
2. For each $t_i$, add the values of $u$ at the $2m$ points with the height $t_i$ and the angles $\phi_j = \pi j/m$, $0 \le j < 2m$.
3. Multiply each sum by $w_i$, add, and divide by $4m$.
:::

```go file=examples/N9/laplace/laplace.go region=mean
// Mean returns the mean of u over the sphere with center c and radius r,
// by a product rule with m heights and 2m angles.
func Mean(u func(Point) float64, c Point, r float64, m int) float64 {
    heights, weights := gauss(m)
    sum := 0.0
    for i, t := range heights {
        s := math.Sqrt(1 - t*t)
        for j := range 2 * m {
            a := math.Pi * float64(j) / float64(m)
            x := Point{c[0] + r*s*math.Cos(a), c[1] + r*s*math.Sin(a), c[2] + r*t}
            sum += weights[i] * u(x)
        }
    }
    return sum / float64(4*m) // the weights have the sum 2
}
```

The rule is exact for polynomials of degree at most $2m - 1$, up to rounding. The sum over $2m$ equal angles integrates $\cos^i \phi \sin^j \phi$ exactly for $i + j < 2m$. If $i$ or $j$ is odd, the sum is $0$. Otherwise a polynomial in $t$ of degree at most $2m - 1$ remains, and the Gauss rule with $m$ nodes is exact for it. A test computes the means of $20$ harmonic polynomials of degree at most $7$ with $m = 5$. They differ from the values at the centers by less than $10^{-12}$.

For $u = 1/|x - a|$ with $a = (0, 0.6, 0.8)$, so $|a| = 1$, and $m = 8$ the program gives $1.0000008$ at $r = \frac12$ and $0.5000004$ at $r = 2$. By @eq:plp-newton the exact means are $1$ and $\frac12$.

::: check chk:plp-mean-values
1. Find the mean of $x_1^2$ over the sphere $|x| = r$ in $\mathbb{R}^n$ without an integral. What does it give for the mean of $3x_1^2 - x_2$?
2. Let $u$ be harmonic on $\mathbb{R}^2 \setminus \{0\}$. Must $u(x) = M_u(x, r)$ hold for $r > |x|$?
3. Where does the proof of @thm:plp-converse use that the mollifier is radial?
:::
