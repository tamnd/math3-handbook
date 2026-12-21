---
title: Fejér's theorem
---

The partial sums of a Fourier series may fail to converge, but their averages behave better. The idea of averaging partial sums is older than Fourier analysis, and works for any series.

::: definition def:fejr-cesaro-mean (Cesàro mean)
Let $\sum_{n \ge 0} a_n$ be a series of complex numbers with the partial sums $s_N = a_0 + \dots + a_N$. Its **Cesàro mean** of order $N$ is
$$ \sigma_N = \frac{s_0 + s_1 + \dots + s_N}{N + 1} . $$
The series is Cesàro summable to $s$ if $\sigma_N \to s$. For an integrable $f$ on the circle, the Cesàro means of its Fourier series are $\sigma_N f = \frac{1}{N + 1} \sum_{k=0}^{N} S_k f$, the Fejér means of $f$.
:::

If $s_N \to s$, then $\sigma_N \to s$. Given $\varepsilon > 0$, choose $K$ with $|s_k - s| < \varepsilon$ for $k > K$. Then
$$ |\sigma_N - s| \le \frac{1}{N + 1} \sum_{k=0}^{K} |s_k - s| + \varepsilon , $$
and the first term tends to $0$ as $N \to \infty$. The converse fails: for Grandi's series $1 - 1 + 1 - \dots$ the partial sums are $1, 0, 1, 0, \dots$, and $\sigma_N \to \frac12$. So the Cesàro means assign sums to more series, with no conflict for the convergent ones.

## The Fejér kernel

By @prop:fejr-dirichlet-formula, $\sigma_N f$ is a convolution, with the mean of the Dirichlet kernels as its kernel.

::: definition def:fejr-fejer-kernel (Fejér kernel)
For $N \ge 0$ the **Fejér kernel** is
$$ F_N(t) = \frac{D_0(t) + D_1(t) + \dots + D_N(t)}{N + 1} . $$
:::

::: proposition prop:fejr-fejer-formula (The Fejér kernel)
Let $N \ge 0$.

1. $\sigma_N f = F_N * f$ for every integrable $f$ on the circle.
2. $F_N(t) = \sum_{n=-N}^{N} \big( 1 - \frac{|n|}{N + 1} \big) e^{int}$.
3. $F_N(t) = \dfrac{1}{N + 1} \, \dfrac{\sin^2 \big( (N + 1) t / 2 \big)}{\sin^2 (t / 2)}$ for $t \notin 2\pi\mathbb{Z}$, and $F_N(0) = N + 1$.
4. $F_N \ge 0$, $\frac{1}{2\pi} \int_{-\pi}^{\pi} F_N = 1$, and $F_N(t) \le \min \big( N + 1, \frac{\pi^2}{(N + 1) t^2} \big)$ for $0 < |t| \le \pi$.
:::

::: proof
Part 1 follows from $S_k f = D_k * f$ and the linearity of the convolution.

Part 2. The term $e^{int}$ occurs in $D_k$ exactly when $k \ge |n|$, that is for $N + 1 - |n|$ of the indices $k = 0, \dots, N$. Divide by $N + 1$.

Part 3. The product formula for sines gives $2 \sin \frac{t}{2} \sin \big( (k + \frac12) t \big) = \cos kt - \cos (k + 1) t$. Summed over $k = 0, \dots, N$ the right side telescopes to $1 - \cos (N + 1) t = 2 \sin^2 \frac{(N + 1) t}{2}$. Divide by $2 \sin^2 \frac{t}{2}$:
$$ \sum_{k=0}^{N} D_k(t) = \sum_{k=0}^{N} \frac{\sin \big( (k + \frac12) t \big)}{\sin \frac{t}{2}} = \frac{\sin^2 \big( (N + 1) t / 2 \big)}{\sin^2 (t/2)} . $$
At $t = 0$, part 2 gives $\sum_n \big( 1 - \frac{|n|}{N + 1} \big) = (2N + 1) - \frac{N (N + 1)}{N + 1} = N + 1$.

Part 4. Part 3 shows $F_N \ge 0$, and the mean is the coefficient of $e^{i0t}$ in part 2, which is $1$. By part 2 and the triangle inequality, $F_N(t) \le F_N(0) = N + 1$. By part 3, $\sin^2 \le 1$ in the numerator, and $|\sin \frac{t}{2}| \ge \frac{|t|}{\pi}$ for $|t| \le \pi$, which gives the second bound.
:::

@fig:fejr-fejer compares the two kernels. The Fejér kernel has no negative values, and its side waves have the height about $\frac{1}{(N + 1) \sin^2(t/2)}$, which tends to $0$.

::: figure fig:fejr-fejer {fig=n8-fejr-fejer width=0.95}
The Dirichlet kernel $D_N$ (thin) and the Fejér kernel $F_N$ (thick) for (a) $N = 5$ and (b) $N = 10$. The peaks are $2N + 1$ and $N + 1$. The Fejér kernel is positive, and away from $0$ it is small.
:::

## The theorem

::: theorem thm:fejr-fejer (Fejér's theorem)
Let $f$ be integrable on the circle.

1. If $f$ is continuous, then $\sigma_N f \to f$ uniformly on the circle.
2. If $f \in L^p(\mathbb{T})$ with $1 \le p < \infty$, then $\lVert \sigma_N f - f \rVert_p \to 0$.
3. If $f$ is bounded and has one-sided limits at $\theta$, then $\sigma_N f(\theta) \to \frac12 \big( f(\theta+) + f(\theta-) \big)$.
:::

::: proof
The Fejér kernels are good kernels. Properties 1 and 2 of @def:fejr-good-kernel hold with $A = 1$, by part 4 of @prop:fejr-fejer-formula. For property 3, let $\delta \in (0, \pi)$. On $\delta \le |t| \le \pi$, part 3 gives $F_N(t) \le \frac{1}{(N + 1) \sin^2 (\delta/2)}$, so
$$ \int_{\delta \le |t| \le \pi} F_N(t) \, dt \le \frac{2\pi}{(N + 1) \sin^2 (\delta / 2)} \to 0 . $$
Each $F_N$ is even. Parts 2, 3 and 4 of @thm:fejr-good-kernel give parts 1, 2 and 3.
:::

This is **Fejér's theorem**. Lipót Fejér proved it in 1900, while still a student [@fejer1900]. No condition beyond continuity is needed, in contrast with the tests of Section 2.3. The theorem has three consequences, each a few lines long.

First, the trigonometric polynomials are dense in $C(\mathbb{T})$. Indeed by part 2 of @prop:fejr-fejer-formula,
$$ \sigma_N f(\theta) = \sum_{n=-N}^{N} \Big( 1 - \frac{|n|}{N + 1} \Big) \hat f(n) e^{in\theta} $$ {#eq:fejr-fejer-mean}
is a trigonometric polynomial of degree at most $N$, and it is real when $f$ is real. This is a constructive proof of @cor:sw-trigonometric. N3 Section 14.5 deduced that corollary from the Stone-Weierstrass theorem and promised the present proof, and N3 Section 14.8 recalled the promise.

Second, a function is determined by its coefficients. If $f \in L^1(\mathbb{T})$ and $\hat f(n) = 0$ for every $n$, then $\sigma_N f = 0$ for every $N$, and part 2 with $p = 1$ gives $\lVert f \rVert_1 = 0$, so $f = 0$ almost everywhere.

Third, let $f$ be bounded and continuous at $\theta$. If the series converges at $\theta$, then its sum is $f(\theta)$. The Cesàro means of a convergent sequence tend to its limit, and by part 1 of @thm:fejr-good-kernel these means tend to $f(\theta)$.

::: remark rem:fejr-two-proofs (Two proofs of Fejér's theorem)
N7 Section 5.2 proved part 1 by the Banach-Steinhaus theorem. The maps $\sigma_N$ on $C(\mathbb{T})$ have the norm $1$, since $F_N \ge 0$ has mean $1$. On trigonometric polynomials $\sigma_N P \to P$ by @eq:fejr-fejer-mean. Since these are dense, @thm:omap-banach-steinhaus gives $\sigma_N f \to f$ for every continuous $f$. That proof needs the density, which came from N3. The proof here does not, and it gives the density as a consequence. Both proofs use the same fact, that $F_N$ is positive with mean $1$. The direct proof also gives convergence at points and in $L^p$, and with more care a rate of convergence (@exr:fejr-rate).
:::

## Lebesgue points

The second bound of part 4 of @prop:fejr-fejer-formula says that $F_N$ is at most $N + 1$ near $0$ and decays like $t^{-2}$ away from $0$. This is the shape of the kernels in N6, and it gives convergence at every Lebesgue point. Extend $f$ from $[-\pi, \pi)$ to a periodic function on $\mathbb{R}$, which is locally integrable; a point $\theta$ is a Lebesgue point of $f$ if it is one of this extension in the sense of @def:ldiff-lebesgue-point.

::: corollary cor:fejr-lebesgue-points (Convergence at Lebesgue points)
Let $f \in L^1(\mathbb{T})$. At every Lebesgue point $\theta$ of $f$, $\sigma_N f(\theta) \to f(\theta)$. So $\sigma_N f \to f$ almost everywhere.
:::

::: proof
Let $\Phi(r) = \int_{-r}^{r} |f(\theta - t) - f(\theta)| \, dt$ for $0 < r \le \pi$. Since $\theta$ is a Lebesgue point, $\Phi(r)/(2r) \to 0$ as $r \to 0$. Let $\varepsilon > 0$, and choose $\eta \in (0, \pi]$ with $\Phi(r) \le 2 \varepsilon r$ for $0 < r \le \eta$. Let $N + 1 \ge 1/\eta$ and $a = \frac{1}{N + 1}$, so that $a \le \eta$, and let $J \ge 0$ be the integer with $2^J a \le \eta < 2^{J+1} a$. By part 1 of @prop:fejr-fejer-formula and $F_N \ge 0$ with mean $1$,
$$ |\sigma_N f(\theta) - f(\theta)| \le \frac{1}{2\pi} \int_{-\pi}^{\pi} F_N(t) \, |f(\theta - t) - f(\theta)| \, dt . $$
Split the integral into three parts.

On $|t| \le a$ use $F_N \le N + 1 = \frac1a$. This part is at most $\frac{1}{2\pi a} \Phi(a) \le \frac{\varepsilon}{\pi}$.

On the shell $2^j a < |t| \le 2^{j+1} a$, for $0 \le j < J$, use $F_N(t) \le \frac{\pi^2}{(N + 1) t^2} \le \frac{\pi^2}{4^j a}$. This part is at most $\frac{1}{2\pi} \frac{\pi^2}{4^j a} \Phi(2^{j+1} a) \le \frac{\pi}{2 \cdot 4^j a} \, 2 \varepsilon \, 2^{j+1} a = \frac{2\pi \varepsilon}{2^j}$. The sum over $j$ is at most $4 \pi \varepsilon$.

On $2^J a < |t| \le \pi$, we have $|t| > \frac{\eta}{2}$, so $F_N(t) \le \frac{4 \pi^2}{(N + 1) \eta^2}$. This part is at most $\frac{4 \pi^2}{(N + 1) \eta^2} \big( \lVert f \rVert_1 + |f(\theta)| \big)$, which tends to $0$ as $N \to \infty$.

So $\limsup_N |\sigma_N f(\theta) - f(\theta)| \le (\frac{1}{\pi} + 4\pi) \varepsilon$ for every $\varepsilon > 0$. The periodic extension of $f$ is locally integrable, so by @thm:ldiff-lebesgue-differentiation almost every point is a Lebesgue point.
:::

::: remark rem:fejr-maximal (The maximal Fejér mean)
The same splitting, with $|f(\theta - t)|$ in place of $|f(\theta - t) - f(\theta)|$ and the shells continued up to $\pi$, gives $\sup_N |\sigma_N f(\theta)| \le (\frac{1}{\pi} + 4\pi) \, Mg(\theta)$ for $|\theta| \le \pi$. Here $Mg$ is the maximal function of N6 for $g$, the periodic $f$ times the indicator of $[-2\pi, 2\pi]$. By @thm:ldiff-maximal-inequality, $\sup_N |\sigma_N f|$ exceeds $\alpha$ only on a set of measure at most $\frac{C}{\alpha} \lVert f \rVert_1$. N6 derived the differentiation theorem from such a bound, and the same scheme proves the corollary without Lebesgue points.
:::

::: check chk:fejr-fejer
1. Compute $F_1(t) = 1 + \cos t$ from part 2 of @prop:fejr-fejer-formula, and check part 3 for $N = 1$.
2. What are the Fejér means $\sigma_N f$ of $f(\theta) = \cos 3\theta$ for $N = 0, \dots, 4$, and how fast do they tend to $f$?
3. If $f$ is continuous and $\hat f(n) = \hat g(n)$ for all $n$ with $g$ continuous, why is $f = g$ everywhere and not only almost everywhere?
:::
