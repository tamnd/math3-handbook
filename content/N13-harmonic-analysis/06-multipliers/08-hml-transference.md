---
title: "From the line to the circle"
---

On the torus a multiplier is a bounded family of numbers $m(k)$, $k \in \mathbb{Z}^n$. For a trigonometric polynomial $P = \sum_k c_k e_k$ let
$$ \tilde T_m P = \sum_{k \in \mathbb{Z}^n} m(k) \, c_k \, e_k . $$ {#eq:hml-torus}
If the numbers $m(k)$ are the values of a symbol on $\mathbb{R}^n$, then the bound for $\mathbb{R}^n$ holds on the torus too. No new proof is necessary for Fourier series.

::: theorem thm:hml-transference (Transference) {lean="none: new; Mathlib has no multipliers on Lp"}
Let $1 \le p \le \infty$ and $m \in \mathcal{M}_p(\mathbb{R}^n)$. Let the function $m$ be bounded, and continuous at each point $k \in \mathbb{Z}^n$. Then for all trigonometric polynomials $P$
$$ \lVert \tilde T_m P \rVert_{L^p(\mathbb{T}^n)} \le \lVert m \rVert_{\mathcal{M}_p(\mathbb{R}^n)} \lVert P \rVert_{L^p(\mathbb{T}^n)} . $$ {#eq:hml-transference}
So for $p < \infty$ the operator $\tilde T_m$ extends to $L^p(\mathbb{T}^n)$ with the same bound.
:::

This is the **transference of multipliers**. A polynomial $P$ on the torus is a periodic function on $\mathbb{R}^n$, but it is not in $L^p(\mathbb{R}^n)$. So we multiply it by a wide Gaussian. Its transform is then concentrated near the integers $k$ with $c_k \ne 0$, and there $m$ is close to $m(k)$. This is the only place where continuity is used. The two Gaussians in the proof are chosen so that their widths fit Hölder's inequality without a loss.

::: proof
*The case $1 < p < \infty$.* Let $g_\varepsilon(x) = e^{-\pi \varepsilon |x|^2}$ for $\varepsilon > 0$. We show for all trigonometric polynomials $P$ and $Q$
$$ \lim_{\varepsilon \to 0} \varepsilon^{n/2} \int_{\mathbb{R}^n} T_m (P g_{\varepsilon / p}) \; \overline{Q g_{\varepsilon / p'}} \, dx = \int_{\mathbb{T}^n} \tilde T_m P \; \overline Q \, dx . $$ {#eq:hml-transfer-limit}
Both sides are linear in $P$ and in $\overline Q$, so let $P = e_k$ and $Q = e_l$. By @thm:ftr-gaussian the transform of $e_k g_{\varepsilon/p}$ is $(p/\varepsilon)^{n/2} e^{-\pi p |\xi - k|^2 / \varepsilon}$. We have $p p' = p + p'$. So by Plancherel's theorem the left side of @eq:hml-transfer-limit before the limit is
$$ \Big( \frac{p + p'}{\varepsilon} \Big)^{n/2} \int_{\mathbb{R}^n} m(\xi) \, e^{-\pi (p |\xi - k|^2 + p' |\xi - l|^2) / \varepsilon} \, d\xi . $$ {#eq:hml-transfer-integral}
For $k = l$ this is the mean of $m$ with a Gaussian of total mass $1$ around $k$, and its width tends to $0$. Since $m$ is bounded and continuous at $k$, the limit is $m(k) = \int_{\mathbb{T}^n} m(k) e_k \overline{e_k} \, dx$. Let $k \ne l$. Since $p, p' > 1$ and $|\xi - k|^2 + |\xi - l|^2 \ge \frac12 |k - l|^2$, one half of the exponent is at most $-\frac{\pi}{4\varepsilon} |k - l|^2$. The other half gives an integral of size $C \varepsilon^{n/2}$. So @eq:hml-transfer-integral tends to $0$, and the right side of @eq:hml-transfer-limit is $0$ too.

Next, for each continuous function $h$ on $\mathbb{T}^n$, as a periodic function on $\mathbb{R}^n$,
$$ \lim_{\varepsilon \to 0} \varepsilon^{n/2} \int_{\mathbb{R}^n} h(x) \, e^{-\pi \varepsilon |x|^2} \, dx = \int_{\mathbb{T}^n} h \, dx . $$ {#eq:hml-gauss-mean}
For $h = e_k$ the left side is $\lim e^{-\pi |k|^2 / \varepsilon}$, which is $1$ for $k = 0$ and $0$ else. Trigonometric polynomials are dense in the continuous functions on $\mathbb{T}^n$ (@thm:sw-complex), and both sides are bounded by $\sup |h|$. So @eq:hml-gauss-mean holds for all $h$.

By Hölder's inequality and the bound for $T_m$,
$$ \Big| \varepsilon^{\frac n2} \int T_m (P g_{\varepsilon / p}) \; \overline{Q g_{\varepsilon / p'}} \, dx \Big| \le \lVert m \rVert_{\mathcal{M}_p} \Big( \varepsilon^{\frac n2} \int |P|^p g_\varepsilon \, dx \Big)^{\frac1p} \Big( \varepsilon^{\frac n2} \int |Q|^{p'} g_\varepsilon \, dx \Big)^{\frac{1}{p'}} . $$
Let $\varepsilon \to 0$. By @eq:hml-transfer-limit and @eq:hml-gauss-mean the integral of $\tilde T_m P \, \overline Q$ over $\mathbb{T}^n$ has an absolute value at most $\lVert m \rVert_{\mathcal{M}_p} \lVert P \rVert_p \lVert Q \rVert_{p'}$. The polynomials $Q$ are dense in $L^{p'}(\mathbb{T}^n)$. This gives @eq:hml-transference.

*The cases $p = 1$ and $p = \infty$.* By rules 2 and 3 of @prop:hml-rules $\lVert m \rVert_{\mathcal{M}_q} \le \lVert m \rVert_{\mathcal{M}_p}$ for $1 < q < \infty$. So @eq:hml-transference holds for $q$, with $\lVert m \rVert_{\mathcal{M}_p}$ on the right. For $q \to p$ the norms of the bounded functions $P$ and $\tilde T_m P$ in $L^q(\mathbb{T}^n)$ tend to those in $L^p(\mathbb{T}^n)$.
:::

::: example ex:hml-partial-sums (Partial sums on the circle)
The partial sum $S_N f = \sum_{|k| \le N} \hat f(k) e_k$ belongs to the numbers $m(k) = 1$ for $|k| \le N$ and $m(k) = 0$ else. The indicator function of $(-N - \frac12, N + \frac12)$ has these values at the integers, and its jumps are not at integers. By @prop:hml-polygon and @thm:hml-transference
$$ \lVert S_N f \rVert_{L^p(\mathbb{T})} \le N_p \, \lVert f \rVert_{L^p(\mathbb{T})} \qquad (N \ge 0, \; 1 < p < \infty) . $$ {#eq:hml-partial-sums}
The constant does not depend on $N$. For $p = 4$ it is $\cot \frac\pi8 = 1 + \sqrt2 = 2.4142$, while the proof of @thm:hht-partial-sums gives $B_4 + 1 = 2 \cot \frac\pi8 + 1 = 5.8284$.
:::

::: corollary cor:hml-square-sums (Sums over squares) {lean="none: new; Mathlib has convergence of Fourier series in L2 only"}
Let $1 < p < \infty$, and for $f \in L^p(\mathbb{T}^n)$ let $S_N f$ be the sum of $\hat f(k) e_k$ over all $k \in \mathbb{Z}^n$ with $|k_i| \le N$ for $i = 1, \dots, n$. Then $\lVert S_N f \rVert_p \le N_p^n \lVert f \rVert_p$, and $S_N f \to f$ in $L^p(\mathbb{T}^n)$ for $N \to \infty$.
:::

::: proof
The indicator function of the cube $(-N - \frac12, N + \frac12)^n$ has a norm at most $N_p^n$ by part 2 of @prop:hml-polygon. It is continuous at the integers, so @thm:hml-transference gives the bound for polynomials. Both sides are continuous on $L^p(\mathbb{T}^n)$, so it holds for all $f$. If $P$ is a polynomial, then $S_N P = P$ for large $N$. Hence $\limsup \lVert S_N f - f \rVert_p \le (N_p^n + 1) \lVert f - P \rVert_p$, and $P$ can be chosen close to $f$.
:::

The proof works for all shapes for which the cuts have bounded norms, such as the dilates of a polygon (@exr:hml-boxes). For the discs $|k| \le N$ it would need the norm of the indicator function of a disc in $\mathcal{M}_p(\mathbb{R}^2)$. @fig:hml-square-disc shows the two sets of frequencies for $N = 8$.

::: figure fig:hml-square-disc {fig=n13-hml-square-disc width=0.8}
The frequencies of the partial sums over a square and over a disc in $\mathbb{Z}^2$ for $N = 8$. The square has $289$ points, and the disc has $197$.
:::

::: check chk:hml-transference
1. Why does the theorem fail for a function $m$ that is $1$ at the integers and $0$ elsewhere?
2. For signs $\varepsilon_k$ let $m(k) = \varepsilon_k$ for $k \in \mathbb{Z}$. Are the norms of $\tilde T_m$ on $L^p(\mathbb{T})$, $p \ne 2$, bounded for all choices of signs?
3. Which bound does the theorem give for the numbers $m(k) = \operatorname{sgn} k$, if we define the function $m$ suitably near $0$?
:::
