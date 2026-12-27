---
title: The equation
---

A holomorphic function $f$ on an almost complex manifold $M$ of dimension $2n$ would have to satisfy $df \circ J = i\,df$. These are $2n$ real equations for two real unknowns, which is too much for $n \ge 2$ and a general $J$. For a map from a surface into $M$ the numbers agree: there are $2n$ equations for $2n$ unknowns. Such maps take the place of the parabola of @sec:jhol-opening.

## Holomorphic curves

A map between open sets of $\mathbb{C}$ is *holomorphic* if it is smooth and its derivative at each point commutes with $i$. A *Riemann surface* $\Sigma$ is a surface with an atlas of charts into $\mathbb{C}$ whose changes of charts are holomorphic. So it is a complex manifold of the real dimension $2$. We write $j$ for its almost complex structure and $\zeta = s + it$ for a complex chart, so $j\partial_s = \partial_t$. The bases $(v, jv)$ orient $\Sigma$. The sphere $S^2 = \mathbb{C} \cup \{\infty\}$ is a Riemann surface with the charts $\zeta$ and $1/\zeta$. A Riemann surface with boundary is a part of a Riemann surface that is bounded by smooth curves.

::: definition def:jhol-curve (Pseudoholomorphic curve) {lean="none: Mathlib has no almost complex structures on manifolds"}
Let $(M, J)$ be an almost complex manifold. A **pseudoholomorphic curve** in $M$ is a smooth map $u \colon \Sigma \to M$ from a Riemann surface with
$$ du \circ j = J \circ du . $$ {#eq:jhol-curve}
We also say *$J$-holomorphic curve*, and *$J$-sphere* if $\Sigma = S^2$.
:::

In a chart the equation says $u_t = J(u)\,u_s$, where $u_s$ and $u_t$ are the partial derivatives. The other half, $u_s = -J(u)\,u_t$, follows. For $M = \mathbb{C}^n$ and $J = J_0$ we write $u = f + ig$ with real vectors $f$ and $g$, and get
$$ f_s = g_t , \qquad f_t = -g_s , $$ {#eq:jhol-cauchy-riemann}
the equations of Cauchy and Riemann in each coordinate. So $J_0$-holomorphic curves in $\mathbb{C}^n$ are vectors of holomorphic functions of one variable. For a general $J$ the equation is not linear, because the matrix $J(u)$ depends on the unknown $u$.

If $\varphi \colon \Sigma' \to \Sigma$ is holomorphic, then $u \circ \varphi$ is a $J$-holomorphic curve again. For $\Sigma = S^2$ we can take a *Möbius map* $\varphi(\zeta) = (a\zeta + b)/(c\zeta + d)$ with $ad - bc \ne 0$. So one sphere in $M$ has many parametrizations.

For $J_0$ we need a few facts on functions of one complex variable. They follow from the theorem of Stokes.

::: lemma lem:jhol-power-series (Power series and local form) {lean="none: Mathlib has the power series of a holomorphic function, but this volume gives no tie to it"}
Let $f$ be a holomorphic function on the disc $|\zeta| < R$.

1. We have $f(\zeta) = \sum_{m \ge 0} c_m\zeta^m$, and the series converges absolutely on the disc.
2. If $f$ is not constant, then there are a $k \ge 1$ and a holomorphic $\varphi$ near $0$ with $\varphi(0) = 0$, $\varphi'(0) \ne 0$ and $f = f(0) + \varphi^k$.
:::

::: proof
*Part 1.* For a holomorphic $h$ the form $h \, d\zeta$ is closed, since $d(h \, d\zeta) = (h_t \, dt \wedge ds) + ih_s \, ds \wedge dt = (ih_s - h_t) \, ds \wedge dt = 0$. Let $|\zeta_0| < \rho < R$. We apply Stokes to $h(\zeta) = f(\zeta)/(\zeta - \zeta_0)$ on the disc $|\zeta| \le \rho$ without a small disc of radius $\delta$ around $\zeta_0$. The integral over the small circle is $\int_0^{2\pi} if(\zeta_0 + \delta e^{i\theta}) \, d\theta$. It tends to $2\pi if(\zeta_0)$ for $\delta \to 0$. So
$$ f(\zeta_0) = \frac{1}{2\pi i}\int_{|\zeta| = \rho} \frac{f(\zeta)}{\zeta - \zeta_0} \, d\zeta , \qquad \frac{1}{\zeta - \zeta_0} = \sum_{m \ge 0} \frac{\zeta_0^m}{\zeta^{m + 1}} . $$ {#eq:jhol-cauchy}
The geometric series converges uniformly on the circle, and we may integrate term by term. The coefficients $c_m$ are the derivatives of $f$ at $0$ divided by $m!$, so they do not depend on $\rho$.

*Part 2.* Since $f$ is not constant, some $c_m$ with $m \ge 1$ is not $0$. Let $k$ be the least such $m$. Then $f - f(0) = \zeta^kh$ with a power series $h$ and $h(0) = c_k \ne 0$. The map $w \mapsto w^k$ has the derivative $kw^{k - 1} \ne 0$ at a $k$-th root of $c_k$. By the inverse function theorem (@thm:tgt-inverse-function) it has a smooth inverse near $c_k$, and the inverse is holomorphic, because its derivative is the inverse of a complex multiplication. So $h = h_1^k$ near $0$, and $\varphi = \zeta h_1$.
:::

Two consequences are important. Let $f$ be a nonconstant holomorphic function on a connected $\Sigma$. The set of the points near which $f$ is constant is open, and by part 2 it is closed. So it is empty, and $f$ has the form of part 2 near each point. Hence the points where $f$ takes a given value are isolated, and $f$ is an open map, since $w \mapsto w^k$ is one.

## Energy

Let $J$ be compatible with $\omega$, and measure vectors in $M$ by $g_J$. For a smooth map $u \colon \Sigma \to M$ of a compact Riemann surface, with or without boundary, the *energy* is
$$ E(u) = \frac12\int_\Sigma \big( |u_s|^2 + |u_t|^2 \big) \, ds \, dt . $$ {#eq:jhol-energy}
In a new complex chart the pair $(u_s, u_t)$ is multiplied by a rotation matrix and a factor $c$, and $ds \, dt$ is multiplied by $c^{-2}$. So the density $\frac12(|u_s|^2 + |u_t|^2) \, ds \, dt$ is the same in all charts, and the integral over $\Sigma$ makes sense. It is $\frac12\int |du|^2$ for each metric on $\Sigma$ for which $j$ is a rotation, but it does not depend on this metric.

For each closed 2-form $\theta$ on $M$ and a closed surface $\Sigma$ the number $\int_\Sigma u^*\theta$ depends only on the class of $\theta$ in $H^2(M)$, by Stokes. We call the linear map $[\theta] \mapsto \int_\Sigma u^*\theta$ the *class* $[u]$ of $u$. By the theorem of de Rham (@thm:drc-de-rham) it is the image of $\Sigma$ in the homology of $M$ with real coefficients. Homotopic maps have the same class (@thm:drc-homotopy-invariance). For $A = [u]$ we write $\omega(A) = \int_\Sigma u^*\omega$.

::: proposition prop:jhol-energy (Energy and symplectic area) {lean="none: Mathlib has no symplectic manifolds and no integration of forms on them"}
Let $J$ be compatible with $\omega$, let $\Sigma$ be a compact Riemann surface, with or without boundary, and let $u \colon \Sigma \to M$ be smooth. Then
$$ E(u) = \int_\Sigma u^*\omega + \frac12\int_\Sigma \big| u_s + Ju_t \big|^2 \, ds \, dt . $$ {#eq:jhol-energy-identity}
So $E(u) \ge \int_\Sigma u^*\omega$, with equality exactly if $u$ is $J$-holomorphic. The energy of a $J$-holomorphic curve on a closed $\Sigma$ is $\omega([u])$ and depends only on its class.
:::

::: proof
Since $J$ keeps lengths, $|u_s + Ju_t|^2 = |u_s|^2 + |u_t|^2 + 2g_J(u_s, Ju_t)$. The last term is $2\omega(u_s, J^2u_t) = -2\omega(u_s, u_t)$. So $\frac12(|u_s|^2 + |u_t|^2) = \omega(u_s, u_t) + \frac12|u_s + Ju_t|^2$ at each point, and we integrate. The second integral is $0$ exactly if $u_s = -Ju_t$ everywhere, and this is @eq:jhol-curve.
:::

Among all maps of a closed Riemann surface in one class, the holomorphic ones have the least energy. All of them have the same energy, for each compatible $J$. This bound on the energy is the reason for the success of the theory: the area of a whole family of curves is known before one has found any of them.

::: corollary cor:jhol-constant (Curves without area) {lean="none: Mathlib has no symplectic manifolds"}
Let $\omega$ tame $J$, let $\Sigma$ be a closed connected Riemann surface, and let $u \colon \Sigma \to M$ be $J$-holomorphic. If $\int_\Sigma u^*\omega = 0$, then $u$ is constant. In particular, if $\omega$ is exact, each such $u$ is constant.
:::

::: proof
We have $\omega(u_s, u_t) = \omega(u_s, Ju_s) \ge 0$, and this is $0$ only where $u_s = 0$. If the integral is $0$, then $u_s = 0$ and $u_t = Ju_s = 0$ everywhere. So $u$ is constant on the connected $\Sigma$. If $\omega = d\beta$, then $\int_\Sigma u^*\omega = \int_\Sigma d(u^*\beta) = 0$.
:::

So in $\mathbb{R}^{2n}$ with a structure that $\omega_0$ tames there is no closed holomorphic curve that is not constant. Closed curves need a manifold in which $\omega$ is not exact, such as $\mathbb{C}P^n$.

::: example ex:jhol-rational (Rational maps of the sphere)
Let $P$ and $Q$ be polynomials without a common zero, and let $d \ge 1$ be the larger of their degrees. The map $R = P/Q$ from $S^2 = \mathbb{C}P^1$ to itself is holomorphic, also at $\infty$ and at the zeros of $Q$. The form $\omega_{\mathrm{FS}}$ has the area $\pi$ on $\mathbb{C}P^1$. So the energy of $R$ is $\pi\deg R$ (@def:drc-degree).

We compute the degree as a count (@prop:drc-degree-count). Let $w$ be a regular value of $R$, different from $\infty$ and $R(\infty)$. The solutions of $R(\zeta) = w$ are the zeros of $P - wQ$. This polynomial has the degree $d$, since a lower degree would mean $R(\infty) = w$. Its zeros are simple, because $w$ is a regular value, so there are $d$ of them. At each of them $dR$ is the multiplication by a complex number, and its determinant is positive. So $\deg R = d$, and
$$ E(R) = d\,\pi . $$ {#eq:jhol-rational-energy}
:::

The program computes this energy without the formula. A curve in $\mathbb{C}P^n$ is given by $u = [u_0 : \dots : u_n]$, and the Fubini-Study area of a small square is the sum of the $|u_iu_j' - u_ju_i'|^2$ for $j < i$, divided by $|u|^4$. For three rational maps of the degrees $3$, $2$ and $3$ the test finds $d\pi$ up to $10^{-6}$.

```go file=examples/G16/curves/curves.go region=energy
// Density is the Fubini-Study area of the curve [u] in the projective space, for a unit of area of the variable z.
func Density(u Curve, z complex128) float64 {
    f, df := u(z)
    sum := 0.0
    for i := range f {
        for j := 0; j < i; j++ {
            sum += norm2([]complex128{f[i]*df[j] - f[j]*df[i]})
        }
    }
    return sum / (norm2(f) * norm2(f))
}

// Energy integrates the density over the ring e^a < |z| < e^b, with the variable log|z| for the radius.
func Energy(u Curve, a, b float64) float64 {
    density := func(z complex128) float64 { return Density(u, z) }
    return simpson(a, b, steps, func(s float64) float64 {
        r := math.Exp(s)
        return r * r * circle(r, density)
    })
}
```

::: check chk:jhol-equation
1. For which numbers $a$ and $b$ is $u(\zeta) = a\zeta + b\bar\zeta$ a $J_0$-holomorphic curve in $\mathbb{C}$? Compute $E(u)$ and $\int u^*\omega_0$ on the unit disc.
2. Let $u$ be a closed $J$-holomorphic curve for a compatible $J$. What is the energy of $u \circ \varphi$ for a holomorphic map $\varphi$ of the degree $d$ between closed connected Riemann surfaces?
3. Is there a nonconstant $J$-sphere in the cotangent bundle $T^*Q$ for a structure $J$ that $\omega$ tames?
:::
