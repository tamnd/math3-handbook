---
title: Exercises
---

::: exercise exr:itp-three-forms {level=1}
Take the nodes $0, 1, 2, 3$ and the values $1, 0, 3, 4$.

1. Solve the Vandermonde system for the coefficients of $p$ in the monomial basis.
2. Write $p$ in the Lagrange form @eq:itp-lagrange-form and in Newton's form @eq:itp-newton.
3. Evaluate all three forms at $x = 1.5$ and check that they agree.
:::

::: exercise exr:itp-weights-three {level=1}
1. Compute the barycentric weights of the nodes $-1, 0, 2$.
2. Use the second form of @eq:itp-bary to find $p(1)$ for the values $3, 1, 3$.
3. Find $p$ in the monomial basis and check your value.
:::

::: exercise exr:itp-table-power {level=1}
1. Build the divided difference table of $f(x) = 2^{x}$ at $0, 1, 2, 3$.
2. Use Newton's form to estimate $2^{1.5}$, and compare with $\sqrt{8}$.
3. Show that for this $f$ and the nodes $0, 1, \dots, k$ the divided difference is $1/k!$.
:::

::: exercise exr:itp-lebesgue-small {level=1}
1. Show that $\Lambda_1 = 1$ for any two points $a < b$ on $[a, b]$.
2. Compute the Lebesgue function of the points $-1, 0, 1$ and show that $\Lambda_2 = \frac{5}{4}$.
:::

::: exercise exr:itp-vandermonde-columns {level=2}
Give a second proof of @prop:itp-vandermonde-det. Subtract $x_0$ times column $j - 1$ from column $j$, for $j = n, n - 1, \dots, 1$ in this order, and expand along the first row.
:::

::: exercise exr:itp-sin-five {level=2}
Interpolate $\sin$ at five equally spaced points of $[0, \frac{\pi}{2}]$.

1. Use @eq:itp-error-bound and @prop:itp-ell-equispaced to bound the error on $[0, \frac{\pi}{2}]$.
2. The largest error is $2.2 \cdot 10^{-4}$. Explain why the bound is larger by a factor of about 2.
:::

::: exercise exr:itp-powers {level=2}
Let $x_0, \dots, x_n$ be distinct.

1. Show that $f[x_0, \dots, x_n] = 1$ for $f(x) = x^{n}$, and $f[x_0, \dots, x_n] = 0$ for $f(x) = x^{m}$ with $m < n$.
2. Show that $f[x_0, \dots, x_n] = x_0 + x_1 + \dots + x_n$ for $f(x) = x^{n + 1}$. Use the polynomial $x^{n + 1} - \ell(x)$.
:::

::: exercise exr:itp-cheb-first {level=2}
The Chebyshev points of the first kind are $x_j = \cos \theta_j$, $\theta_j = (2j + 1)\pi/(2n + 2)$, $j = 0, \dots, n$, the zeros of $T_{n + 1}$.

1. Show that their node polynomial is $\ell = 2^{-n} T_{n + 1}$, so $\lvert \ell \rvert \le 2^{-n}$ on $[-1, 1]$.
2. Show that the barycentric weights are proportional to $(-1)^{j} \sin \theta_j$.
:::

::: exercise exr:itp-spline-three {level=2}
1. Find the natural cubic spline $s$ through $(0, 0)$, $(1, 1)$, $(2, 0)$.
2. Compute $\int_0^2 s''^2$ and compare it with the same integral for the quadratic interpolant of the three points, as @thm:itp-holladay predicts.
:::

::: exercise exr:itp-hermite-recip {level=2}
Let $f(x) = 1/(1 + x)$.

1. Find the cubic Hermite interpolant $p$ of $f$ at $0$ and $1$ with a confluent table.
2. Compute $f(\frac{1}{2}) - p(\frac{1}{2})$ and compare it with @eq:itp-hermite-error.
3. Find the $\xi$ of @thm:itp-hermite for $x = \frac{1}{2}$.
:::

::: exercise exr:itp-abs-rate {level=2 compute=true}
Use the Go package `interp` to interpolate $f(x) = \lvert x \rvert$ on the Chebyshev points of degree $n$ for even $n$ up to $1000$, with `ChebyshevWeights` and `Barycentric`. Measure the largest error on a grid that is fine near $0$.

1. Fit $\lVert f - p_n \rVert_\infty \approx C n^{-\alpha}$, and give $C$ and $\alpha$.
2. Where in $[-1, 1]$ is the error largest? Explain why with the smoothness of $f$.
:::

::: exercise exr:itp-holladay-clamped {level=3}
Let $s$ be the clamped cubic spline with $s(x_i) = y_i$, $s'(a) = \alpha$ and $s'(b) = \beta$. Prove that $\int_a^b s''^2 \le \int_a^b g''^2$ for every $g \in C^2[a, b]$ with $g(x_i) = y_i$, $g'(a) = \alpha$, $g'(b) = \beta$, with equality only for $g = s$.
:::

::: exercise exr:itp-lebesgue-lower {level=3}
Let $x_j = jh$, $j = 0, \dots, n$, with $n \ge 1$. Prove that $\Lambda_n \ge 2^{n}/(8 n^2)$. Evaluate the Lebesgue function at $x = h/2$ and use $\binom{2n}{n} \ge 4^{n}/(2n + 1)$.
:::

::: exercise exr:itp-derivative-node {level=3}
Let $f \in C^{n + 1}[a, b]$, let $p_n$ interpolate $f$ at the distinct nodes $x_0, \dots, x_n$ of $[a, b]$, and let $0 \le k \le n$. Prove that there is a $\xi \in [a, b]$ with
$$ f'(x_k) - p_n'(x_k) = \frac{f^{(n + 1)}(\xi)}{(n + 1)!} \, \ell'(x_k) . $$
:::

::: exercise exr:itp-clamped-system {level=3}
1. Show that the system of the clamped spline, with the end rows of @sec:itp-splines, is strictly diagonally dominant, so the clamped spline exists and is unique.
2. Show that the clamped spline of a cubic $f$ with $\alpha = f'(a)$ and $\beta = f'(b)$ is $f$.
:::

::: exercise exr:itp-runge-region {level=4 source=runge1901}
Follow Runge's paper. For equally spaced nodes on $[-1, 1]$ and $n \to \infty$, describe the curve in the complex plane that bounds the region of convergence, and show that for $1/(1 + 25 x^2)$ the interpolants converge exactly for $\lvert x \rvert < 0.7267$.
:::

::: exercise exr:itp-bary-stability {level=4 source=higham2004}
Prove Higham's result that the first barycentric form is backward stable, with a relative perturbation of each $f_j$ of size $O(nu)$, and derive the forward bound for the second form in terms of $\Lambda_n$.
:::

## Talk about it

- The Vandermonde matrix and the barycentric formula describe the same polynomial. Why does one lose all its digits for 20 equispaced nodes while the other does not?
- Interpolation on Chebyshev points converges for every function that is a little smoother than continuous. Why then do people still fit splines through measured data?
- Runge's function is analytic on the whole real line. What property of it, not visible on the real line, decides the convergence on equispaced points?
- Small project: write a Go program that reads a table of measured values on an equally spaced grid, fits a natural and a not-a-knot spline, and plots the difference between them near the ends.
