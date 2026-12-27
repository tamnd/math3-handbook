---
title: Exercises
---

::: exercise exr:trid-diagonal {level=1}
Let $A e_k = a_k e_k$ on $\ell^2$ with $a_k \to 0$. Show that the singular values of $A$ are the numbers $|a_k|$ in decreasing order, so that $\lVert A \rVert_{\mathcal{S}_p} = (\sum_k |a_k|^p)^{1/p}$. If $A \in \mathcal{S}_{p_0}$, show that $\lVert A \rVert_{\mathcal{S}_p}$ decreases in $p \ge p_0$ and tends to $\lVert A \rVert$ as $p \to \infty$.
:::

::: exercise exr:trid-no-schatten {level=1}
Show that $A e_k = e_k / \log(k + 1)$ defines a compact operator on $\ell^2$ that lies in no $\mathcal{S}_p$ with $p < \infty$.
:::

::: exercise exr:trid-projection {level=1}
Let $P$ be the orthogonal projection onto a subspace of dimension $n$. Show that $\operatorname{tr} P = n$ in every orthonormal basis, and that $\lVert P \rVert_{\mathcal{S}_p} = n^{1/p}$.
:::

::: exercise exr:trid-interval-trace {level=1}
The Dirichlet eigenvalues of $(0, L)$ are $(k\pi/L)^2$. Use @thm:psum-theta to show
$$ \operatorname{tr} e^{t\Delta} = \frac{L}{\sqrt{4\pi t}} - \frac12 + \frac{L}{\sqrt{\pi t}} \sum_{j \ge 1} e^{-j^2 L^2/t} , $$
and derive the three terms of @eq:trid-square-trace from it.
:::

::: exercise exr:trid-triangle {level=2}
Let $1 < p < \infty$ and $\frac1p + \frac1q = 1$. For compact $C = \sum_n s_n \langle x_n, \cdot \rangle y_n$, find $B_N$ of rank $N$ with $\lVert B_N \rVert_{\mathcal{S}_q} = 1$ and $\operatorname{tr}(C B_N) = (\sum_{n \le N} s_n^p)^{1/p}$. Deduce $\lVert C \rVert_{\mathcal{S}_p} = \sup |\operatorname{tr}(CB)|$ over $B$ of finite rank with $\lVert B \rVert_{\mathcal{S}_q} \le 1$, and a second proof of the triangle inequality of @thm:trid-ideal.
:::

::: exercise exr:trid-trace-holder {level=2}
Prove @prop:trid-trace-holder without Horn's inequality. Let $A = \sum_n s_n(A) \langle x_n, \cdot \rangle y_n$ and $B \in \mathcal{S}_q$. Show that $\operatorname{tr}(AB) = \sum_n s_n(A) \langle x_n, B y_n \rangle$. Use @eq:trid-ky-fan-sup and summation by parts to get $|\operatorname{tr}(AB)| \le \sum_n s_n(A) s_n(B)$, and finish with Hölder's inequality for sequences.
:::

::: exercise exr:trid-kss-torus {level=2}
On $L^2(\mathbb{T})$ with $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ and $e_k(x) = e^{2\pi i k x}$, let $g(D) e_k = g(k) e_k$ for $g \in \ell^2(\mathbb{Z})$, and let $f \in L^2(\mathbb{T})$. Show that $\lVert f g(D) \rVert_{\mathcal{S}_2} = \lVert f \rVert_2 \lVert g \rVert_{\ell^2}$ in two ways: from the vectors $f g(D) e_k$, and from the kernel of $f g(D)$.
:::

::: exercise exr:trid-bathtub-equality {level=2}
Show that equality holds in @lem:trid-bathtub only if $F = m \mathbf{1}_{|\xi| \le R}$ almost everywhere. Deduce from the continuity of $\hat\varphi_k$ that @eq:trid-li-yau is strict.
:::

::: exercise exr:trid-volterra {level=2}
Let $J f(x) = \int_0^x f$ on $L^2[0, 1]$. Show that $J J^*$ has the kernel $\min(x, y)$, that its eigenfunctions are $\sin((k - \frac12)\pi x)$, and that $s_k(J) = \frac{2}{(2k - 1)\pi}$.
:::

::: exercise exr:trid-rectangle {level=3}
Show that the heat trace of the rectangle $(0, a) \times (0, b)$ is $\frac{ab}{4\pi t} - \frac{a + b}{4\sqrt{\pi t}} + \frac14$ up to an error that is $O(t^{-1/2} e^{-c/t})$ for some $c > 0$. Deduce that the heat trace determines the rectangle up to congruence.
:::

::: exercise exr:trid-images {level=3}
Let $I = (-r, r)$. Show that the formula for $\varphi_k$ in @sec:trid-heat-trace is odd about $\pm r$ on $\mathbb{R}$, with the period $4r$. Use $\int K_t(x - y) \sin(a x + b) \, dx = e^{-ta^2} \sin(a y + b)$ to show that $p_I(t, x, y) = \sum_{j \in \mathbb{Z}} \big( K_t(x - y + 4rj) - K_t(x + y - 2r + 4rj) \big)$, and recover the formula of @lem:trid-interval-kernel at $x = y = 0$.
:::

::: exercise exr:trid-bs-ball {level=3}
Let $V = -g \mathbf{1}_{|x| < 1}$ in $\mathbb{R}^3$. By @ex:trid-square-well there is no bound state for $g < 2$. With $u(r) = r \psi(r)$ for a radial eigenfunction $\psi$, show that a radial bound state exists exactly when $g > \pi^2/4$. Why is the first bound state radial?
:::

::: exercise exr:trid-karamata-monotone {level=3}
Let $N(\lambda) = \lambda (1 + \sin \lambda)$. Show that $t \int_0^\infty e^{-t\lambda} \, dN(\lambda) \to 1$ as $t \to 0$, and that $N(\lambda)/\lambda$ has no limit. Which hypothesis of @thm:trid-karamata fails?
:::

::: exercise exr:trid-thin-domain {level=3}
Let $U = \{(x, y) \in \mathbb{R}^2 : |y| < e^{-x^2}\}$. Show that $|U| = 2\sqrt\pi$ and that $N(\lambda) \sim \lambda/(2\sqrt\pi)$. Show that $U$ does not satisfy the hypothesis of @thm:trid-heat-trace.
:::

::: exercise exr:trid-polygon {level=4 source=kac1966}
Kac [@kac1966] reports that for a polygon $U$ with the angles $\alpha_1, \ldots, \alpha_m$,
$$ \operatorname{tr} e^{t\Delta_U} = \frac{|U|}{4\pi t} - \frac{|\partial U|}{8\sqrt{\pi t}} + \sum_i \frac{\pi^2 - \alpha_i^2}{24\pi\alpha_i} + o(1) . $$

1. Check the constant term for the square of side $\pi$ with @eq:trid-square-trace.
2. The triangle $0 < y < x < \pi$ has the Dirichlet eigenvalues $j^2 + k^2$ with $j > k \ge 1$. Compute its heat trace up to $o(1)$ from @eq:trid-square-trace, and check all three terms of the formula, with the constant $\frac38$.
3. Show that among all triangles the constant term is smallest for the equilateral one, where it is $\frac13$.
:::

::: exercise exr:trid-liyau1983 {level=4 source=liyau1983}
Li and Yau [@liyau1983] proved @eq:trid-li-yau in the form $\frac1N \sum_{k \le N} \lambda_k \ge \frac{n}{n + 2} C_n (N/|U|)^{2/n}$.

1. Find $C_n$, and show that it is the constant of Weyl's law for $\lambda_N$.
2. Show that @eq:trid-li-yau implies Berezin's inequality $\sum_k (\lambda - \lambda_k)_+ \le \frac{2}{n + 2} \omega_n |U| \lambda^{1 + n/2} / (2\pi)^n$, by writing the left side as $\max_N (N\lambda - \sum_{k \le N} \lambda_k)$.
3. Show the converse, by choosing $\lambda$ for given $N$.
:::

::: exercise exr:trid-compute-disk {level=2 compute=true}
With `DiskEigenvalues` and `Fit` of `examples/N12/heattrace`, fit $A$, $L$ and $c$ from the first $2000$ eigenvalues of the unit disk on the window $[0.0002, 0.002]$, and explain the change from @sec:trid-computing.
:::

::: exercise exr:trid-lean-trace {level=2 lean=true}
Use Mathlib's `LinearMap.IsSymmetric.trace_eq_sum_eigenvalues`, the trace as the sum of the eigenvalues, to prove in Lean that a symmetric operator on a real space with nonnegative eigenvalues has a nonnegative trace. What does this say about @exr:trid-projection?
:::

## Talk about it

- The heat trace hears the area, the perimeter and the corners, but not the shape. What else could the eigenvalues tell you?
- The proof of Weyl's law needs no regularity of $U$ but gives no rate. When is a rate worth a hypothesis?
- Project: with `heattrace`, compute $\lambda_k / (4k)$ for the disk up to $k = 10^4$ and look for the smallest value. By @eq:trid-polya, proved for disks, it stays above $1$.
