---
title: Separation of variables
---

## The same method on an interval {#sec:fpde-link-n4 link=N4}

On $[0, 1]$ with $u = 0$ at both ends N4 looks for solutions $X(x) \, T(t)$ of $u_t = u_{xx}$. They are $e^{-k^2 \pi^2 t} \sin k\pi x$ with $k = 1, 2, \dots$, and the data are expanded in the sines (@ex:bvp-sine-series):
$$ u(x, t) = \sum_{k \ge 1} b_k \, e^{-k^2 \pi^2 t} \sin k\pi x , \qquad f(x) = \sum_{k \ge 1} b_k \sin k\pi x . $$
For waves the factor of $\sin k\pi x$ is $\cos k\pi t$. For an operator with variable coefficients the sines give way to its eigenfunctions (@thm:strm-expansion).

The line has the same structure. The function $e^{2\pi i x \xi}$ is an eigenfunction of $\frac{d^2}{dx^2}$ with the eigenvalue $-4\pi^2 \xi^2$, and @thm:ftr-inversion writes $f$ as an integral of these functions instead of a sum. The eigenvalues are now all numbers in $(-\infty, 0]$, and the eigenfunctions are not in $L^2(\mathbb{R})$. This is why the sum becomes an integral, and why the convergence needs its own theorems.

Between the interval and the line stands the circle. If we extend $f$ to an odd function of period $2$, the sine series is its Fourier series. The convergence that N4 assumes is proved in Sections 2.3 (at a point), 2.5 (for means) and 3.3 (in $L^2$). Section 4.5 solves the heat equation there with the kernel $H_t$, and Poisson's summation formula ties the two kernels together: $H_t(\theta) = 2\pi \sum_{k \in \mathbb{Z}} K_t(\theta + 2\pi k)$. Heat on a circle is heat on the line that has wrapped around, and this is also the error of @alg:fpde-heat.

N9 continues from here to domains, sources and energy methods. N23 looks at the Laplacian as an operator, for which the transform is the diagonal form.

::: check chk:fpde-link-n4
1. A string on $[0, 1]$ with fixed ends has $u_{tt} = u_{xx}$. Show that every solution of the form of a sine series has the period $2$ in $t$.
2. Which multiplier on the line corresponds to the factor $e^{-k^2\pi^2 t}$? At which frequencies $\xi$ is it read off?
:::
