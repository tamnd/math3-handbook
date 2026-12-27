---
title: The circle, and square-integrable densities
---

## The circle

Let $\Gamma$ be the unit circle with $\gamma(s) = e^{is}$. For $n \ge 0$ the function $\tau^n$ is the boundary value of $z^n$ in $D$. For $n < 0$ it is the boundary value of $z^n$ in the outside, with the limit 0 at $\infty$. So by @thm:plem-boundary-values
$$ S e^{ins} = \begin{cases} e^{ins} & \text{if } n \ge 0 , \\ -e^{ins} & \text{if } n < 0 . \end{cases} $$ {#eq:plem-circle}
Here we write functions on the circle as functions of $s$. On Fourier series $S$ acts as a multiplier with the values 1 and $-1$. It does not change the $L^2$ norm, and this will give us the $L^2$ theory. First we write $S$ with the parameter. For $\tau = e^{i\sigma}$ and $t = e^{is}$
$$ \frac{d\tau}{\tau - t} = \frac{i e^{i\sigma}}{e^{i\sigma} - e^{is}} \, d\sigma = \frac{i e^{i(\sigma - s)/2}}{e^{i(\sigma - s)/2} - e^{-i(\sigma - s)/2}} \, d\sigma = \frac12 \left( \cot \frac{\sigma - s}{2} + i \right) d\sigma . $$ {#eq:plem-cot}
The function $\cot \frac{\sigma - s}{2}$ is the **Hilbert kernel**. It is periodic and odd in $\sigma - s$, and near 0 it is like $\frac{2}{\sigma - s}$.

::: proposition prop:plem-hilbert-kernel (The Hilbert kernel) {lean="none: Mathlib has no principal value integrals"}
Let $f(\sigma) = \varphi(\gamma(\sigma))$ with $\varphi \in C^\alpha(\Gamma)$, $0 < \alpha \le 1$. Principal values are taken with the gap $|\sigma - s| \le \varepsilon$.

1. On the unit circle
$$ (S\varphi)(e^{is}) = \frac{1}{2\pi i} \operatorname{PV} \int_{-\pi}^\pi f(\sigma) \cot \frac{\sigma - s}{2} \, d\sigma + \frac{1}{2\pi} \int_{-\pi}^\pi f(\sigma) \, d\sigma . $$ {#eq:plem-circle-kernel}
2. For each closed curve $\Gamma$ of class $C^2$ the function
$$ w(s, \sigma) = \frac{\gamma'(\sigma)}{\gamma(\sigma) - \gamma(s)} - \frac12 \cot \frac{\sigma - s}{2} $$ {#eq:plem-difference-kernel}
has a continuous extension to $\mathbb{R}^2$. It has the period $2\pi$ in both variables, and $w(s, s) = \frac{\gamma''(s)}{2 \gamma'(s)}$. So
$$ (S\varphi)(\gamma(s)) = \frac{1}{2\pi i} \operatorname{PV} \int_{-\pi}^\pi f(\sigma) \cot \frac{\sigma - s}{2} \, d\sigma + \frac{1}{\pi i} \int_{-\pi}^\pi w(s, \sigma) f(\sigma) \, d\sigma . $$ {#eq:plem-curve-kernel}
:::

::: proof
By @prop:plem-principal-value the gap in the parameter gives the same principal value as the gap in the distance. So part 1 is @eq:plem-cot, and @eq:plem-curve-kernel is @eq:plem-difference-kernel. It remains to show that $w$ is continuous.

Put $u = \sigma - s$ and $q(s, u) = \int_0^1 \gamma'(s + \theta u) \, d\theta$, so that $\gamma(\sigma) - \gamma(s) = u \, q(s, u)$. The derivative of this formula with respect to $u$ is $\gamma'(\sigma) = q + u \, \partial_u q$ with $\partial_u q(s, u) = \int_0^1 \theta \, \gamma''(s + \theta u) \, d\theta$. Hence for $0 < |u| < 2\pi$
$$ w(s, \sigma) = \frac{q + u \, \partial_u q}{u \, q} - \frac12 \cot \frac u2 = \frac{\partial_u q(s, u)}{q(s, u)} - \left( \frac12 \cot \frac u2 - \frac1u \right) . $$
The functions $q$ and $\partial_u q$ are continuous, since $\gamma''$ is continuous, and $q \ne 0$ for $|u| < 2\pi$. The last bracket is a continuous function of $u$ for $|u| < 2\pi$ with the value 0 at 0. So $w$ is continuous for $|\sigma - s| < 2\pi$, with $w(s, s) = \frac{\gamma''(s)/2}{\gamma'(s)}$. By the period this holds everywhere.
:::

So two derivatives of $\gamma$ are enough to make the difference of $S$ and the operator of the circle an operator with a continuous kernel.

::: example ex:plem-ellipse-kernel (The ellipse)
Let $\gamma(s) = 2 \cos s + i \sin s = \frac32 e^{is} + \frac12 e^{-is}$. With $v = e^{is}$ and $w_1 = e^{i\sigma}$ we have $\gamma(\sigma) - \gamma(s) = (w_1 - v) \big( \frac32 - \frac{1}{2 v w_1} \big)$ and $\gamma'(\sigma) = i \big( \frac32 w_1 - \frac{1}{2w_1} \big)$. A short computation gives
$$ w(s, \sigma) = \frac i2 + \frac{i}{3 e^{i(s + \sigma)} - 1} . $$
The first term is the one of the circle. The second one is the effect of the shape (@fig:plem-cot). Its modulus is at most $\frac12$, while the Hilbert kernel is not bounded.
:::

::: figure fig:plem-cot {fig=n24-plem-cot width=0.95}
Left: the kernel $\frac12 \cot \frac u2$ of the circle over $u = \sigma - s$. Right: the real and the imaginary part of the difference $\frac{i}{3 e^{i(s + \sigma)} - 1}$ between the ellipse and the circle, for $s = 1$ and in another scale.
:::

## A quadrature rule

A principal value with an odd singularity is easy to compute on nodes that lie symmetrically around the singular point: the large terms cancel in pairs. The nodes $\sigma_j = \frac{2\pi j}{n}$ with odd $j - i$ lie symmetrically around $\sigma_i$, and $\sigma_i$ is not one of them.

::: algorithm alg:plem-singular (The singular operator on equal steps)
Input: the curve `c`, the density `phi` and an even number $n$. Output: approximations of $S\varphi$ at the $n$ points $\gamma \big( \frac{2\pi i}{n} \big)$. For the point $i$ the rule uses the nodes $j$ with odd $j - i$, with the weight $\frac{4\pi}{n}$. This is the function `S` of the package `examples/N24/cauchy`.

```go file=examples/N24/cauchy/cauchy.go region=singular
h := 2 * math.Pi / float64(n)
t, w := make([]complex128, n), make([]complex128, n)
for j := range t {
    s := float64(j) * h
    t[j] = c.G(s)
    w[j] = phi(t[j]) * c.D(s) * complex(2*h, 0) / (1i * math.Pi)
}
out := make([]complex128, n)
for i := range out {
    for j := 0; j < n; j++ {
        if (j+i)%2 == 1 {
            out[i] += w[j] / (t[j] - t[i])
        }
    }
}
return out
```
:::

On the circle this rule is exact for $\tau^k$ with $-\frac n2 \le k < \frac n2$. For the ellipse of @ex:plem-distances and $\varphi = \operatorname{Re} \tau$, @eq:plem-ellipse gives $S\varphi = \Phi^+ + \Phi^- = \frac23 \sqrt{t^2 - 3}$. The largest error at the nodes is

| $n$ | 8 | 16 | 32 | 64 |
| --- | --- | --- | --- | --- |
| error | $8.1 \cdot 10^{-2}$ | $1.0 \cdot 10^{-3}$ | $1.5 \cdot 10^{-7}$ | $1.5 \cdot 10^{-14}$ |

## Densities in $L^2$

Let $L^2(\Gamma)$ be the space of the square-integrable functions on $\Gamma$ for the length $ds = |d\tau|$. In the parameter the norm is $\int_0^{2\pi} |f(\sigma)|^2 \, |\gamma'(\sigma)| \, d\sigma$. Since $|\gamma'|$ has a positive minimum and a finite maximum, this norm is equivalent to the norm of $f$ in $L^2(0, 2\pi)$. For $\varphi \in L^2(\Gamma)$ the Cauchy integral $C\varphi$ is defined off $\Gamma$, since $\varphi$ is integrable. But $S\varphi$ and the limits of $C\varphi$ need a new meaning.

::: theorem thm:plem-l2 (The singular operator on square-integrable functions) {lean="none: new; Mathlib has no singular integral operators on curves"}
1. There is exactly one bounded operator $S$ on $L^2(\Gamma)$ that agrees with @eq:plem-singular on $C^\alpha(\Gamma)$ for each $0 < \alpha \le 1$. It satisfies $S^2 = I$ and @eq:plem-pairing. On the unit circle it is unitary.
2. Let $\varphi \in L^2(\Gamma)$, $\Phi = C\varphi$ and $\Phi_\rho(s) = \Phi(\gamma(s) + i\rho \gamma'(s))$. Then in $L^2(0, 2\pi)$
$$ \Phi_\rho \to \tfrac12 \varphi + \tfrac12 S\varphi \quad (\rho \to 0+) , \qquad \Phi_\rho \to -\tfrac12 \varphi + \tfrac12 S\varphi \quad (\rho \to 0-) , $$ {#eq:plem-l2-limits}
where $\varphi$ and $S\varphi$ are taken as functions of the parameter.
3. For $\varphi \in L^2(\Gamma)$ we have $S\varphi = \varphi$ if and only if $C\varphi = 0$ in the outside, and $S\varphi = -\varphi$ if and only if $C\varphi = 0$ in $D$.
:::

::: proof
The idea is to compare $\Gamma$ with the unit circle. There everything is a Fourier series, and the difference of the kernels is bounded. The trigonometric polynomials in the parameter are in $C^1(\Gamma)$, so $C^\alpha(\Gamma)$ is dense in $L^2(\Gamma)$ for each $\alpha$ (@thm:ltwo-riesz-fischer).

*Part 1.* Let $S_0$ be the operator @eq:plem-circle-kernel of the circle, and let $f$ be a Hölder function with the period $2\pi$. By @eq:plem-pairing for the circle, with $\psi(\tau) = \tau^{-n-1}$, $d\tau = i\tau \, d\sigma$ and @eq:plem-circle, the Fourier coefficients satisfy
$$ \widehat{S_0 f}(n) = \frac{1}{2\pi i} \int (S_0 f)(\tau) \, \tau^{-n-1} \, d\tau = -\frac{1}{2\pi i} \int f(\tau) \, (S_0 \psi)(\tau) \, d\tau = \begin{cases} \hat f(n) & \text{if } n \ge 0 , \\ -\hat f(n) & \text{if } n < 0 . \end{cases} $$
So $\lVert S_0 f \rVert = \lVert f \rVert$ in $L^2(0, 2\pi)$, and $S_0$ extends to a unitary operator. By @eq:plem-circle-kernel and @eq:plem-curve-kernel the operator $S$ of $\Gamma$, written in the parameter, is
$$ S f(s) = S_0 f(s) + \frac{1}{\pi i} \int_{-\pi}^\pi \big( w(s, \sigma) - \tfrac i2 \big) f(\sigma) \, d\sigma . $$ {#eq:plem-compare}
The last integral has a continuous kernel, so it is a bounded operator on $L^2(0, 2\pi)$. Hence $\lVert Sf \rVert \le B \lVert f \rVert$ for Hölder functions $f$. Since they are dense, $S$ has exactly one bounded extension to $L^2(\Gamma)$. The equations $S^2 = I$ and @eq:plem-pairing hold for Hölder functions with $\alpha < 1$, and both sides are continuous in $L^2$, so they hold for all functions in $L^2(\Gamma)$.

*Part 2.* For $0 < |\rho| \le \rho_0$ define $T_\rho$ by
$$ T_\rho f(s) = \Phi_\rho(s) = \frac{1}{2\pi i} \int_{-\pi}^\pi \frac{\gamma'(\sigma)}{\gamma(\sigma) - z_\rho(s)} \, f(\sigma) \, d\sigma . $$
We show that $\lVert T_\rho \rVert \le B$ with a number $B$ that does not depend on $\rho$. For the unit circle let $T_\rho^0$ be this operator, for $|\rho| < 1$. There $z_\rho(s) = e^{is} + i\rho \cdot i e^{is} = (1 - \rho) e^{is}$. By Cauchy's formula $T_\rho^0 e^{ins} = (1 - \rho)^n e^{ins}$ for $\rho > 0$ and $n \ge 0$, and it is 0 for $\rho > 0$ and $n < 0$. For $\rho < 0$ it is 0 if $n \ge 0$, and $-(1 - \rho)^n e^{ins}$ if $n < 0$. All these factors have a modulus of at most 1, so $\lVert T_\rho^0 \rVert \le 1$. We use @lem:plem-comparison for $\Gamma$ and for the circle. Both kernels differ from $\frac{1}{\sigma - s - i\rho}$ by a bounded function if $|\sigma - s| \le \pi$ and $|\rho|$ is small. So the kernel of $T_\rho - T_\rho^0$ is bounded by a number that does not depend on $\rho$. By Schur's test (@prop:bop-schur) the norms $\lVert T_\rho - T_\rho^0 \rVert$ are bounded, and so are the norms $\lVert T_\rho \rVert$.

For a Hölder function $f$ @eq:plem-l2-limits holds even uniformly in $s$, by @eq:plem-rate. For $f \in L^2(0, 2\pi)$ and $\eta > 0$ choose a Hölder function $g$ with $\lVert f - g \rVert \le \eta$. Then for $\rho > 0$
$$ \lVert T_\rho f - \tfrac12 (f + Sf) \rVert \le \lVert T_\rho (f - g) \rVert + \lVert T_\rho g - \tfrac12 (g + Sg) \rVert + \tfrac12 \lVert (I + S)(g - f) \rVert . $$
The first and the last term are at most $B' \eta$ with a fixed number $B'$, and the middle term tends to 0. For $\rho < 0$ we argue in the same way.

*Part 3.* If $C\varphi = 0$ in the outside, then the second limit in @eq:plem-l2-limits is 0, so $S\varphi = \varphi$. Conversely, let $S\varphi = \varphi$, and let $\varphi_j$ be Hölder functions with exponent $\alpha < 1$ and $\varphi_j \to \varphi$ in $L^2(\Gamma)$. Then $\psi_j = P_+ \varphi_j$ satisfies $S\psi_j = \psi_j$, so $C\psi_j = 0$ in the outside by @thm:plem-boundary-values. Also $\psi_j \to P_+ \varphi = \varphi$ in $L^2(\Gamma)$. For a fixed $z \notin \Gamma$ the number $(C\varphi)(z)$ depends continuously on $\varphi$ in $L^2(\Gamma)$. So $(C\varphi)(z) = \lim (C\psi_j)(z) = 0$ for $z$ in the outside. The second statement follows in the same way with $P_-$.
:::

The meaning of $\Phi^\pm$ in part 2 is a limit in the mean along the curves $s \mapsto z_\rho(s)$. Limits at almost every point also exist, but we do not need them.

By @thm:cst-hilbert-schmidt-kernel the integral operator in @eq:plem-compare is even a Hilbert-Schmidt operator, so it is compact. Chapter 7 uses this: up to a compact operator, $S$ is the same operator on all closed curves of class $C^2$.

## More general densities and curves

We state the following results without proof.

- *Densities in $L^p$.* Marcel Riesz proved that $S$ on the circle has a bounded extension to $L^p$ for $1 < p < \infty$ [@riesz1928]. By @eq:plem-compare the same holds for each closed curve of class $C^2$. For bounded or continuous functions it is false (@exr:plem-not-continuous).
- *Curves with corners.* Let $\Gamma$ be the graph of a function $g \colon \mathbb{R} \to \mathbb{R}$ with $|g(x) - g(y)| \le N |x - y|$. The difference between the kernel of $\Gamma$ and $\frac{1}{y - x}$ is then in general not bounded, and our method fails. Alberto Calderón proved that $S$ is bounded on $L^2(\Gamma)$ if $N$ is smaller than a certain number [@calderon1977]. Ronald Coifman, Alan McIntosh and Yves Meyer proved it for every $N$ [@coifman1982].

::: check chk:plem-circle
1. Compute $S\varphi$ on the unit circle for $\varphi(e^{is}) = \sin 2s$.
2. What is $w(s, \sigma)$ for a circle with the center $a$ and the radius $r$?
3. Is $S$ self-adjoint on $L^2$ of the unit circle?
:::
