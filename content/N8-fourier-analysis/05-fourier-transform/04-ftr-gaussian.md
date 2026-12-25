---
title: The Gaussian
---

The Gaussian $e^{-\pi x^2}$ has the integral $1$: substitute $x = t / \sqrt{\pi}$ in @thm:gaussian-integral. In $\mathbb{R}^n$, $\int e^{-\pi |x|^2} \, dx = 1$ by @prop:cvar-gaussian, and for a positive definite symmetric matrix $A$, $\int e^{-x \cdot Ax} \, dx = \pi^{n/2} / \sqrt{\det A}$ by @prop:gaussian-integral-rn. The theorem below says more: the Gaussian is its own transform. We give three proofs, since each method returns later.

::: theorem thm:ftr-gaussian (The Gaussian is its own transform)
1. The function $e^{-\pi x^2}$ on $\mathbb{R}$ has the transform $e^{-\pi \xi^2}$.
2. Let $\delta > 0$. The function $e^{-\pi \delta |x|^2}$ on $\mathbb{R}^n$ has the transform $\delta^{-n/2} e^{-\pi |\xi|^2 / \delta}$. In particular $e^{-\pi |x|^2}$ is its own transform.
:::

::: proof
Part 1, by moving the line of integration. Fix $\xi \in \mathbb{R}$. Completing the square, $-\pi x^2 - 2\pi i x \xi = -\pi (x + i\xi)^2 - \pi \xi^2$, so
$$ \hat f(\xi) = e^{-\pi \xi^2} \int_{-\infty}^{\infty} e^{-\pi (x + i\xi)^2} \, dx . $$
The function $e^{-\pi z^2}$ is entire, so its integral around the rectangle with the corners $-R$, $R$, $R + i\xi$ and $-R + i\xi$ is $0$ by Cauchy's theorem (@fig:ftr-gaussian). On a vertical side $z = \pm R + it$ with $t$ between $0$ and $\xi$, $|e^{-\pi z^2}| = e^{-\pi (R^2 - t^2)} \le e^{-\pi (R^2 - \xi^2)}$. The side has the length $|\xi|$, so its integral tends to $0$ as $R \to \infty$. Hence the integral over the line $\operatorname{Im} z = \xi$ equals the integral over the real line, which is $1$.

Part 2. The function $e^{-\pi |x|^2}$ is the product of the $e^{-\pi x_j^2}$, and $e^{-2\pi i x \cdot \xi}$ is the product of the $e^{-2\pi i x_j \xi_j}$. By @thm:fub-fubini and part 1, the transform is the product of the $e^{-\pi \xi_j^2}$, which is $e^{-\pi |\xi|^2}$. Part 3 of @prop:ftr-rules with $A = \sqrt{\delta} \, I$ gives the transform of $e^{-\pi \delta |x|^2} = e^{-\pi |\sqrt{\delta} x|^2}$.
:::

::: lean thm:ftr-gaussian
:::

::: figure fig:ftr-gaussian {fig=n8-ftr-gaussian width=0.6}
The rectangle of the first proof, for $\xi > 0$. The integral of $e^{-\pi z^2}$ along the line $\operatorname{Im} z = \xi$ from $-R + i\xi$ to $R + i\xi$ equals the integral along $[-R, R]$, up to the two vertical sides, whose integrals tend to $0$.
:::

The first proof is the proof of @prop:res-gaussian-fourier in the normalization of this volume. Indeed, the substitution $x = \sqrt{\pi} \, t$ in $\int e^{-x^2} e^{-i\eta x} \, dx = \sqrt{\pi} \, e^{-\eta^2/4}$ with $\eta = 2\sqrt{\pi} \, \xi$ is part 1. N5 Section 6.5 proved that proposition as a fact that N8 uses at its start, and part 1 is that use.

The second proof uses power series and the moments $M_{2m} = \int x^{2m} e^{-\pi x^2} \, dx$. Integration by parts, with $x e^{-\pi x^2} = -\frac{1}{2\pi} (e^{-\pi x^2})'$, gives $M_{2m} = \frac{2m - 1}{2\pi} M_{2m - 2}$, so
$$ M_{2m} = \frac{(2m)!}{m! \, (4\pi)^m} , \qquad M_0 = 1 . $$
Expand $e^{-2\pi i x \xi}$ in its power series. The sum of the moduli of the terms times $e^{-\pi x^2}$ is $e^{2\pi |x \xi| - \pi x^2}$, which is integrable, so we may integrate term by term (@thm:mct-dominated). The odd moments are $0$, and
$$ \hat f(\xi) = \sum_{m \ge 0} \frac{(-1)^m (2\pi \xi)^{2m}}{(2m)!} M_{2m} = \sum_{m \ge 0} \frac{(-1)^m (4\pi^2 \xi^2)^m}{m! \, (4\pi)^m} = \sum_{m \ge 0} \frac{(-\pi \xi^2)^m}{m!} = e^{-\pi \xi^2} . $$

The third proof stays on the real line. The Gaussian solves $f' = -2\pi x f$, and @prop:ftr-derivative turns this equation into the same equation for $\hat f$, with $\hat f(0) = 1$ (@exr:ftr-gaussian-ode). Uniqueness for the linear equation gives $\hat f = f$.

A positive definite symmetric matrix $A$ has a positive definite symmetric square root $B$, and $x \cdot Ax = |Bx|^2$. Part 3 of @prop:ftr-rules then gives the transform of $e^{-\pi x \cdot Ax}$:
$$ \int_{\mathbb{R}^n} e^{-\pi x \cdot Ax} \, e^{-2\pi i x \cdot \xi} \, dx = \frac{1}{\sqrt{\det A}} \, e^{-\pi \xi \cdot A^{-1} \xi} . $$ {#eq:ftr-gaussian-matrix}
At $\xi = 0$ this is @prop:gaussian-integral-rn after the substitution $x \mapsto x / \sqrt{\pi}$.

A computer has no limits at infinity. It cuts the line to an interval $[-A, A]$ and replaces the integral by a sum.

::: algorithm alg:ftr-quadrature (Transform by the trapezoid rule)
1. input: $f$, a frequency $\xi$, a half-width $A$ and a step count $M$
2. set $h = 2A / M$ and $x_j = -A + jh$ for $j = 0, \dots, M$
3. return $h \sum_{j=0}^{M} w_j f(x_j) e^{-2\pi i x_j \xi}$, with $w_0 = w_M = \frac12$ and the other $w_j = 1$
:::

```go file=examples/N8/ftrans/ftrans.go region=quadrature
h := 2 * A / float64(M)
var s complex128
for j := 0; j <= M; j++ {
    x := -A + float64(j)*h
    w := h
    if j == 0 || j == M {
        w = h / 2
    }
    s += complex(w*f(x), 0) * cmplx.Exp(complex(0, -2*math.Pi*x*xi))
}
return s
```

For $e^{-\pi x^2}$ with $A = 40$ and $h = 0.001$ it returns $0.0432139$ at $\xi = 1$, which is $e^{-\pi}$ to twelve decimals. The cut costs nothing, since $e^{-\pi \cdot 1600}$ is far below the precision. The trapezoid rule is also far more accurate here than its usual error $O(h^2)$, because the integrand is smooth and small at the ends. Chapter 7 explains this by the Poisson summation formula. For $e^{-|x|}$ the corner at $0$ restores the error $O(h^2)$ (@exr:ftr-trapezoid).

::: check chk:ftr-gaussian
1. Find the transform of $e^{-\pi (x - 1)^2 / 4}$ on $\mathbb{R}$ from part 2 of @thm:ftr-gaussian and part 1 of @prop:ftr-rules.
2. Compute $M_2$ and $M_4$, and check them against the formula for $M_{2m}$.
3. Find the transform of $e^{-\pi (x_1^2 + 4 x_2^2)}$ on $\mathbb{R}^2$ with @eq:ftr-gaussian-matrix.
:::
