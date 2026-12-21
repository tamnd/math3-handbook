---
title: Good kernels
---

The Dirichlet kernel concentrates its peak at $0$ but keeps its side waves. This section asks what a kernel must do so that its convolutions with $f$ converge to $f$. Three properties are enough.

::: definition def:fejr-good-kernel (Approximate identity)
A sequence $(K_n)_{n \ge 0}$ of integrable functions on the circle is an **approximate identity**, or a sequence of **good kernels**, if

1. $\frac{1}{2\pi} \int_{-\pi}^{\pi} K_n(t) \, dt = 1$ for every $n$;
2. there is a number $A$ with $\frac{1}{2\pi} \int_{-\pi}^{\pi} |K_n(t)| \, dt \le A$ for every $n$;
3. for every $\delta \in (0, \pi)$, $\int_{\delta \le |t| \le \pi} |K_n(t)| \, dt \to 0$ as $n \to \infty$.

The same words apply to a family $(K_r)_{0 \le r < 1}$, with $r \to 1$ in place of $n \to \infty$.
:::

If every $K_n \ge 0$, property 2 follows from property 1 with $A = 1$. The Dirichlet kernels have property 1, but not property 2, since $\lVert D_N \rVert_1 = L_N$ is unbounded, and not property 3, since their side waves keep the size $1/|\sin \frac{t}{2}|$.

N5 Section 8.4 met such a family: the Poisson kernel $P_r$ is positive, has mean $1$, and its maximum on $\delta \le |t| \le \pi$ tends to $0$ as $r \to 1$ (@prop:harm-kernel-properties). That section noted that this is the pattern of an approximate identity, and that it returns in the theory of Fourier series. N6 proved the pattern on $\mathbb{R}^n$ for the dilations $\varphi_\varepsilon$ of one bounded function (@prop:ldiff-approximate-identity). The next theorem is the form on the circle.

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

Part 1. Let $\varepsilon > 0$, and choose $\delta \in (0, \pi)$ with $|f(\theta - t) - f(\theta)| < \varepsilon$ for $|t| < \delta$. Split @eq:fejr-good-difference at $|t| = \delta$. The part with $|t| < \delta$ is at most $\varepsilon A$ by property 2. The part with $\delta \le |t| \le \pi$ is at most $\frac{2 \lVert f \rVert_\infty}{2\pi} \int_{\delta \le |t| \le \pi} |K_n|$, which tends to $0$ by property 3. So $\limsup_n |K_n * f(\theta) - f(\theta)| \le \varepsilon A$ for every $\varepsilon > 0$.

Part 2. A continuous $f$ on the circle is bounded and uniformly continuous, so one $\delta$ serves every $\theta$ in part 1. The bound $\varepsilon A + \frac{\lVert f \rVert_\infty}{\pi} \int_{\delta \le |t| \le \pi} |K_n|$ does not depend on $\theta$.

Part 3. Let $\omega(t) = \lVert \tau_t f - f \rVert_p^p$. For $|t| \le \pi$ and $|\theta| \le \pi$, the point $\theta - t$ lies in $[-2\pi, 2\pi]$. So if $F$ is the periodic $f$ times the indicator of $[-2\pi, 2\pi]$, then $\omega(t) \le \frac{1}{2\pi} \int_{\mathbb{R}} |F(x - t) - F(x)|^p \, dx$. By @prop:lsp-translation, $\omega(t) \to 0$ as $t \to 0$. Also $\omega(t) \le 2^p \lVert f \rVert_p^p$, by the triangle inequality and the invariance of the norm under $\tau_t$.

For $p > 1$, let $q$ be the conjugate exponent and write $|K_n| = |K_n|^{1/p} |K_n|^{1/q}$. Hölder's inequality in @eq:fejr-good-difference gives, for each $\theta$,
$$ |K_n * f(\theta) - f(\theta)|^p \le A^{p-1} \, \frac{1}{2\pi} \int_{-\pi}^{\pi} |K_n(t)| \, |f(\theta - t) - f(\theta)|^p \, dt , $$
and this holds for $p = 1$ as well. Take the mean over $\theta$ and exchange the integrals by Tonelli's theorem:
$$ \lVert K_n * f - f \rVert_p^p \le A^{p-1} \, \frac{1}{2\pi} \int_{-\pi}^{\pi} |K_n(t)| \, \omega(t) \, dt . $$
Now split at $|t| = \delta$ as in part 1, with $\omega(t) < \varepsilon$ for $|t| < \delta$. The limit superior is at most $A^p \varepsilon$.

Part 4. Since $K_n$ is even, $\frac{1}{2\pi} \int_0^\pi K_n = \frac12$, and the folding of @eq:fejr-symmetric gives
$$ K_n * f(\theta) - c = \frac{1}{2\pi} \int_0^\pi K_n(t) \varphi(t) \, dt , \qquad c = \tfrac12 \big( f(\theta+) + f(\theta-) \big) , $$
with $\varphi(t) = f(\theta + t) + f(\theta - t) - 2c$. Now $\varphi(t) \to 0$ as $t \to 0+$ and $|\varphi| \le 4 \lVert f \rVert_\infty$, and the argument of part 1 applies.
:::

Part 1 is a statement at points of continuity. N6 proved more for its kernels: convergence at every Lebesgue point. That needs a bound on the size of $K_n$ and not only on its mean, and Section 2.5 proves it for the Fejér kernel.

@fig:fejr-good-kernel shows a sequence of good kernels from N3. Landau's kernels of @eq:sw-landau are polynomials in $t$ on $[-1, 1]$. On the circle the role of $1 - t^2$ is played by $\cos^2 \frac{t}{2} = \frac{1 + \cos t}{2}$.

::: example ex:fejr-landau-kernel (Landau's kernels on the circle)
Let $V_n(t) = \kappa_n \cos^{2n} \frac{t}{2}$, with $\kappa_n > 0$ chosen so that $V_n$ has mean $1$. In the integral for the mean, put $s = \sin \frac{t}{2}$. Then $dt = 2 \, ds / \sqrt{1 - s^2} \ge 2 \, ds$, so with $c_n$ from @eq:sw-landau,
$$ \frac{1}{2\pi} \int_{-\pi}^{\pi} \cos^{2n} \frac{t}{2} \, dt \ge \frac{1}{2\pi} \int_{-1}^{1} (1 - s^2)^n \, 2 \, ds = \frac{1}{\pi c_n} > \frac{1}{\pi \sqrt n} $$
by part 2 of @lem:sw-landau-kernel. So $\kappa_n < \pi \sqrt n$. The $V_n$ are positive with mean $1$, and for $\delta \le |t| \le \pi$,
$$ V_n(t) \le \pi \sqrt n \, \cos^{2n} \frac{\delta}{2} \to 0 , $$
since $\cos \frac{\delta}{2} < 1$. So $(V_n)$ is a sequence of good kernels. Since $\cos^2 \frac{t}{2} = \frac{1}{4} (2 + e^{it} + e^{-it})$, $V_n$ is a trigonometric polynomial of degree $n$. Then $V_n * f(\theta) = \sum_{|k| \le n} \hat V_n(k) \hat f(k) e^{ik\theta}$ is a trigonometric polynomial too, and part 2 of @thm:fejr-good-kernel gives a second proof that trigonometric polynomials are dense in $C(\mathbb{T})$ (@cor:sw-trigonometric).
:::

::: figure fig:fejr-good-kernel {fig=n8-fejr-good-kernel width=0.95}
(a) Landau's kernels $V_5$, $V_{20}$ and $V_{80}$ on the circle, with the peaks $\kappa_5 = 4.06$, $\kappa_{20} = 7.98$ and $\kappa_{80} = 15.88$; the band $|t| < 0.5$ is shaded. (b) The mass $\frac{1}{2\pi} \int_{\delta \le |t| \le \pi} V_n$ outside the band, for $\delta = 0.5$ and $\delta = 0.25$ and $n \le 60$. It tends to $0$ for each $\delta$, more slowly for the smaller $\delta$.
:::

The kernels $V_n * f$ use the coefficients $\hat f(k)$ with the weights $\hat V_n(k)$, which are not $1$ for $|k| \le n$. They give good approximations, but not means of the partial sums. The next section finds good kernels made from the partial sums themselves.

::: check chk:fejr-good-kernels
1. Show that $K_n = (n + 1) \mathbf{1}_{[0, 2\pi/(n+1)]}$ is a sequence of good kernels. Is $K_n * f$ a trigonometric polynomial?
2. Why does property 2 follow from property 1 when $K_n \ge 0$?
3. Which property of good kernels fails for $K_n(t) = 1 + 2 \cos nt$?
:::
