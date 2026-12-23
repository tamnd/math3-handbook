---
title: Spherical means
---

## From space to a line

For $n \ge 2$ the operator $\partial_t^2 - \Delta$ is not a product of two transport operators as in @eq:pwv-factors. Poisson's idea is to look at the solution from one point $x$ and to forget directions. We take the [[spherical-mean]] of $u(\cdot, t)$ over the sphere of radius $r$ around $x$,
$$ M_u(x, r, t) = \frac{1}{n\omega_n} \int_{S^{n-1}} u(x + rz, t) \, d\sigma(z) . $$ {#eq:pwv-mean}
For $r > 0$ this is @def:plp-spherical-mean for the function $u(\cdot, t)$. The integral makes sense for all real $r$. It is even in $r$, since $\sigma$ does not change under $z \mapsto -z$. For $r = 0$ it is $u(x, t)$. So if we know the mean for small $r$, we know the solution at $x$ (@fig:pwv-spherical-means).

::: figure fig:pwv-spherical-means {fig=n9-pwv-spherical-means width=0.85}
(a) The spheres $\partial B(x, r)$ around a fixed point $x$, here with $r = \frac12, 1, \frac32$. (b) The mean of $w(y) = \cos y_1$ in $\mathbb{R}^3$ over the sphere of radius $r$ around $x = 0$. It is $\frac{\sin r}{r}$, an even function of $r$ with the value $w(0) = 1$ at $r = 0$.
:::

::: proposition prop:pwv-epd (Equation of Euler, Poisson and Darboux) {lean="none: Mathlib has no spherical means in R^n with their derivative in the radius"}
Let $n \ge 2$ and $x \in \mathbb{R}^n$.

1. Let $w \in C^k(\mathbb{R}^n)$ with $k \ge 2$. Then $M(x, r) = \frac{1}{n\omega_n} \int_{S^{n-1}} w(x + rz) \, d\sigma(z)$ is of class $C^k$ on $\mathbb{R}^n \times \mathbb{R}$. We have $M(x, 0) = w(x)$, $M_r(x, 0) = 0$ and $M_{rr}(x, 0) = \frac1n \Delta w(x)$. For $r \ne 0$
$$ \Delta_x M = M_{rr} + \frac{n - 1}{r} M_r . $$ {#eq:pwv-darboux}
As $r \to 0$, the right side tends to $\Delta w(x)$.
2. Let $u$ be of class $C^2$ on $\mathbb{R}^n \times [0, T]$ with $u_{tt} = \Delta u$, $u(\cdot, 0) = g$ and $u_t(\cdot, 0) = h$. Then $M(r, t) = M_u(x, r, t)$ is of class $C^2$ on $\mathbb{R} \times [0, T]$ with $M(0, t) = u(x, t)$ and $M_r(0, t) = 0$. For $r \ne 0$
$$ M_{tt} = M_{rr} + \frac{n - 1}{r} M_r , \qquad M(r, 0) = M_g(x, r) , \quad M_t(r, 0) = M_h(x, r) . $$ {#eq:pwv-epd}
At $r = 0$ the equation holds with $\frac{n-1}{r} M_r$ replaced by its limit $(n - 1) M_{rr}(0, t)$.
:::

::: proof
*Regularity.* The derivatives of $w(x + rz)$ in $x$ and $r$ up to the order $k$ are continuous in $(x, r, z)$. For $(x, r)$ in a bounded set they are bounded, since $z$ runs through the compact sphere. The measure $\sigma$ is finite. So by @thm:mct-parameter-derivative and @thm:mct-parameter-continuity we may differentiate $k$ times under the integral, and the derivatives of $M$ are continuous. This includes $r = 0$. In part 2 the same argument applies to $u(x + rz, t)$ as a function of $(r, t)$.

*The point $r = 0$.* Here $M(x, 0) = w(x)$. The derivative $M_r(x, 0)$ is the mean of $\nabla w(x) \cdot z$, which is $0$ because $z \mapsto -z$ changes its sign. The derivative $M_{rr}(x, 0)$ is the mean of $\sum_{i,j} w_{x_i x_j}(x) z_i z_j$. For $i \ne j$ the mean of $z_i z_j$ is $0$, by the reflection $z_i \mapsto -z_i$. By symmetry the means of $z_1^2, \dots, z_n^2$ are equal, and their sum is $1$. So each one is $\frac1n$, and $M_{rr}(x, 0) = \frac1n \Delta w(x)$. Since $M_r(x, 0) = 0$, the quotient $\frac1r M_r$ tends to $M_{rr}(x, 0)$ as $r \to 0$. Hence the right side of @eq:pwv-darboux tends to $\frac1n \Delta w + \frac{n-1}{n} \Delta w = \Delta w(x)$.

*The equation.* Both sides of @eq:pwv-darboux are even in $r$, so let $r > 0$. By @lem:plp-mean-derivative and polar coordinates (@thm:cvar-polar)
$$ r^{n-1} M_r(x, r) = \frac{1}{n\omega_n} \int_{B(x, r)} \Delta w \, dy = \int_0^r s^{n-1} M_{\Delta w}(x, s) \, ds . $$ {#eq:pwv-flux}
The integrand is continuous in $s$. We differentiate in $r$ and get $(r^{n-1} M_r)_r = r^{n-1} M_{\Delta w}$, that is, $M_{rr} + \frac{n-1}{r} M_r = M_{\Delta w}$. Differentiation in $x$ under the integral gives $\Delta_x M = M_{\Delta w}$. This proves part 1. For part 2 use @eq:pwv-flux with $w = u(\cdot, t)$ at a fixed time. Then $M_{\Delta u} = M_{u_{tt}} = M_{tt}$, where the last step is differentiation in $t$ under the integral.
:::

## Three dimensions

For $n = 3$ the equation @eq:pwv-epd becomes the equation of a string.

::: corollary cor:pwv-string (The function $rM$ in three dimensions) {lean="none: needs the Euler-Poisson-Darboux equation for spherical means, which Mathlib does not have"}
Let $n = 3$, and let $u$ and $M$ be as in part 2 of @prop:pwv-epd. Then $v(r, t) = rM(r, t)$ is of class $C^2$ on $\mathbb{R} \times [0, T]$ and odd in $r$. It satisfies
$$ v_{tt} = v_{rr} , \qquad v(r, 0) = rM_g(x, r) , \quad v_t(r, 0) = rM_h(x, r) , \qquad v_r(0, t) = u(x, t) . $$ {#eq:pwv-radial-string}
:::

::: proof
We have $v_r = M + rM_r$ and $v_{rr} = 2M_r + rM_{rr} = r\big( M_{rr} + \frac2r M_r \big) = rM_{tt} = v_{tt}$ for $r \ne 0$. At $r = 0$ both $v_{rr} = 2M_r$ and $v_{tt}$ are $0$. The value $v_r(0, t)$ is $M(0, t) = u(x, t)$.
:::

::: example ex:pwv-plane-mean (A standing wave in space)
The function $u(y, t) = \cos y_1 \cos t$ solves $u_{tt} = \Delta u$ in $\mathbb{R}^3$. Its mean over $\partial B(0, r)$ is $\frac{\sin r}{r} \cos t$, since the mean of a function of $z_1$ over the unit sphere in $\mathbb{R}^3$ is $\frac12 \int_{-1}^1 \dots \, dz_1$. So $v = \sin r \cos t$. This is the standing wave of @ex:pwv-standing, and $v_r(0, t) = \cos t = u(0, t)$.
:::

The trick works because $\frac{n-1}{r}$ is $\frac2r$ for $n = 3$. For $n = 2$ no power of $r$ turns @eq:pwv-epd into the equation of a string. For $n = 5$ a combination of $rM$ and $r^2 M_r$ does it (@exr:pwv-five).

::: check chk:pwv-spherical-means
1. Let $w(y) = |y|^2$ in $\mathbb{R}^n$. Find $M(x, r)$ and check @eq:pwv-darboux.
2. Why is $M_r(x, 0) = 0$, although $\nabla w(x)$ need not be $0$?
3. The function $M = \frac{F(r - t)}{r}$ solves the equation of @eq:pwv-epd for $n = 3$ and $r > 0$. Let it be the mean of a solution $u$ of class $C^2$ on $\mathbb{R}^3 \times [0, T]$. Show that $F = 0$ on $[-T, 0]$.
:::
