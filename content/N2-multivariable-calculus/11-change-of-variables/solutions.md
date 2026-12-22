---
title: Solutions
---

## Check yourself

::: answer chk:cov-linear
1. Let $u = x - y$ and $v = x + 3y$. The parallelogram is the set of points whose image under the matrix $M = \begin{bmatrix} 1 & -1 \\ 1 & 3 \end{bmatrix}$ lies in the rectangle $R = [0, 2] \times [0, 4]$, so it is $M^{-1}(R)$. By @eq:cov-linear-volume its area is $|\det M^{-1}| \, v(R) = \frac{8}{4} = 2$.
2. A rotation about the origin maps the disc $D$ onto itself, and $|\det A| = |\cos^2\alpha + \sin^2\alpha| = 1$. So @eq:cov-linear-integral reads $\iint_D f = \iint_D f \circ A$.
:::

::: answer chk:cov-theorem
1. The Jacobian matrix is $\begin{bmatrix} 2u & -2v \\ 2v & 2u \end{bmatrix}$, so $\partial(x, y)/\partial(u, v) = 4u^2 + 4v^2$.
2. In the variables of @ex:cov-hyperbolas, $y/x = v$, so the integral is $\int_1^2 \int_1^2 v \cdot \frac{1}{2v} \, du \, dv = \frac12$.
3. The left side is $\int_0^1 1 \, du = 1$, and the right side is $\int_{-1}^1 2|u| \, du = 2$. The map is not one to one on the interior $(-1, 1)$, because $u$ and $-u$ have the same image, and it covers $[0, 1]$ twice. Its derivative is also 0 at $u = 0$.
:::

::: answer chk:cov-polar
1. In polar coordinates $x^2 + y^2 = r^2$, so the integral is $\int_0^{2\pi} \int_0^2 r^3 \, dr \, d\theta = 2\pi \cdot 4 = 8\pi$.
2. The area is $\int_{-\pi/4}^{\pi/4} \int_0^{\cos 2\theta} r \, dr \, d\theta = \frac12 \int_{-\pi/4}^{\pi/4} \cos^2 2\theta \, d\theta = \frac12 \cdot \frac{\pi}{4} = \frac{\pi}{8}$.
3. $\int_0^\pi \int_0^1 r\sin\theta \cdot r \, dr \, d\theta = \frac13 \cdot 2 = \frac23$, the value of @ex:mult-half-disc. Here the integral is a product of two integrals in one variable.
:::

::: answer chk:cov-spherical
1. The solid is $r^2 \le z \le 1$ over the unit disc, so its volume is $\int_0^{2\pi} \int_0^1 (1 - r^2) \, r \, dr \, d\theta = 2\pi \big( \frac12 - \frac14 \big) = \frac{\pi}{2}$.
2. $\int_0^{2\pi} \int_0^\pi \int_0^1 \rho^2 \cdot \rho^2 \sin\varphi \, d\rho \, d\varphi \, d\theta = 2\pi \cdot 2 \cdot \frac15 = \frac{4\pi}{5}$.
3. $\int_0^{2\pi} \int_0^{\pi/2} \int_1^2 \rho^2 \sin\varphi \, d\rho \, d\varphi \, d\theta = 2\pi \cdot 1 \cdot \frac73 = \frac{14\pi}{3}$. This is half of the difference of the volumes of the balls of radius 2 and 1.
:::

::: answer chk:cov-ball
1. $\omega_4 = \frac{2\pi}{4} \omega_2 = \frac{\pi^2}{2} \approx 4.935$ and $\omega_5 = \frac{2\pi}{5} \omega_3 = \frac{8\pi^2}{15} \approx 5.264$.
2. By @eq:cov-ball-scaling the ball of radius $\frac12$ has the volume $2^{-10} \omega_{10}$, so the share is $2^{-10} \approx 0.001$, about one tenth of one per cent. Almost all of the volume lies near the surface.
:::

::: answer chk:cov-gaussian
1. Here $A = \begin{bmatrix} 2 & 0 \\ 0 & 3 \end{bmatrix}$, so by @eq:cov-gauss-rn the integral is $\pi / \sqrt6 \approx 1.283$. It is also the product of the two integrals $\sqrt{\pi/2}$ and $\sqrt{\pi/3}$ in one variable.
2. The exponent is $-\big( (x + y)^2 + z^2 \big)$, and the matrix of the form has the determinant 0, so @prop:gaussian-integral-rn does not apply. The integral is infinite. On the line $x = -y$, $z = 0$ the integrand is 1. With the new variables $u = x + y$, $w = x - y$ and $z$, whose Jacobian determinant has the absolute value $\frac12$, the integral over the region $|w| \le L$ is $\frac12 \cdot 2L \cdot \sqrt\pi \cdot \sqrt\pi = \pi L$, which tends to infinity with $L$.
:::

## Exercises

::: solution exr:cov-polar-practice
1. $\int_0^{2\pi} \int_1^2 \frac{1}{r^2} \, r \, dr \, d\theta = 2\pi \ln 2 \approx 4.355$.
2. $\int_0^{2\pi} \int_0^1 r \cdot r \, dr \, d\theta = \frac{2\pi}{3}$.
3. The region is $0 \le x \le 1$, $0 \le y \le \sqrt{1 - x^2}$, the quarter of the unit disc in the first quadrant. In polar coordinates it is $0 \le r \le 1$, $0 \le \theta \le \frac{\pi}{2}$, and the integrand is $r^3$. So the integral is $\int_0^{\pi/2} \int_0^1 r^3 \cdot r \, dr \, d\theta = \frac{\pi}{2} \cdot \frac15 = \frac{\pi}{10}$.
:::

::: solution exr:cov-space-practice
1. The solid is $r^2 \le z \le 4$ over the disc $r \le 2$. Its volume is $\int_0^{2\pi} \int_0^2 (4 - r^2) \, r \, dr \, d\theta = 2\pi (8 - 4) = 8\pi$.
2. $\int_0^{2\pi} \int_0^\pi \int_0^2 \rho^4 \sin\varphi \, d\rho \, d\varphi \, d\theta = 2\pi \cdot 2 \cdot \frac{32}{5} = \frac{128\pi}{5}$.
3. $\iiint_H z \, dV = \int_0^{2\pi} \int_0^{\pi/2} \int_0^1 \rho\cos\varphi \cdot \rho^2 \sin\varphi \, d\rho \, d\varphi \, d\theta = 2\pi \cdot \frac12 \cdot \frac14 = \frac{\pi}{4}$. The volume of $H$ is $\frac{2\pi}{3}$, and by symmetry the centre of mass lies on the $z$-axis, at the height $\frac{\pi/4}{2\pi/3} = \frac38$.
:::

::: solution exr:cov-linear-practice
The matrix $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ maps $(1, 0)$, $(0, 1)$ and $(1, 1)$ to $(2, 1)$, $(1, 2)$ and $(3, 3)$, so $T = A([0, 1]^2)$, and $\det A = 3$. For $(x, y) = A(u, v)$ we have $x + y = 3u + 3v$. By @eq:cov-linear-integral,
$$ \iint_T (x + y) \, dA = 3 \int_0^1 \int_0^1 3(u + v) \, du \, dv = 9 \cdot 1 = 9 . $$
:::

::: solution exr:cov-jacobian-practice
1. The Jacobian matrix is $\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$, with the determinant $-2$. The map multiplies areas by 2.
2. The Jacobian matrix is $\begin{pmatrix} a\cos\theta & -a r \sin\theta \\ b \sin\theta & b r \cos\theta \end{pmatrix}$, with the determinant $ab r(\cos^2\theta + \sin^2\theta) = abr$.
3. The Jacobian matrix is $\begin{pmatrix} e^u \cos v & -e^u \sin v \\ e^u \sin v & e^u \cos v \end{pmatrix}$, with the determinant $e^{2u} > 0$. The map is not one to one on $\mathbb{R}^2$, because $(u, v)$ and $(u, v + 2\pi)$ have the same image. On the strip it is one to one: $e^u$ is the distance of the image to the origin, so it gives $u$, and $v$ is the angle of the image, which is determined in $(-\pi, \pi)$. A determinant that is never 0 gives a map that is one to one near each point, not on the whole set.
:::

::: solution exr:cov-triangle
The inverse of the linear map is $x = \frac{u + v}{2}$, $y = \frac{v - u}{2}$, with the determinant $\frac12$. The conditions $x \ge 0$, $y \ge 0$ and $x + y \le 1$ become $u \ge -v$, $u \le v$ and $v \le 1$. So the part $T_\delta$ of $T$ with $x + y \ge \delta$ is the image of the trapezoid $\delta \le v \le 1$, $-v \le u \le v$, on which the integrand $e^{u/v}$ is continuous. By @eq:cov-linear-integral and Fubini's theorem,
$$ \iint_{T_\delta} e^{(x - y)/(x + y)} \, dA = \frac12 \int_\delta^1 \int_{-v}^{v} e^{u/v} \, du \, dv = \frac12 \int_\delta^1 v \big( e - e^{-1} \big) \, dv = \frac{e - e^{-1}}{4} \big( 1 - \delta^2 \big) . $$
On the rest of $T$, a triangle of area $\delta^2/2$, the integrand lies between $e^{-1}$ and $e$, so its contribution tends to 0. The function is integrable on $T$ by @thm:mult-integrable-content-zero, since it is bounded and continuous except at one point. So the integral is $\frac{e - e^{-1}}{4} \approx 0.588$.
:::

::: solution exr:cov-rotated-square
The inverse map is $x = \frac{u + v}{2}$, $y = \frac{v - u}{2}$, with $\frac{\partial(x, y)}{\partial(u, v)} = \frac14 + \frac14 = \frac12$. The corners go to $(u, v) = (\pi, \pi)$, $(\pi, 3\pi)$, $(-\pi, 3\pi)$ and $(-\pi, \pi)$, so $R$ is the image of the rectangle $[-\pi, \pi] \times [\pi, 3\pi]$. By @thm:linear-change-volume,
$$ \iint_R (x - y)^2 \sin^2(x + y) \, dA = \frac12 \int_{-\pi}^{\pi} u^2 \, du \int_{\pi}^{3\pi} \sin^2 v \, dv = \frac12 \cdot \frac{2\pi^3}{3} \cdot \pi = \frac{\pi^4}{3} . $$
:::

::: solution exr:cov-ellipsoid
1. The map $\boldsymbol{\Phi}(r, \theta) = (ar\cos\theta, \, br\sin\theta)$ has the Jacobian determinant $abr$. It maps the rectangle $[0, 1] \times [0, 2\pi]$ onto the ellipse and satisfies the conditions of @cor:cov-boundary, so the area is $\int_0^{2\pi} \int_0^1 abr \, dr \, d\theta = \pi ab$, as in @ex:cov-ellipse.
2. The diagonal matrix with the entries $a, b, c$ maps the unit ball onto the ellipsoid, because $(au, bv, cw)$ satisfies the inequality of the ellipsoid exactly when $u^2 + v^2 + w^2 \le 1$. By @thm:linear-change-volume the volume is $abc \cdot \frac43 \pi = \frac43 \pi abc$.
3. Write $A = Q \Lambda Q^{\mathsf T}$ with $Q$ orthogonal and $\Lambda$ diagonal with the eigenvalues $\lambda_1, \lambda_2 > 0$, and let $B = Q \Lambda^{-1/2}$. For $\mathbf{x} = B\mathbf{u}$ we get $\mathbf{x} \cdot A\mathbf{x} = \mathbf{u} \cdot \Lambda^{-1/2} \Lambda \Lambda^{-1/2} \mathbf{u} = \lVert \mathbf{u} \rVert^2$. So $B$ maps the unit disc onto the ellipse, and the area is $|\det B| \, \pi = \pi / \sqrt{\lambda_1 \lambda_2} = \pi / \sqrt{\det A}$.
:::

::: solution exr:cov-ball-mass
1. $m = \int_0^{2\pi} \int_0^\pi \int_0^R \delta_0 \big( 1 - \frac{\rho}{R} \big) \rho^2 \sin\varphi \, d\rho \, d\varphi \, d\theta = 4\pi\delta_0 \Big( \frac{R^3}{3} - \frac{R^3}{4} \Big) = \frac{\pi \delta_0 R^3}{3}$.
2. The squared distance to the $z$-axis is $x^2 + y^2 = \rho^2 \sin^2\varphi$, and $\int_0^\pi \sin^3\varphi \, d\varphi = \frac43$. So
$$ I = 2\pi \cdot \frac43 \cdot \delta_0 \int_0^R \Big( 1 - \frac{\rho}{R} \Big) \rho^4 \, d\rho = \frac{8\pi\delta_0}{3} \Big( \frac{R^5}{5} - \frac{R^5}{6} \Big) = \frac{4\pi\delta_0 R^5}{45} , $$
and $k = I / (mR^2) = \frac{4}{45} \cdot 3 = \frac{4}{15} \approx 0.267$. This is less than $\frac25$, because more of the mass lies near the centre, close to the axis. The Earth is denser in its core, and its measured value of $k$ is about $0.33$.
3. By symmetry the centre of mass lies on the $z$-axis. As in @exr:cov-space-practice, $\iiint z \, dV = 2\pi \cdot \frac12 \cdot \frac{R^4}{4} = \frac{\pi R^4}{4}$, and the volume is $\frac{2\pi R^3}{3}$. So $\bar z = \frac38 R$.
:::

::: solution exr:cov-half-disc
1. By symmetry $\bar x = 0$. The area is $A = \frac{\pi R^2}{2}$, and in polar coordinates $\iint_H y \, dA = \int_0^\pi \int_0^R r \sin\theta \cdot r \, dr \, d\theta = \frac{R^3}{3} \cdot 2 = \frac{2R^3}{3}$. So $\bar y = \frac{2R^3/3}{\pi R^2/2} = \frac{4R}{3\pi}$.
2. $2\pi \bar y A = 2\pi \cdot \frac{4R}{3\pi} \cdot \frac{\pi R^2}{2} = \frac43 \pi R^3$, the volume of the ball (@ex:cov-ball-volume).
3. Use the coordinates $(x, r, \theta) \mapsto (x, r\cos\theta, r\sin\theta)$, the cylindrical coordinates with the $x$-axis as the axis. Their Jacobian determinant is $r$, as for the map of @eq:cov-cylindrical with the roles of the axes changed. The solid $S$ is the image of $D \times [0, 2\pi]$, where $(x, r)$ runs over $D$ and $r$ plays the role of $y$. So
$$ v(S) = \int_0^{2\pi} \iint_D r \, dA \, d\theta = 2\pi \iint_D y \, dA = 2\pi \bar y \, v(D) . $$
The map is not one to one where $r = 0$ and where $\theta \in \{0, 2\pi\}$, but these points lie on the boundary of $D \times [0, 2\pi]$, a set of content zero, so @cor:cov-boundary applies.
:::

::: solution exr:cov-ball-recursion
1. For $-1 \le t \le 1$, the slice of the unit ball at $x_n = t$ is the ball of radius $\sqrt{1 - t^2}$ in $\mathbb{R}^{n-1}$, with the volume $\omega_{n-1} (1 - t^2)^{(n-1)/2}$ by @eq:cov-ball-scaling. Fubini's theorem with $x_n$ as the outer variable gives $\omega_n = \omega_{n-1} W_n$.
2. With $t = \sin s$, $W_n = \int_{-\pi/2}^{\pi/2} \cos^n s \, ds = 2 I_n$ with $I_n = \int_0^{\pi/2} \cos^n s \, ds$. From $I_0 = \frac{\pi}{2}$, $I_1 = 1$ and $I_n = \frac{n-1}{n} I_{n-2}$ we get $W_2 = \frac{\pi}{2}$, $W_3 = \frac43$, $W_4 = \frac{3\pi}{8}$ and $W_5 = \frac{16}{15}$. So $\omega_2 = 2 \cdot \frac{\pi}{2} = \pi$, $\omega_3 = \frac43 \pi$, $\omega_4 = \frac43 \pi \cdot \frac{3\pi}{8} = \frac{\pi^2}{2}$ and $\omega_5 = \frac{\pi^2}{2} \cdot \frac{16}{15} = \frac{8\pi^2}{15}$, the values of @thm:volume-ball.
3. For $n = 1$: $\Gamma(\frac32) = \frac12 \Gamma(\frac12) = \frac{\sqrt\pi}{2}$, so the formula gives $\sqrt\pi / \frac{\sqrt\pi}{2} = 2$. For $n = 2$: $\pi / \Gamma(2) = \pi$. If the formula holds for $n - 2$, then by @eq:cov-ball-recursion
$$ \omega_n = \frac{2\pi}{n} \cdot \frac{\pi^{(n-2)/2}}{\Gamma\big( \frac{n}{2} \big)} = \frac{\pi^{n/2}}{\frac{n}{2} \, \Gamma\big( \frac{n}{2} \big)} = \frac{\pi^{n/2}}{\Gamma\big( \frac{n}{2} + 1 \big)} . $$
The value $\Gamma(\frac12) = \int_0^\infty t^{-1/2} e^{-t} \, dt$ becomes $2\int_0^\infty e^{-s^2} \, ds = \sqrt\pi$ with $t = s^2$, by @prop:gaussian-integral-polar.
4. With $s = r^2$, $\int_0^\infty e^{-r^2} r^{n-1} \, dr = \frac12 \int_0^\infty e^{-s} s^{n/2 - 1} \, ds = \frac12 \Gamma\big( \frac{n}{2} \big)$. So @eq:cov-gauss-standard gives $\pi^{n/2} = n\omega_n \cdot \frac12 \Gamma\big( \frac{n}{2} \big) = \omega_n \Gamma\big( \frac{n}{2} + 1 \big)$, the same formula.
:::

::: solution exr:cov-gaussian-matrix
1. The exponent is $-\mathbf{x} \cdot A\mathbf{x}$ with $A = \begin{bmatrix} 2 & 1 \\ 1 & 5 \end{bmatrix}$. This matrix is positive definite, since $2 > 0$ and $\det A = 9 > 0$. By @eq:cov-gauss-rn the integral is $\pi / \sqrt9 = \pi/3$.
2. Let $\mathbf{c} = \frac12 A^{-1}\mathbf{b}$, so that $2A\mathbf{c} = \mathbf{b}$, and put $\mathbf{x} = \mathbf{y} + \mathbf{c}$. Since $A$ is symmetric,
$$ -\mathbf{x} \cdot A\mathbf{x} + \mathbf{b} \cdot \mathbf{x} = -\mathbf{y} \cdot A\mathbf{y} - 2\mathbf{c} \cdot A\mathbf{y} - \mathbf{c} \cdot A\mathbf{c} + \mathbf{b} \cdot \mathbf{y} + \mathbf{b} \cdot \mathbf{c} = -\mathbf{y} \cdot A\mathbf{y} + \tfrac12 \mathbf{b} \cdot \mathbf{c} , $$
because $2\mathbf{c} \cdot A\mathbf{y} = \mathbf{b} \cdot \mathbf{y}$ and $\mathbf{c} \cdot A\mathbf{c} = \frac12 \mathbf{b} \cdot \mathbf{c}$. Here $\frac12 \mathbf{b} \cdot \mathbf{c} = \frac14 \mathbf{b} \cdot A^{-1}\mathbf{b}$. The shift $\mathbf{y} \mapsto \mathbf{y} + \mathbf{c}$ does not change the integral of a positive function over $\mathbb{R}^n$. Indeed, the ball of radius $R$ about $\mathbf{c}$ lies between the balls of radius $R - \lVert \mathbf{c} \rVert$ and $R + \lVert \mathbf{c} \rVert$ about the origin, so the limits over the two families of balls are equal. Now @eq:cov-gauss-rn gives the result.
3. The density is $\varphi(\mathbf{x}) = (2\pi)^{-n/2} (\det\Sigma)^{-1/2} e^{-\mathbf{x} \cdot \Sigma^{-1}\mathbf{x}/2}$. Apply part 2 with $A = \frac12 \Sigma^{-1}$ and $\mathbf{b} = \mathbf{t}$. Then $A^{-1} = 2\Sigma$ and $\sqrt{\det A} = 2^{-n/2} (\det\Sigma)^{-1/2}$, so
$$ \int e^{\mathbf{t} \cdot \mathbf{x}} \varphi(\mathbf{x}) \, d\mathbf{x} = \frac{1}{(2\pi)^{n/2} \sqrt{\det\Sigma}} \cdot \pi^{n/2} \, 2^{n/2} \sqrt{\det\Sigma} \cdot e^{\mathbf{t} \cdot 2\Sigma\mathbf{t}/4} = e^{\mathbf{t} \cdot \Sigma\mathbf{t}/2} . $$
:::

::: solution exr:cov-improper
1. The integrand is positive, so we can take the limit over discs. Over the disc of radius $R$ the integral is $2\pi \int_0^R \frac{r}{(1 + r^2)^p} \, dr = \pi \int_0^{R^2} (1 + s)^{-p} \, ds$. As $R \to \infty$ this is finite exactly when $p > 1$, and then it is $\pi/(p - 1)$.
2. In spherical coordinates the integral over the ball of radius $R$ is $4\pi \int_0^R \frac{\rho^2}{(1 + \rho^2)^p} \, d\rho$. For large $\rho$ the integrand is close to $\rho^{2 - 2p}$, so the integral is finite exactly when $2p - 2 > 1$, that is $p > \frac32$.
3. In polar coordinates $E$ lies in the sector $r \ge 1$, $0 \le \theta \le \frac{\pi}{4}$, because $x \ge 1$ gives $r \ge 1$. It contains the sector $r \ge \sqrt2$, $0 \le \theta \le \frac{\pi}{4}$, because there $x = r\cos\theta \ge \sqrt2 \cdot \frac{\sqrt2}{2} = 1$ and $y \le x$. Over a sector $r \ge a$, $0 \le \theta \le \frac{\pi}{4}$, the integral of $r^{-2p}$ is $\frac{\pi}{4} \int_a^\infty r^{1 - 2p} \, dr$, which is finite exactly when $p > 1$. So the integral over $E$ is finite exactly when $p > 1$.
:::

::: solution exr:cov-ball-monte-carlo
The file `examples/N2/cubature/ball_test.go` computes the table with $N = 10^6$ points in each dimension, and also the dimension 20. The exact values come from @eq:cov-ball-recursion:

```go file=examples/N2/cubature/ball_test.go region=ballvolume
w := 1.0 // omega_0
if n%2 == 1 {
    w = 2 // omega_1
}
for k := 2 + n%2; k <= n; k += 2 {
    w *= 2 * math.Pi / float64(k)
}
return w
```
Its output is pasted below. The columns are $n$, the estimate with its standard error, the exact value, the relative error, and the relative standard error.
```text
n=2   3.1413 +- 0.0016  exact 3.1416  error  -0.0%  se/exact  0.1%
n=4   4.9395 +- 0.0074  exact 4.9348  error  +0.1%  se/exact  0.1%
n=6   5.1301 +- 0.0174  exact 5.1677  error  -0.7%  se/exact  0.3%
n=8   4.0438 +- 0.0319  exact 4.0587  error  -0.4%  se/exact  0.8%
n=10  2.5887 +- 0.0514  exact 2.5502  error  +1.5%  se/exact  2.0%
n=12  1.3189 +- 0.0735  exact 1.3353  error  -1.2%  se/exact  5.5%
n=20  0.0000 +- 0.0000  exact 0.0258  error -100.0%  se/exact  0.0%
```
1. Up to $n = 12$ the errors stay within about two standard errors. The relative standard error grows from 0.1 per cent in the plane to 5.5 per cent in dimension 12. In dimension 20 not one of the $10^6$ points falls in the ball, and the estimate is 0.
2. Each point lands in the ball with the probability $p = \omega_n / 2^n$. The function that is 1 on the ball has the mean $p$ and the variance $p(1 - p)$ on the cube, so the standard error of the estimate is $2^n \sqrt{p(1 - p)/N}$, and the relative standard error is $\sqrt{(1 - p)/(pN)}$. As $p$ falls fast with $n$, this grows. In dimension 12, $p \approx 3.3 \cdot 10^{-4}$ and $\sqrt{1/(pN)} \approx 0.055$, as in the table. In dimension 20, $p \approx 2.5 \cdot 10^{-8}$, and a relative error of 10 per cent needs $N \approx 1/(0.01 \, p) \approx 4 \cdot 10^9$ points. A better method draws the points from a normal distribution, or uses the recursion.
:::

::: solution exr:cov-disc-lean
The proof changes to polar coordinates with `integral_comp_polarCoord_symm`. On the target, the function $p.1 \cdot f(\mathbf{P}(p))$ equals the product of $r \cdot \mathbf{1}_{r < 1}$ and the constant 1, because $(r\cos\theta)^2 + (r\sin\theta)^2 = r^2$. Fubini's theorem for a product, `setIntegral_prod_mul`, splits the integral into $\int_0^1 r \, dr = \frac12$ and the length $2\pi$ of $(-\pi, \pi)$. This file compiles with Mathlib:
```lean
import Mathlib.Analysis.SpecialFunctions.PolarCoord
import Mathlib.MeasureTheory.Integral.Prod
import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic

open MeasureTheory Set Real

/-- The open unit disc in `ℝ × ℝ`, given by `x ^ 2 + y ^ 2 < 1`. -/
def disc : Set (ℝ × ℝ) := {p | p.1 ^ 2 + p.2 ^ 2 < 1}

example : ∫ p : ℝ × ℝ, disc.indicator (fun _ => (1 : ℝ)) p = π := by
  rw [← integral_comp_polarCoord_symm, polarCoord_target]
  have key : ∀ p ∈ Ioi (0 : ℝ) ×ˢ Ioo (-π) π,
      p.1 • disc.indicator (fun _ => (1 : ℝ)) (polarCoord.symm p)
        = (Iio (1 : ℝ)).indicator id p.1 * 1 := by
    rintro ⟨r, θ⟩ ⟨hr, -⟩
    have hr : 0 < r := hr
    have h : (r * cos θ) ^ 2 + (r * sin θ) ^ 2 = r ^ 2 := by
      nlinarith [sin_sq_add_cos_sq θ]
    by_cases h1 : r < 1
    · have : (r * cos θ, r * sin θ) ∈ disc := by
        show (r * cos θ) ^ 2 + (r * sin θ) ^ 2 < 1
        rw [h]; nlinarith
      simp [polarCoord_symm_apply, indicator_of_mem this, h1]
    · have : (r * cos θ, r * sin θ) ∉ disc := by
        show ¬ (r * cos θ) ^ 2 + (r * sin θ) ^ 2 < 1
        rw [h]; nlinarith
      simp [polarCoord_symm_apply, indicator_of_notMem this, h1]
  rw [setIntegral_congr_fun (measurableSet_Ioi.prod measurableSet_Ioo) key,
    Measure.volume_eq_prod,
    setIntegral_prod_mul (fun r : ℝ => (Iio (1 : ℝ)).indicator id r) (fun _ : ℝ => (1 : ℝ))]
  rw [setIntegral_indicator measurableSet_Iio, Ioi_inter_Iio, ← integral_Ioc_eq_integral_Ioo,
    ← intervalIntegral.integral_of_le zero_le_one, integral_id]
  simp [volume_real_Ioo_of_le (by linarith [pi_pos] : -π ≤ π)]
  ring
```
The step `Measure.volume_eq_prod` is needed because the measure on `ℝ × ℝ` is written `volume`, while `setIntegral_prod_mul` is stated for the product measure.
:::

::: solution exr:cov-full-proof
1. Let $M$ bound $|h|$, and let $\varepsilon > 0$. Extend $h$ by 0 to a box $Q$ that contains $D$ in its interior. Since $\partial D$ has content zero, for small $s$ the cubes of the grid that meet $\partial D$ have the total volume less than $\varepsilon$. To see this, cover $\partial D$ by finitely many open boxes of total volume less than $\varepsilon/2$, and take $s$ less than the distance from $\partial D$ to the complement of their union, divided by $\sqrt n$. A cube that meets $D$ either lies in the interior of $D$ or meets $\partial D$. On the cubes in the interior, $h$ is uniformly continuous, so for small $s$ we have $\sup_C h - h \le \varepsilon$ on each of them. So $S_s$ differs from $\int_D h$ by at most $\varepsilon \, v(Q)$ on the interior cubes and by at most $2M\varepsilon$ on the others.
2. A diffeomorphism is a homeomorphism from $U$ onto the open set $V$, so it maps open subsets of $U$ to open sets. Hence it maps the interior of $D$ onto the interior of $\boldsymbol{\Phi}(D)$. The set $\boldsymbol{\Phi}(D)$ is compact, so it is closed, and $\partial \boldsymbol{\Phi}(D) = \boldsymbol{\Phi}(D) \setminus \operatorname{int} \boldsymbol{\Phi}(D) = \boldsymbol{\Phi}(D \setminus \operatorname{int} D) = \boldsymbol{\Phi}(\partial D)$, since $\boldsymbol{\Phi}$ is one to one.
3. By @eq:cov-linear-volume, $v\big( T(C) \big) = |\det T| \, v(C)$. A shift by $\mathbf{p}$ maps each box onto a box with the same side lengths. So it maps a partition of a box onto a partition of the shifted box, with the same lower and upper sums for the shifted indicator function, and the volume does not change.
4. The proof of @thm:change-of-variables in @sec:cov-theorem has three steps, and part 1 fills the one gap. For $f \ge 0$, cover $D$ by the grid cubes $C$ of side $s$. By @lem:cov-near-parallelogram, $\boldsymbol{\Phi}(C)$ lies in $\boldsymbol{\Phi}(\mathbf{c}) + J_{\boldsymbol{\Phi}}(\mathbf{c})(C' - \mathbf{c})$ for the cube $C'$ with the same centre $\mathbf{c}$ and the side $(1 + \varepsilon)s$. By part 3 its volume is at most $(1 + \varepsilon)^n |\det J_{\boldsymbol{\Phi}}(\mathbf{c})| \, v(C)$. Sum $\sup_{\boldsymbol{\Phi}(C)} f$ times this bound over the cubes, and let $s \to 0$ and then $\varepsilon \to 0$. By part 1, applied to $h = (f \circ \boldsymbol{\Phi}) \, |\det J_{\boldsymbol{\Phi}}|$ and the continuity of $\det J_{\boldsymbol{\Phi}}$, this gives @eq:cov-half. The reverse inequality is @eq:cov-half for $\boldsymbol{\Phi}^{-1}$ and the function $(f \circ \boldsymbol{\Phi}) \, |\det J_{\boldsymbol{\Phi}}|$, with the chain rule $\det J_{\boldsymbol{\Phi}^{-1}}(\boldsymbol{\Phi}(\mathbf{u})) \det J_{\boldsymbol{\Phi}}(\mathbf{u}) = 1$. Part 2 and @lem:cov-lipschitz-content-zero show that $\boldsymbol{\Phi}(D)$ is Jordan measurable. For $f$ of any sign, add a constant.
5. The image is $\boldsymbol{\Phi}(D) = [-1, 1]^2$, with the area 4, and $\iint_D |3u^2| \, du \, dv = 2 \cdot 2 = 4$. Cut $D$ into $D_1 = [-1, 0] \times [-1, 1]$ and $D_2 = [0, 1] \times [-1, 1]$. On the interior of each part $u \ne 0$, so $\boldsymbol{\Phi}$ is one to one with $\det J_{\boldsymbol{\Phi}} = 3u^2 \ne 0$, and @cor:cov-boundary gives @eq:cov-formula on $D_1$ and on $D_2$. The images $\boldsymbol{\Phi}(D_1)$ and $\boldsymbol{\Phi}(D_2)$ meet in a segment, which has content zero, so the two formulas add up to the formula on $D$.
:::

::: hint exr:cov-ball-recursion
In part 2, the recursion $I_n = \frac{n-1}{n} I_{n-2}$ comes from integration by parts, as in N1. In part 3, check the two first cases and use induction in steps of 2.
:::

::: hint exr:cov-gaussian-matrix
In part 2, look for a shift $\mathbf{x} = \mathbf{y} + \mathbf{c}$ that removes the term that is linear in $\mathbf{y}$. In part 3, the matrix $A$ is $\frac12 \Sigma^{-1}$.
:::

::: hint exr:cov-improper
For a positive function, the limit over discs or balls gives the integral. For part 3, find two sectors, one inside $E$ and one that contains $E$.
:::

::: hint exr:cov-full-proof
In part 1, a cube that meets $D$ but does not lie in the interior of $D$ meets $\partial D$. In part 2, a diffeomorphism maps open sets onto open sets.
:::
