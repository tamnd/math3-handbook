---
title: Good kernels
---

What must a kernel do so that its convolutions with $f$ converge to $f$? Three properties are enough.

::: definition def:fejr-good-kernel (Approximate identity)
A sequence $(K_n)_{n \ge 0}$ of integrable functions on the circle is an **approximate identity**, or a sequence of **good kernels**, if

1. $\frac{1}{2\pi} \int_{-\pi}^{\pi} K_n(t) \, dt = 1$ for every $n$;
2. there is a number $A$ with $\frac{1}{2\pi} \int_{-\pi}^{\pi} |K_n(t)| \, dt \le A$ for every $n$;
3. for every $\delta \in (0, \pi)$, $\int_{\delta \le |t| \le \pi} |K_n(t)| \, dt \to 0$ as $n \to \infty$.

The same words apply to a family $(K_r)_{0 \le r < 1}$, with $r \to 1$ in place of $n \to \infty$.
:::

If every $K_n \ge 0$, property 2 follows from property 1 with $A = 1$. The Dirichlet kernels fail properties 2 and 3.

N5 Section 8.4 met such a family, the Poisson kernels $P_r$ (@prop:harm-kernel-properties), and promised that the pattern returns for Fourier series. N6 proved it on $\mathbb{R}^n$ for dilations (@prop:ldiff-approximate-identity). The next theorem is the form on the circle.

For a function $f$ on the circle and a real $t$, write $\tau_t f(\theta) = f(\theta - t)$, and $\lVert g \rVert_p = \big( \frac{1}{2\pi} \int_{-\pi}^{\pi} |g|^p \big)^{1/p}$.

::: theorem thm:fejr-good-kernel (Convolution with good kernels)
Let $(K_n)$ be good kernels, with the bound $A$ of property 2.

1. If $f$ is bounded and integrable, and continuous at $\theta$, then $K_n * f(\theta) \to f(\theta)$.
2. If $f$ is continuous on the circle, then $K_n * f \to f$ uniformly.
3. If $1 \le p < \infty$ and $f \in L^p(\mathbb{T})$, then $\lVert K_n * f - f \rVert_p \to 0$.
4. If every $K_n$ is even, and $f$ is bounded and integrable with one-sided limits at $\theta$, then $K_n * f(\theta) \to \frac12 \big( f(\theta+) + f(\theta-) \big)$.
:::

::: proof
By property 1, $f(\theta) = \frac{1}{2\pi} \int K_n(t) f(\theta) \, dt$, so
$$ K_n * f(\theta) - f(\theta) = \frac{1}{2\pi} \int_{-\pi}^{\pi} K_n(t) \big( f(\theta - t) - f(\theta) \big) \, dt . $$ {#eq:fejr-good-difference}

Part 1. Let $\varepsilon > 0$, and choose $\delta \in (0, \pi)$ with $|f(\theta - t) - f(\theta)| < \varepsilon$ for $|t| < \delta$. Split @eq:fejr-good-difference at $|t| = \delta$. The inner part is at most $\varepsilon A$ by property 2, and the outer part is at most $\frac{2 \lVert f \rVert_\infty}{2\pi} \int_{\delta \le |t| \le \pi} |K_n|$, which tends to $0$ by property 3. So $\limsup_n |K_n * f(\theta) - f(\theta)| \le \varepsilon A$ for every $\varepsilon > 0$.

Part 2. A continuous $f$ on the circle is uniformly continuous, so one $\delta$ serves every $\theta$ in part 1, and the bound does not depend on $\theta$.

Part 3. Let $\omega(t) = \lVert \tau_t f - f \rVert_p^p$. With $F$ the periodic $f$ times the indicator of $[-2\pi, 2\pi]$, $\omega(t) \le \frac{1}{2\pi} \int_{\mathbb{R}} |F(x - t) - F(x)|^p \, dx$ for $|t| \le \pi$, so $\omega(t) \to 0$ as $t \to 0$ by @prop:lsp-translation. Also $\omega(t) \le 2^p \lVert f \rVert_p^p$.

For $p > 1$, let $q$ be the conjugate exponent and write $|K_n| = |K_n|^{1/p} |K_n|^{1/q}$. Hölder's inequality in @eq:fejr-good-difference gives, for each $\theta$,
$$ |K_n * f(\theta) - f(\theta)|^p \le A^{p-1} \, \frac{1}{2\pi} \int_{-\pi}^{\pi} |K_n(t)| \, |f(\theta - t) - f(\theta)|^p \, dt , $$
and this holds for $p = 1$ as well. Take the mean over $\theta$ and exchange the integrals by Tonelli's theorem:
$$ \lVert K_n * f - f \rVert_p^p \le A^{p-1} \, \frac{1}{2\pi} \int_{-\pi}^{\pi} |K_n(t)| \, \omega(t) \, dt . $$
Split at $|t| = \delta$ as in part 1, with $\omega < \varepsilon$ for $|t| < \delta$ and $\omega$ bounded; the limit superior is at most $A^p \varepsilon$.

Part 4. Since $K_n$ is even, $\frac{1}{2\pi} \int_0^\pi K_n = \frac12$, and the folding of @eq:fejr-symmetric gives
$$ K_n * f(\theta) - c = \frac{1}{2\pi} \int_0^\pi K_n(t) \varphi(t) \, dt , \qquad c = \tfrac12 \big( f(\theta+) + f(\theta-) \big) , $$
with $\varphi(t) = f(\theta + t) + f(\theta - t) - 2c$. Now $\varphi(t) \to 0$ as $t \to 0+$ and $|\varphi| \le 4 \lVert f \rVert_\infty$, and the argument of part 1 applies.
:::

@fig:fejr-good-kernel shows good kernels from N3. Landau's kernels of @eq:sw-landau use $1 - t^2$ on $[-1, 1]$; on the circle $\cos^2 \frac{t}{2}$ takes its place.

::: example ex:fejr-landau-kernel (Landau's kernels on the circle)
Let $V_n(t) = \kappa_n \cos^{2n} \frac{t}{2}$, with $\kappa_n > 0$ chosen so that $V_n$ has mean $1$. In the integral for the mean, put $s = \sin \frac{t}{2}$. Then $dt = 2 \, ds / \sqrt{1 - s^2} \ge 2 \, ds$, so with $c_n$ from @eq:sw-landau,
$$ \frac{1}{2\pi} \int_{-\pi}^{\pi} \cos^{2n} \frac{t}{2} \, dt \ge \frac{1}{2\pi} \int_{-1}^{1} (1 - s^2)^n \, 2 \, ds = \frac{1}{\pi c_n} > \frac{1}{\pi \sqrt n} $$
by part 2 of @lem:sw-landau-kernel. So $\kappa_n < \pi \sqrt n$. The $V_n$ are positive with mean $1$, and for $\delta \le |t| \le \pi$,
$$ V_n(t) \le \pi \sqrt n \, \cos^{2n} \frac{\delta}{2} \to 0 , $$
since $\cos \frac{\delta}{2} < 1$. So the $V_n$ are good kernels. Since $\cos^2 \frac{t}{2} = \frac{1}{4} (2 + e^{it} + e^{-it})$, $V_n$ and $V_n * f$ are trigonometric polynomials of degree $n$, and part 2 of @thm:fejr-good-kernel proves @cor:sw-trigonometric again.
:::

::: figure fig:fejr-good-kernel {fig=n8-fejr-good-kernel width=0.95}
(a) Landau's kernels $V_5$, $V_{20}$ and $V_{80}$ on the circle, with the peaks $\kappa_5 = 4.06$, $\kappa_{20} = 7.98$ and $\kappa_{80} = 15.88$; the band $|t| < 0.5$ is shaded. (b) The mass $\frac{1}{2\pi} \int_{\delta \le |t| \le \pi} V_n$ outside the band, for $\delta = 0.5$ and $\delta = 0.25$ and $n \le 60$. It tends to $0$ for each $\delta$, more slowly for the smaller $\delta$.
:::

The weights $\hat V_n(k)$ are not means of partial sums. The next section finds good kernels that are.

::: check chk:fejr-good-kernels
1. Show that $K_n = (n + 1) \mathbf{1}_{[0, 2\pi/(n+1)]}$ is a sequence of good kernels. Is $K_n * f$ a trigonometric polynomial?
2. Why does property 2 follow from property 1 when $K_n \ge 0$?
3. Which property of good kernels fails for $K_n(t) = 1 + 2 \cos nt$?
:::
