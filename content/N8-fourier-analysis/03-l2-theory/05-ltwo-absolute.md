---
title: Absolutely convergent Fourier series
---

When $\sum_n |\hat f(n)| < \infty$, the Fourier series converges uniformly to a continuous function equal to $f$ almost everywhere (@thm:fser-absolute-convergence). Such $f$ form an algebra. If $\sum |\hat f(n)|$ and $\sum |\hat g(n)|$ are finite, then $fg$ has the coefficients
$$ \widehat{fg}(n) = \sum_{m \in \mathbb{Z}} \hat f(m) \, \hat g(n - m) , \qquad \sum_n |\widehat{fg}(n)| \le \sum_m |\hat f(m)| \sum_k |\hat g(k)| , $$
by part 2 of @exr:ltwo-polarized, since $f$ and $g$ lie in $L^2(\mathbb{T})$ (@exr:ltwo-algebra). With the norm $\sum_n |\hat f(n)|$ this is the Wiener algebra, which N7 Chapter 11 studies as a Banach algebra.

@thm:ltwo-sobolev-embedding puts $H^s(\mathbb{T})$ inside the Wiener algebra for $s > \frac12$. Continuity is not enough: there are continuous functions whose Fourier series diverge at a point (@thm:fejr-divergent), and those cannot have $\sum |\hat f(n)| < \infty$. A smoothness condition stated without derivatives is Hölder continuity (@def:mcont-holder). We say that a function $f$ on the circle is Hölder of order $\alpha$ if $|f(x) - f(y)| \le C |x - y|^{\alpha}$ for all real $x, y$, with $f$ read as a $2\pi$-periodic function.

::: theorem thm:ltwo-bernstein (Bernstein's theorem on absolute convergence) {lean="none: Mathlib has no Bernstein theorem on absolute convergence for Hölder functions"}
Let $\frac12 < \alpha \le 1$, and let $f$ be Hölder of order $\alpha$ on the circle with constant $C$. Then $\sum_{n \in \mathbb{Z}} |\hat f(n)| < \infty$, and the Fourier series of $f$ converges absolutely and uniformly to $f$.
:::

This is **Bernstein's theorem on absolute convergence** [@bernstein1914]. The proof bounds the energy of the coefficients over the dyadic blocks $2^j \le |n| < 2^{j+1}$ by Parseval's identity, then turns energy into a sum of absolute values by the Cauchy-Schwarz inequality.

::: proof
For $h > 0$ let $g_h(\theta) = f(\theta + h) - f(\theta - h)$. Then $|g_h| \le C (2h)^{\alpha}$ everywhere, and $\hat g_h(n) = (e^{inh} - e^{-inh}) \hat f(n) = 2 i \sin(nh) \hat f(n)$. Parseval's identity gives
$$ \sum_{n \in \mathbb{Z}} 4 \sin^2(nh) \, |\hat f(n)|^2 = \lVert g_h \rVert_2^2 \le C^2 (2h)^{2\alpha} . $$

Fix $j \ge 0$ and let $B_j$ be the set of $n$ with $2^j \le |n| < 2^{j+1}$. Take $h = \pi / 2^{j+2}$. For $n \in B_j$, $|n| h$ lies in $[\frac{\pi}{4}, \frac{\pi}{2})$, so $\sin^2(nh) \ge \frac12$. Keeping only these $n$,
$$ \sum_{n \in B_j} |\hat f(n)|^2 \le \frac{C^2}{2} \Big( \frac{\pi}{2^{j+1}} \Big)^{2\alpha} . $$

The block $B_j$ has $2^{j+1}$ elements, so the Cauchy-Schwarz inequality gives
$$ \sum_{n \in B_j} |\hat f(n)| \le 2^{(j+1)/2} \Big( \sum_{n \in B_j} |\hat f(n)|^2 \Big)^{1/2} \le \frac{C \pi^{\alpha}}{\sqrt 2} \, 2^{(j+1)(1/2 - \alpha)} . $$
Since $\alpha > \frac12$, the right side is a geometric series in $j$ with ratio $2^{1/2 - \alpha} < 1$. Summing over $j \ge 0$ and adding $|\hat f(0)|$ gives $\sum_n |\hat f(n)| < \infty$. The series converges to $f$ everywhere by @thm:fser-absolute-convergence, since $f$ is continuous.
:::

The exponent $\frac12$ cannot be lowered [@katznelson2004, Chapter I]. The Rudin-Shapiro polynomial $P_k$ has $2^k$ coefficients equal to $\pm 1$, at the indices $0, \dots, 2^k - 1$, and supremum at most $2^{(k+1)/2}$. So $e^{i 2^k \theta} P_k(\theta)$ has its $2^k$ coefficients at the positive indices of the block $B_k$. Let $f = \sum_{k \ge 0} 2^{-k} e^{i 2^k \theta} P_k$. Bernstein's inequality $\lVert p' \rVert_\infty \le m \lVert p \rVert_\infty$, for trigonometric polynomials $p$ of degree $m$, bounds the derivatives of the terms. With it, $f$ is Hölder of order $\frac12$, while $\sum |\hat f(n)| = \sum_k 1 = \infty$.

The function $f(\theta) = |\theta|^{0.6}$ on $[-\pi, \pi]$ is Hölder of order $0.6$, since $|x^{0.6} - y^{0.6}| \le |x - y|^{0.6}$ (@ex:mcont-powers). It has no derivative at $0$. Its coefficients are of the order $|n|^{-1.6}$, so it lies in $H^s(\mathbb{T})$ exactly for $s < 1.1$, and @thm:ltwo-sobolev-embedding applies as well. For $n \ne 0$, an integration by parts gives
$$ \hat f(n) = -\frac{0.6}{\pi n} \int_0^{\pi} \theta^{-0.4} \sin(n\theta) \, d\theta < 0 , $$
since $\theta^{-0.4}$ decreases and the integral is a sum of lobes of alternating signs and decreasing sizes. At $\theta = 0$ the series gives $\sum_n \hat f(n) = f(0) = 0$, so
$$ \sum_{n \in \mathbb{Z}} |\hat f(n)| = 2 \hat f(0) = \frac{2}{2\pi} \int_{-\pi}^{\pi} |\theta|^{0.6} \, d\theta = \frac{\pi^{0.6}}{0.8} \approx 2.4843 . $$
@fig:ltwo-holder compares these partial sums with those of the square wave, which grow like $\frac{2}{\pi} \log N$.

::: figure fig:ltwo-holder {fig=n8-ltwo-holder width=0.95}
(a) The function $|\theta|^{0.6}$ on $[-\pi, \pi]$, Hölder of order $0.6$. (b) The partial sums $\sum_{|n| \le N} |\hat f(n)|$ for $N$ up to $1000$, on a logarithmic $N$-axis. For $|\theta|^{0.6}$ they increase to $\pi^{0.6}/0.8 \approx 2.4843$ (dashed). For the square wave they grow without bound, like $\frac{2}{\pi} \log N$.
:::

The Wiener algebra has an inverse property that Wiener proved in his work on Tauberian theorems [@wiener1932]. If $\sum |\hat f(n)| < \infty$ and $f(\theta) \ne 0$ for every $\theta$, then $1/f$ also has an absolutely convergent Fourier series. This is Wiener's lemma. The coefficients of $1/f$ have no finite formula in terms of the $\hat f(n)$, so a direct estimate is out of reach. Gelfand's proof [@gelfand1941] finds the maximal ideals of the Wiener algebra, which are the point evaluations, and is given in N7 Chapter 11. @exr:ltwo-wiener-inverse checks the lemma for $2 + \cos \theta$.

::: check chk:ltwo-absolute
1. Compute the coefficients of $e_1 \cdot (1 + e_{-1})$ by the convolution formula, and check them by expanding the product.
2. The triangle wave is Hölder of order $1$. What does @thm:ltwo-bernstein give for it, and what does the formula $|\hat f(n)| = \frac{2}{\pi n^2}$ give?
3. Which hypothesis of @thm:ltwo-bernstein fails for the square wave?
:::
