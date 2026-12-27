---
title: Exercises
---

::: exercise exr:hilb-dist-x2 {level=1}
In $L^2[0, 1]$:

1. Find the projection of $x^2$ on the constants, and the distance from $x^2$ to the constants.
2. Find the projection of $x^2$ on the lines $a + b x$ by the normal equations of @sec:hilb-projection, and the distance from $x^2$ to the lines.
:::

::: exercise exr:hilb-exp-line {level=1}
In $L^2[0, 1]$, find the projection $p$ of $e^x$ on the lines $a + b x$, and $\lVert e^x - p \rVert$. Compare with the error $\lVert e^x - (1 + x) \rVert$ of the Taylor polynomial at $0$.
:::

::: exercise exr:hilb-riesz-x {level=1}
1. On $L^2[0, 1]$ let $\ell(f) = \int_0^1 f(x) \, x \, dx$. Find the vector $g$ of $\ell$ in the sense of @thm:hilb-riesz-frechet, and $\lVert \ell \rVert$.
2. On $H_0^1$ let $\ell(v) = \int_0^1 x v(x) \, dx$. Find the vector $u$ of $\ell$, and $\lVert \ell \rVert$. Check that $u = K f$ for $f(t) = t$, with the kernel of @sec:hilb-riesz.
:::

::: exercise exr:hilb-legendre-p3 {level=1}
Run one more step of @alg:hilb-gram-schmidt from $v_0 = 1$, $v_1 = x$ and $v_2 = x^2 - \frac13$, and find $v_3$ and $\lVert v_3 \rVert^2$. Then find $P_3 = v_3 / v_3(1)$.
:::

::: exercise exr:hilb-dense-perp {level=2}
1. Show that the polynomials $p$ with $p(0) = 0$ are dense in $L^2[0, 1]$. Use @prop:hilb-perp-perp and @prop:hilb-legendre, moved to $[0, 1]$.
2. Show that they are not dense in $C[0, 1]$ with the sup norm.
:::

::: exercise exr:hilb-basel-four {level=2}
Find the Fourier coefficients of $x^2$ on $[-\pi, \pi]$ with the inner product of @thm:hilb-trig-complete. Use Parseval's identity to show that $\sum_{n \ge 1} 1/n^4 = \pi^4/90$.
:::

::: exercise exr:hilb-even-odd {level=2}
In $L^2[-1, 1]$, let $E$ be the even functions and $O$ the odd functions.

1. Show that $E$ is closed and $E^\perp = O$.
2. Show that $P_E f(x) = \frac12 \big( f(x) + f(-x) \big)$.
3. Find the distance from $e^x$ to $E$.
:::

::: exercise exr:hilb-weak-minus {level=2}
The weak solution $u \in H_0^1$ of $-u'' = f$, $u(0) = u(1) = 0$, is the $u$ with $\langle u, v \rangle = \int_0^1 f v$ for all $v \in H_0^1$.

1. Let $f = 1$. Find the weak solution $u$ and $u(\frac12)$.
2. Let $f = \mathbf{1}_{[0, 1/2]}$. Find the weak solution $u$ and $u(\frac12)$. Does $u$ have a second derivative at $\frac12$?
:::

::: exercise exr:hilb-projection-char {level=2}
1. Let $Q$ be a bounded linear map on a Hilbert space $H$ with $Q^2 = Q$ and $\langle Q x, y \rangle = \langle x, Q y \rangle$ for all $x, y$. Show that the range $M$ of $Q$ is closed and $Q = P_M$.
2. On $\mathbb{R}^2$ let $Q(a, b) = (a + b, 0)$. Show that $Q^2 = Q$, find the norm of $Q$, and show that $Q$ is not an orthogonal projection.
:::

::: exercise exr:hilb-perp-perp {level=2}
Prove @prop:hilb-perp-perp. Apply @thm:hilb-decomposition to the closure $N$ of $M$, and show first that $N^\perp = M^\perp$.
:::

::: exercise exr:hilb-galerkin-two {level=2}
Solve $-u'' + u = 1$, $u(0) = u(1) = 0$ by @alg:hilb-galerkin with $n = 2$ by hand. Compare the node values with $u(\frac13) \approx 0.100836$.
:::

::: exercise exr:hilb-cosine {level=3}
1. Show that $1$ and the functions $\sqrt2 \cos n \pi x$, $n \ge 1$, form a complete orthonormal system of $L^2[0, 1]$. Extend $f$ to an even function on $[-1, 1]$, and use @thm:hilb-trig-complete.
2. Show in the same way that the functions $\sqrt2 \sin n \pi x$, $n \ge 1$, form a complete orthonormal system of $L^2[0, 1]$.
:::

::: exercise exr:hilb-separable-converse {level=3}
1. Show that each orthonormal family in a separable Hilbert space is countable.
2. Show that the functions $s_n(x) = \sqrt2 \sin(n \pi x) / (n \pi)$, $n \ge 1$, form a complete orthonormal system of $H_0^1$. Use @exr:hilb-cosine.
:::

::: exercise exr:hilb-lax-milgram-second {level=3}
1. Use @exr:hilb-separable-converse to show that $\int_0^1 u^2 \le \pi^{-2} \lVert u \rVert^2$ for $u \in H_0^1$, with equality for $u = \sin \pi x$.
2. Let $c < \pi^2$. Show that $a_c(u, v) = \int_0^1 (u' v' - c u v)$ is a coercive bilinear form on $H_0^1$, and that $-u'' - c u = f$, $u(0) = u(1) = 0$ has exactly one weak solution for each $f \in L^2[0, 1]$.
:::

::: exercise exr:hilb-lax-milgram-proof {level=3}
Prove @thm:hilb-lax-milgram in full. Show that $A$ is linear with $\lVert A u \rVert \le C \lVert u \rVert$, and expand $\lVert z - \rho A z \rVert^2$.
:::

::: exercise exr:hilb-separable {level=3}
Prove @thm:hilb-separable.
:::

::: exercise exr:hilb-trig-complete {level=3}
Prove @thm:hilb-trig-complete in full, along the lines of the sketch in the text.
:::

::: exercise exr:hilb-haar-complete {level=3}
Prove @prop:hilb-haar-complete. Show first that $P_{V_n} f$ takes the mean values of $f$, and then that the union of the $V_n$ is dense.
:::

::: exercise exr:hilb-haar-step {level=3}
Let $0 < a < 1$ and $f = \mathbf{1}_{[0, a)}$ in $L^2[0, 1]$.

1. Show that $\lVert f - P_{V_n} f \rVert^2 \le 2^{-n}/4$, with $P_{V_n}$ as in @prop:hilb-haar-complete.
2. Show that only finitely many Haar coefficients of $f$ are nonzero if and only if $a$ is a dyadic number $m/2^n$. Find the coefficients for $a = \frac13$ at level $j$.
:::

::: exercise exr:hilb-hilbert-forms {level=4 source=hilbert1906}
Hilbert [@hilbert1906] studied bilinear forms in infinitely many variables. Let $(b_{jk})_{j, k \ge 1}$ be real numbers and $M \ge 0$ with
$$ \Big| \sum_{j, k \le n} b_{jk} x_j y_k \Big| \le M \lVert x \rVert \lVert y \rVert \qquad \text{for all } n \text{ and all } x, y \in \ell^2 . $$

1. Show that each row $(b_{jk})_{k \ge 1}$ lies in $\ell^2$, with norm at most $M$.
2. Show that $B(x, y) = \lim_n \sum_{j, k \le n} b_{jk} x_j y_k$ exists for all $x, y \in \ell^2$, and that $|B(x, y)| \le M \lVert x \rVert \lVert y \rVert$.
3. Show that there is exactly one bounded linear map $A$ on $\ell^2$ with $B(x, y) = \langle A x, y \rangle$, and that $(A x)_k = \sum_j b_{jk} x_j$.
:::

::: exercise exr:hilb-gram-determinants {level=4 source=schmidt1908}
Gram [@gram1883] wrote the method of least squares for functions with determinants. Schmidt [@schmidt1908] used the same distances for the geometry of $\ell^2$, where the span of infinitely many vectors need not be closed. Let $\Gamma(u_1, \dots, u_n)$ be the determinant of the Gram matrix of $u_1, \dots, u_n$ in an inner product space.

1. Show that $\operatorname{dist}(x, \operatorname{span}\{u_1, \dots, u_n\})^2 = \Gamma(u_1, \dots, u_n, x) / \Gamma(u_1, \dots, u_n)$ for linearly independent $u_1, \dots, u_n$.
2. Deduce that the vectors $v_n$ of the Gram-Schmidt process without division have $\lVert v_n \rVert^2 = \Gamma(u_1, \dots, u_n) / \Gamma(u_1, \dots, u_{n-1})$.
3. Check part 2 for $1, x, x^2$ in $L^2[-1, 1]$.
4. Let $u_1, u_2, \dots$ be linearly independent in a Hilbert space $H$, and let $M$ be the closure of their span. For $x \in H$ let $p_n$ be the projection of $x$ on $\operatorname{span}\{u_1, \dots, u_n\}$, and $d_n = \lVert x - p_n \rVert$. Show that $\lVert p_m - p_n \rVert^2 = d_n^2 - d_m^2$ for $m > n$. Deduce that $p_n \to P_M x$, and that $d_n^2 = \Gamma(u_1, \dots, u_n, x) / \Gamma(u_1, \dots, u_n)$ decreases to $\operatorname{dist}(x, M)^2$.
:::

::: exercise exr:hilb-legendre-errors {level=2 compute=true}
Use the package of @alg:hilb-best and @alg:hilb-gram-schmidt, or your own exact code.

1. Run Gram-Schmidt on $1, x, \dots, x^{10}$ in $L^2[-1, 1]$ with exact fractions, and find the Legendre polynomials $P_n = v_n / v_n(1)$ for $n \le 10$. Check that $256 P_{10}$ has integer coefficients, and that $P_{10}$ is orthogonal to $x^8$.
2. Find the coefficients $a_n$ of $|x|$ on $P_n$ and the errors $\lVert |x| - p_n \rVert^2$ for $n = 0, 2, \dots, 20$, as exact fractions. Check the error for $n = 10$ against the test of @alg:hilb-best. How fast do the errors fall?
:::

::: exercise exr:hilb-lean {level=1 lean=true}
In Lean with Mathlib, let `E` be a real inner product space. Prove the parallelogram law `‖x + y‖ ^ 2 + ‖x - y‖ ^ 2 = 2 * (‖x‖ ^ 2 + ‖y‖ ^ 2)` for `x y : E`.
:::

::: lean exr:hilb-lean
:::
