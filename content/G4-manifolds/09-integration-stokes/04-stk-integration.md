---
title: Integration of forms
---

Chapter 8 pulled the form $\eta = x \, dy$ on the unit circle back by $c(t) = (\cos t, \sin t)$ and found $c^*\eta = \cos^2 t \, dt$, whose integral over one period is $\pi$. That number does not depend on the parametrization, as long as it runs counterclockwise. If it runs clockwise, the number is $-\pi$. In this section the integral of a top form over an oriented manifold is defined in this way, chart by chart, and glued by a partition of unity.

## In one chart

On an open set $U$ of $\mathbb{R}^n$ or of $\mathbb{H}^n$, an $n$-form is $\omega = f \, dx^1 \wedge \dots \wedge dx^n$ for one function $f$. If $\omega$ has compact support, put $\int_U \omega = \int_U f$, the integral of N2. Let $G \colon U' \to U$ be a diffeomorphism. Then $G^*\omega = (f \circ G) \det(dG) \, dy^1 \wedge \dots \wedge dy^n$ by @prop:dfm-top-pullback, and @thm:change-of-variables has the factor $|\det dG|$. So
$$ \int_{U'} G^*\omega = \pm \int_U \omega , $$ {#eq:stk-change-sign}
with $+$ if $\det dG > 0$ on $U'$ and $-$ if $\det dG < 0$ on $U'$. The integral of a form is the integral of a function with a sign that records the orientation. For the circle, the chart $t \mapsto c(t)$ and the chart $t \mapsto c(-t)$ give $\pi$ and $-\pi$.

## On a manifold

::: definition def:stk-integral (Integral of a form) {lean="none: Mathlib has no integral of a differential form over a manifold"}
Let $M$ be an oriented manifold of dimension $n$, with or without boundary, and let $\omega$ be an $n$-form on $M$ with compact support.

1. If $\operatorname{supp} \omega$ lies in the domain $U$ of a chart $x$ that is positive or negative, with the sign $\epsilon = \pm 1$, then $\int_M \omega = \epsilon \int_{x(U)} (x^{-1})^*\omega$.
2. In general, take an atlas $\{(U_\alpha, x_\alpha)\}$ of charts that are positive or negative and a partition of unity $\{\rho_\alpha\}$ with $\operatorname{supp} \rho_\alpha \subseteq U_\alpha$, and put
$$ \int_M \omega = \sum_\alpha \int_M \rho_\alpha \, \omega . $$ {#eq:stk-integral-sum}

This number is the **integral of a differential form** $\omega$ over $M$. For $n = 0$, $\int_M f$ is the sum of $\pm f(p)$ over the points, with their signs.
:::

The sum in @eq:stk-integral-sum is finite: the compact set $\operatorname{supp} \omega$ meets only finitely many of the supports of the $\rho_\alpha$, since they form a locally finite family. Each term is an integral in one chart, by part 1. @fig:stk-partition-integral shows the sum for the area form of $S^2$ and two stereographic charts.

::: theorem thm:stk-integral-well-defined (The integral is well defined) {lean="none: the statement uses the integral of a form over a manifold, which this library has not defined yet"}
The integral of @def:stk-integral does not depend on the choice of the charts and of the partition of unity. It is linear in $\omega$, and $\int_{-M} \omega = -\int_M \omega$. If $F \colon N \to M$ is a diffeomorphism that preserves the orientation, then $\int_N F^*\omega = \int_M \omega$. If $\omega$ is a nonnegative multiple of a positive volume form, then $\int_M \omega \ge 0$, and $\int_M \omega > 0$ if the multiple is positive at some point.
:::

::: proof
In part 1 of the definition, let $y$ be a second chart on $V \supseteq \operatorname{supp} \omega$, with the sign $\epsilon'$. The transition $G = x \circ y^{-1}$ has $\det dG$ of the sign $\epsilon \epsilon'$, and $(y^{-1})^*\omega = G^*(x^{-1})^*\omega$ on $y(U \cap V)$. Both forms have their support in the images of $U \cap V$, so @eq:stk-change-sign with the sign $\epsilon \epsilon'$ gives $\epsilon' \int (y^{-1})^*\omega = \epsilon \int (x^{-1})^*\omega$.

Let $\{\sigma_\beta\}$ be a second partition of unity for a second such atlas. Each product $\rho_\alpha \sigma_\beta \omega$ has compact support in one chart of each atlas, and only finitely many are not $0$. By part 1 and linearity in one chart,
$$ \sum_\alpha \int_M \rho_\alpha \omega = \sum_\alpha \sum_\beta \int_M \rho_\alpha \sigma_\beta \omega = \sum_\beta \int_M \sigma_\beta \omega . $$
Linearity follows from the linearity in each chart. A positive chart of $M$ is a negative chart of $-M$, and the reverse, so each sign $\epsilon$ changes, and so does each term. If $F$ preserves the orientation, then $x \circ F$ is a chart of $N$ with the same sign as $x$, for each chart $x$ of $M$. The functions $\rho_\alpha \circ F$ form a partition of unity for these charts. The integrals in the charts $x \circ F$ of $F^*(\rho_\alpha \omega)$ and in $x$ of $\rho_\alpha \omega$ are the same integral. Last, in a chart with the sign $\epsilon$, a nonnegative multiple of a positive volume form has a coefficient $f$ with $\epsilon f \ge 0$. If the multiple is positive at $p$, take $\alpha$ with $\rho_\alpha(p) > 0$. The term of $\rho_\alpha \omega$ integrates a continuous function $\epsilon \rho_\alpha f \ge 0$ that is positive on an open set, so the term is positive.
:::

## Sets of measure zero

The spherical coordinates cover the sphere except for a closed half circle. A chart need not cover everything, as long as what it misses is thin. A closed set $K \subseteq M$ has measure zero if $x(K \cap U)$ has measure zero in each chart $(U, x)$, for example a compact piece of a submanifold of lower dimension.

::: lemma lem:stk-null-sets (Charts that miss a set of measure zero) {lean="none: the statement uses the integral of a form over a manifold, which this library has not defined yet"}
Let $(U, x)$ be a positive chart of an oriented manifold $M$ such that $K = M \setminus U$ has measure zero. Then $\int_M \omega = \int_{x(U)} (x^{-1})^*\omega$ for each $n$-form $\omega$ with compact support, where the right side may be an improper integral that converges absolutely.
:::

::: proof
Take the sum @eq:stk-integral-sum. In each chart $x_\alpha$, the set $x_\alpha(K \cap U_\alpha)$ has measure zero, so the term $\int_M \rho_\alpha \omega$ is the integral over the image of $U_\alpha \setminus K = U_\alpha \cap U$. On $U_\alpha \cap U$ change to the chart $x$, by @eq:stk-change-sign. The sum of the terms is then the integral over $x(U)$ of $(x^{-1})^*(\sum_\alpha \rho_\alpha \omega) = (x^{-1})^*\omega$.
:::

::: proposition prop:stk-sphere-area (The area of the sphere) {lean="none: the statement uses the integral of a form over a manifold, which this library has not defined yet"}
The area form $\omega$ of $S^2$ (@eq:dfm-area-form) has $\int_{S^2} \omega = 4\pi$ for the outward orientation.
:::

::: proof
The spherical chart $(\varphi, \theta) \in (0, \pi) \times (0, 2\pi)$ is positive, and it misses a closed half circle, which has measure zero. In it $\omega = \sin\varphi \, d\varphi \wedge d\theta$ (@eq:dfm-area-spherical). By @lem:stk-null-sets,
$$ \int_{S^2} \omega = \int_0^{2\pi} \int_0^\pi \sin\varphi \, d\varphi \, d\theta = 2\pi \cdot 2 = 4\pi . $$
:::

The chart $\varphi_N$ gives the same number with more work. It misses only the north pole, it is negative, and @eq:dfm-area-stereo gives $\int_{S^2} \omega = -\int_{\mathbb{R}^2} \big(-4(1 + u^2 + v^2)^{-2}\big) \, du \, dv = 2\pi \int_0^\infty 4 r (1 + r^2)^{-2} \, dr = 4\pi$.

::: figure fig:stk-partition-integral {fig=g4-stk-partition-integral width=1.0}
The integral as a sum over charts. (a) The sphere with the function $\rho_N$ of the partition of unity, $1$ below $z = -1/2$ and $0$ above $z = 1/2$, as a shading. (b) The size of the integrand of $\rho_N \omega$ in the chart $\varphi_N$ as a shading, supported in the disc $u^2 + v^2 \le 3$. (c) The same integrand times $r$, against $r = \sqrt{u^2 + v^2}$. The area under the curve is $1$, so the part of $\rho_N \omega$ is $2\pi$. The part of $\rho_S \omega$ in $\varphi_S$ is the same by the symmetry $z \mapsto -z$, and the sum is $4\pi$.
:::

::: proposition prop:stk-torus-area (The area of the torus) {lean="none: the statement uses the integral of a form over a manifold, which this library has not defined yet"}
Let $T$ be the torus of revolution with the radii $R > r > 0$, the image of $\psi(u, v) = \big((R + r\cos v)\cos u, \ (R + r\cos v)\sin u, \ r\sin v\big)$, with the outward normal $N$. Its area form $\mu = (i_N \, dx \wedge dy \wedge dz)|_T$ has $\int_T \mu = 4\pi^2 R r$.
:::

::: proof
The partial derivatives give $\psi_u \times \psi_v = r(R + r\cos v) N$ with $R + r\cos v > 0$. So $\psi^*\mu = \det(N, \psi_u, \psi_v) \, du \wedge dv = N \cdot (\psi_u \times \psi_v) \, du \wedge dv = r(R + r\cos v) \, du \wedge dv$, and the chart on $(0, 2\pi)^2$ is positive. It misses two circles. By @lem:stk-null-sets, $\int_T \mu = \int_0^{2\pi}\!\int_0^{2\pi} r(R + r\cos v) \, du \, dv = 4\pi^2 R r$.
:::

## Integrals over submanifolds

A $k$-form $\omega$ on a manifold $N$ can be integrated over an oriented compact $k$-dimensional submanifold $S \subseteq N$, with or without boundary: put $\int_S \omega = \int_S \iota^*\omega$ for the inclusion $\iota$. For a curve in $\mathbb{R}^n$ this is the line integral of N2, and for a surface in $\mathbb{R}^3$ it is the flux of N2, since both are integrals of a pullback in a positive chart. For the angle form $d\theta$ of @prop:dfm-angle-form, the chart $c(t)$ on $(0, 2\pi)$ misses one point and pulls $d\theta$ back to $dt$, so
$$ \int_{S^1} d\theta = 2\pi . $$ {#eq:stk-angle-integral}
The torus $T^2$ with the form $d\theta \wedge d\varphi$ of its angles gives $\int_{T^2} d\theta \wedge d\varphi = 4\pi^2$ in the same way.

## Integrals by computer

Charts and a partition of unity also give a method of computation. Each term of @eq:stk-integral-sum is an integral of a smooth function with compact support in $\mathbb{R}^n$, which a quadrature rule computes well.

::: algorithm alg:stk-integrate (The integral of a 2-form over $S^2$ by charts)
Input: a vector field $F$ on $\mathbb{R}^3$, which stands for the $2$-form $\Phi_F = F_1 \, dy \wedge dz + F_2 \, dz \wedge dx + F_3 \, dx \wedge dy$; the number of panels and of Gauss-Legendre nodes.

1. Let $\rho_S = h(z + 1/2)$ and $\rho_N = 1 - \rho_S$, with the smooth step $h$ of @eq:pou-step on $[0, 1]$. Then $\rho_N$ vanishes for $z \ge 1/2$, and $\rho_S$ for $z \le -1/2$.
2. In the chart $\varphi_N$, the support of $\rho_N$ is the disc $u^2 + v^2 \le 3$. Integrate $\rho_N \, F(\psi) \cdot (\psi_u \times \psi_v)$ over it in polar coordinates, where $\psi = \varphi_N^{-1}$, and multiply by the sign $-1$ of the chart.
3. Do the same for $\rho_S$ in the chart $\varphi_S$, with the sign $+1$.

Output: the two parts and their sum, $\int_{S^2} \Phi_F$.
:::

```go file=examples/G4/integrate/integrate.go region=chart
// ChartPart is the integral of rho * Phi_F over S^2 in the chart from the pole s, where rho is the function of the
// partition of unity that vanishes near that pole. The support lies in the disc u^2 + v^2 <= 3, which the
// computation covers in polar coordinates. The sign of the chart is applied.
func ChartPart(F Field, s float64, m, n int) float64 {
    rho := func(p Vec) float64 {
        if s > 0 {
            return 1 - RhoSouth(p)
        }
        return RhoSouth(p)
    }
    sg := StereoSign(s)
    return sg * Quad2(func(r, t float64) float64 {
        u, v := r*math.Cos(t), r*math.Sin(t)
        p, pu, pv := Stereo(s, u, v)
        return rho(p) * F(p).Dot(Cross(pu, pv)) * r
    }, 0, math.Sqrt(3), 0, 2*math.Pi, m, n)
}

// SphereIntegral is the integral of Phi_F over S^2 with the outward orientation, as the sum of the two chart parts
// (alg:stk-integrate). It returns the total and the parts from the north and the south charts.
func SphereIntegral(F Field, m, n int) (total, north, south float64) {
    north, south = ChartPart(F, 1, m, n), ChartPart(F, -1, m, n)
    return north + south, north, south
}
```

For $F(p) = p$, $\Phi_F$ restricts to the area form, and the program returns the two parts $2\pi$ and $2\pi$ and the sum $4\pi$ to $10^{-10}$. For $F = \operatorname{curl} G$ of a random polynomial field $G$, the sum is $0$ to $10^{-10}$, as @sec:stk-stokes predicts. The torus of @prop:stk-torus-area needs one chart, and the program returns $4\pi^2 R r$.

::: check chk:stk-integration
1. Compute $\int_{S^1} (x \, dy - y \, dx)$ with the chart $c(t)$, and then with the clockwise chart $c(-t)$.
2. Let $\omega = dx \wedge dy$ on the unit disc with the standard orientation, and $G(r, t) = (r\cos t, r\sin t)$ on $(0, 1) \times (0, 2\pi)$. Use @eq:stk-change-sign and @lem:stk-null-sets to find $\int \omega$.
3. Why does the definition need $\omega$ to have compact support? Give a form on $\mathbb{R}$ for which the sum @eq:stk-integral-sum has infinitely many terms that are not $0$.
:::
