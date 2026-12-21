---
title: Exercises
---

::: exercise exr:cst-kernel-quadratic {level=1}
Let $T$ be the integral operator on $L^2[0, 1]$ with the kernel $x^2 + y^2$.

1. Show that the range of $T$ is spanned by $1$ and $x^2$, and find the two nonzero eigenvalues of $T$ and their eigenfunctions.
2. Check that the sum of the eigenvalues is $\int_0^1 k(x, x) \, dx$, and that the sum of their squares is $\lVert k \rVert_{L^2}^2$.
3. Is $k$ a Mercer kernel?
:::

::: exercise exr:cst-hs-volterra {level=1}
Compute $\lVert V^* V \rVert_{\mathrm{HS}}$ from the kernel $1 - \max(x, y)$, and deduce $\sum_{n \ge 1} (2n - 1)^{-4} = \pi^4/96$.
:::

::: exercise exr:cst-rayleigh-second {level=1}
Let $f(x) = x (1 - x)(1 - 2x)$.

1. Show that $f$ is orthogonal to each $\sin(n \pi x)$ with $n$ odd.
2. Compute $R_K(f)$, and show that it is a lower bound for $\mu_2 = 1/(4 \pi^2)$. How close is it?
:::

::: exercise exr:cst-volterra-square {level=2}
Let $T = V^2$, so $T f(x) = \int_0^x (x - t) f(t) \, dt$.

1. Show that $T^* T u = \mu u$ with $\mu > 0$ leads to $u'''' = u/\mu$ with $u(1) = u'(1) = 0$ and $u''(0) = u'''(0) = 0$.
2. Deduce that $s_n(T) = 1/\kappa_n^2$, where $\kappa_1 < \kappa_2 < \cdots$ are the positive roots of $1 + \cos\kappa \cosh\kappa = 0$.
3. Compute $\kappa_1$, $s_1(T)$ and $s_2(T)$ numerically, and compare $\lVert V^2 \rVert$ with $\lVert V \rVert^2$.
:::

::: exercise exr:cst-exp-kernel {level=2}
Let $k(x, y) = e^{-|x - y|}$ on $[0, 1]^2$.

1. Show that $u = T_k f$ satisfies $-u'' + u = 2 f$, $u'(0) = u(0)$ and $u'(1) = -u(1)$, for continuous $f$.
2. Deduce that the eigenvalues are $\mu = 2/(1 + \omega^2)$, where $\omega > 0$ solves $\tan\omega = 2\omega/(\omega^2 - 1)$, and find the eigenfunctions.
3. Compute the first five eigenvalues, and compare their sum with the trace $\int_0^1 k(x, x) \, dx$.
:::

::: exercise exr:cst-periodic-kernel {level=2}
Let $g(t) = \frac12 (t^2 - t + \frac16)$ for $0 \le t \le 1$, extended with period $1$, and let $k(x, y) = g(x - y)$ on $[0, 1]^2$.

1. Show that $g(t) = \sum_{n \ge 1} \cos(2 \pi n t)/(2 \pi^2 n^2)$.
2. Find the eigenvalues and eigenfunctions of $T_k$, with their multiplicities.
3. Compute $\lVert k \rVert_{L^2}$, and deduce $\sum_n 1/n^4 = \pi^4/90$ once more.
:::

::: exercise exr:cst-sqrt-k {level=2}
1. Find the eigenvalues and eigenfunctions of $\sqrt{K}$.
2. Show that $\sqrt{K}$ is a Hilbert-Schmidt operator, but not of trace class.
3. Use $\sum_{n \ge 1} \cos(n\theta)/n = -\log|2 \sin(\theta/2)|$ in $L^2[-\pi, \pi]$ to show that $\sqrt{K}$ is the integral operator with the kernel $\frac1\pi \log \big| \sin(\frac{\pi (x + y)}{2}) / \sin(\frac{\pi (x - y)}{2}) \big|$.
:::

::: exercise exr:cst-weyl-square {level=2}
On the unit square $Q = [0, 1]^2$, the functions $2 \sin(m \pi x) \sin(n \pi y)$, $m, n \ge 1$, form a complete orthonormal system of $L^2(Q)$, by the proof of @thm:cst-hilbert-schmidt-kernel. They are the eigenfunctions of $-\Delta u = \lambda u$ with $u = 0$ on the boundary.

1. Find the eigenvalues, and show that $N(t)$ is the number of points $(m, n)$ with $m, n \ge 1$ in the disc of radius $\sqrt t/\pi$.
2. Show that $N(t) \sim t/(4 \pi)$, which is @eq:cst-weyl for $|Q| = 1$.
3. Show that the eigenvalue $5 \pi^2$ is double, and find an eigenvalue of multiplicity $3$ or more.
:::

::: exercise exr:cst-resonance {level=2}
Consider $f - \lambda K f = 1$.

1. For $\sqrt\lambda/2$ not an odd multiple of $\pi/2$, show that $f(x) = \cos(\sqrt\lambda (x - \frac12)) / \cos(\sqrt\lambda/2)$.
2. Write the solution @eq:cst-solution for $\lambda = 5$, and compute its partial sums at $x = \frac12$ against $f(\frac12)$.
3. For which $\lambda = n^2 \pi^2$ is the equation solvable? Find all solutions for $\lambda = 4 \pi^2$.
:::

::: exercise exr:cst-normal {level=3}
Let $H$ be a complex Hilbert space, and let $T \in B(H)$ be compact and normal. Prove that there are an orthonormal sequence $(e_n)$ and complex numbers $\lambda_n \ne 0$ with $|\lambda_n| \to 0$ when the sequence is infinite, such that $T x = \sum_n \lambda_n \langle e_n, x \rangle e_n$ for each $x$. Use the compact self-adjoint operators $A = \frac12 (T + T^*)$ and $B = \frac{1}{2i} (T - T^*)$, which commute, and the eigenspaces of $A$.
:::

::: exercise exr:cst-min-max-proof {level=3}
Prove @thm:cst-min-max.

1. Let $E$ have dimension $n$. Show that $E$ contains a unit vector orthogonal to $e_1^+, \dots, e_{n-1}^+$, and that $R_T \le \mu_n^+$ at this vector.
2. Show that $R_T \ge \mu_n^+$ on the span of $e_1^+, \dots, e_n^+$.
3. Show that if $T$ has fewer than $n$ positive eigenvalues, then each $n$-dimensional $E$ contains a vector $x \ne 0$ with $R_T(x) \le 0$.
:::

::: exercise exr:cst-mercer-proof {level=3}
Prove @thm:cst-mercer. Let $k_N(x, y) = k(x, y) - \sum_{n \le N} \mu_n e_n(x) \overline{e_n(y)}$.

1. Show that $k_N$ is continuous and that $T_{k_N}$ is positive.
2. Show that $k_N(x, x) \ge 0$. If $k_N(x_0, x_0) < 0$, integrate $k_N$ against a bump at $x_0$.
3. Deduce that $\sum_n \mu_n |e_n(x)|^2 \le k(x, x)$, and bound the tails of @eq:cst-mercer by the Cauchy-Schwarz inequality.
4. For fixed $x$, show that the series converges uniformly in $y$, and that its sum is $k(x, y)$.
5. Conclude with Dini's theorem (@prop:nsp-dini) on the diagonal.
:::

::: exercise exr:cst-weak-compactness {level=3}
Let $T \in B(H)$ be compact and self-adjoint, with $H$ separable.

1. Show that $x \mapsto \langle x, T x \rangle$ attains its supremum on the closed unit ball. Use @prop:fred-weak-to-norm and the weak sequential compactness of the ball (Chapter 7).
2. If the supremum is positive, show that it is attained at a unit vector, and that this vector is an eigenvector.
3. Deduce that a compact self-adjoint operator with no eigenvalue other than $0$ is $0$. The operator $M f(x) = x f(x)$ on $L^2[0, 1]$ is self-adjoint (@sec:sptr-self-adjoint) and has no eigenvalue (@ex:sptr-multiplication-no-eigenvalue). Show that $\sup \{ \langle f, M f \rangle : \lVert f \rVert \le 1 \} = 1$ is not attained, so part 1 fails for $M$.
:::

::: exercise exr:cst-trace-basis {level=3}
Let $T \in B(H)$ be compact, self-adjoint, positive and of trace class, with $H$ separable.

1. Show that $\sum_n \langle u_n, T u_n \rangle = \lVert \sqrt T \rVert_{\mathrm{HS}}^2 = \operatorname{tr} T$ for each countable complete orthonormal system $(u_n)$.
2. For $K$ and the system $1$, $\sqrt2 \cos(n \pi x)$, compute $\langle u_n, K u_n \rangle$, and check that the sum is $\frac16$.
3. Show that a positive compact $T$ with $\sum_n \langle u_n, T u_n \rangle < \infty$ for one complete orthonormal system is of trace class.
:::

::: exercise exr:cst-schmidt-best {level=4 source=schmidt1907}
Schmidt found the best approximation of a kernel by sums of products. Let $T \colon H_1 \to H_2$ be compact with the singular values $s_n$.

1. Let $F$ have rank at most $N$. Show that a unit vector in the span of $e_1, \dots, e_{N+1}$ lies in $\ker F$, and deduce $\lVert T - F \rVert \ge s_{N+1}$.
2. Show that the first $N$ terms of @eq:cst-schmidt attain this bound.
3. For a Hilbert-Schmidt $T$, show that $\lVert T - F \rVert_{\mathrm{HS}}^2 \ge \sum_{n > N} s_n^2$. Use $s_{m+n-1}(A + B) \le s_m(A) + s_n(B)$, which follows from part 1.
4. Deduce that for $k \in L^2([0, 1]^2)$, the best approximation in $L^2$ by $\sum_{j \le N} a_j(x) b_j(y)$ is the sum of the first $N$ terms of the Schmidt expansion of $T_k$.
:::

::: exercise exr:cst-mercer-positive {level=4 source=mercer1909}
Let $k$ be continuous on $[a, b]^2$ with $k(y, x) = \overline{k(x, y)}$, and suppose that $T_k$ is positive. Show that $k$ is a Mercer kernel. Given distinct points $x_i$ and numbers $c_i$, take $f = \sum_i c_i \varphi_{\varepsilon, i}$, where $\varphi_{\varepsilon, i} \ge 0$ has the integral $1$ and lives within $\varepsilon$ of $x_i$, and let $\varepsilon \to 0$.
:::

::: exercise exr:cst-compute {level=2 compute=true}
Discretize $K$ by @alg:cst-kernel with $n = 10$, $100$ and $1000$ intervals.

1. Compare the largest three eigenvalues with $1/(k^2 \pi^2)$. How does the error depend on $n$?
2. Compare the sum of all eigenvalues with $\frac16$.
3. Show that the matrix of the interior nodes is the inverse of $n^2$ times the second difference matrix, and find its eigenvalues in closed form. Explain the results of parts 1 and 2.
:::

::: exercise exr:cst-lean {level=1 lean=true}
In Lean with Mathlib, let `T : E →L[ℂ] E` be compact on a complex Hilbert space `E`, with `(T : E →ₗ[ℂ] E).IsSymmetric`. Show that the closure of the sum of the eigenspaces of `T` is the whole space. Use `ContinuousLinearMap.orthogonalComplement_iSup_eigenspaces_eq_bot` and `Submodule.topologicalClosure_eq_top_iff`. Then show that `T = 0` if each eigenvalue of `T` is $0$, with `ContinuousLinearMap.eq_zero_of_forall_hasEigenvalue_eq_zero`. Which part of @thm:cst-spectral do these state?
:::
