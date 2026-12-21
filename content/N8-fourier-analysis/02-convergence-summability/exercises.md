---
title: Exercises
---

::: exercise exr:fejr-kernels-at-zero {level=1}
Show that $D_N(0) = 2N + 1$ and $F_N(0) = N + 1$ in two ways: from the sums of exponentials, and as the limits of the closed forms of @prop:fejr-dirichlet-formula and @prop:fejr-fejer-formula as $t \to 0$.
:::

::: exercise exr:fejr-grandi {level=1}
Compute the partial sums $s_N$ and the Cesàro means $\sigma_0, \sigma_1, \sigma_2, \sigma_3$ of Grandi's series $1 - 1 + 1 - 1 + \dots$. Find closed forms for $\sigma_N$ with $N$ even and $N$ odd, and show that $\sigma_N \to \frac12$.
:::

::: exercise exr:fejr-abel-sum {level=1}
Differentiate $\sum_{n \ge 0} (-1)^n r^n = \frac{1}{1 + r}$ to show that $\sum_{n \ge 0} (-1)^n n r^n = -\frac{r}{(1 + r)^2}$ for $0 \le r < 1$. Conclude that the series $\sum (-1)^n n = 0 - 1 + 2 - 3 + \dots$ is Abel summable to $-\frac14$.
:::

::: exercise exr:fejr-square-quarter {level=1}
Use @ex:fejr-pointwise-waves at $\theta = \frac{\pi}{4}$ to show that $1 + \frac13 - \frac15 - \frac17 + \frac19 + \frac{1}{11} - \dots = \frac{\pi}{2\sqrt2}$, where the signs repeat in the pattern $+ + - -$.
:::

::: exercise exr:fejr-cesaro-trig {level=1}
Let $P(\theta) = \cos \theta + \cos 2\theta$. Compute $\sigma_N P$ for every $N \ge 0$ from @eq:fejr-fejer-mean, and find $\lVert \sigma_N P - P \rVert_\infty$ for $N \ge 2$. Why is $S_N P = P$ for $N \ge 2$, while $\sigma_N P \ne P$ for every $N$?
:::

::: exercise exr:fejr-fejer-square {level=2}
Show that $\big| \sum_{k=0}^{N} e^{ikt} \big|^2 = \sum_{n=-N}^{N} (N + 1 - |n|) e^{int}$, and conclude that $F_N(t) = \frac{1}{N + 1} \big| \sum_{k=0}^{N} e^{ikt} \big|^2$. Deduce again that $F_N \ge 0$ and that $F_N$ has mean $1$, and recover the closed form of part 3 of @prop:fejr-fejer-formula from the geometric sum.
:::

::: exercise exr:fejr-poisson-lebesgue {level=2}
1. Show that $1 - \cos t \ge \frac{2t^2}{\pi^2}$ for $|t| \le \pi$, and deduce that $P_r(t) \le \min \big( \frac{2}{1 - r}, \frac{\pi^2 (1 - r)}{t^2} \big)$ for $\frac12 \le r < 1$ and $0 < |t| \le \pi$.
2. Show as in @cor:fejr-lebesgue-points, with $a = 1 - r$, that $A_r f(\theta) \to f(\theta)$ at every Lebesgue point $\theta$ of $f \in L^1(\mathbb{T})$.
:::

::: exercise exr:fejr-holder {level=2}
Let $f$ be integrable on the circle, and let $|f(\theta + t) - f(\theta)| \le K |t|^\alpha$ for $|t| \le \eta$, with constants $K$, $\eta > 0$ and $0 < \alpha \le 1$. Show that Dini's test (@thm:fejr-dini) holds at $\theta$ with $c = f(\theta)$, so $S_N f(\theta) \to f(\theta)$. Apply this to $f(\theta) = \sqrt{|\theta|}$ on $[-\pi, \pi]$ at $\theta = 0$.
:::

::: exercise exr:fejr-abel-not-cesaro {level=2}
For the series $\sum_{n \ge 0} (-1)^n n$ show that $s_{2k} = k$ and $s_{2k+1} = -(k + 1)$, and that $\sigma_{2k} = 0$ and $\sigma_{2k+1} = -\frac12$. So the series has no Cesàro sum, although its Abel sum is $-\frac14$ (@exr:fejr-abel-sum). Which hypothesis of @prop:fejr-cesaro-abel fails for the converse?
:::

::: exercise exr:fejr-vallee-poussin {level=2}
Let $T_N = 2 F_{2N+1} - F_N$, the de la Vallée Poussin kernel.

1. Show that $\hat T_N(n) = 1$ for $|n| \le N + 1$, so $T_N * P = P$ for every trigonometric polynomial $P$ of degree at most $N + 1$.
2. Show that $(T_N)$ is a sequence of good kernels with the bound $A = 3$, although $T_N$ takes negative values.
3. Let $f$ be continuous and $P$ of degree at most $N$. Show that $\lVert T_N * f - f \rVert_\infty \le 4 \lVert f - P \rVert_\infty$.
:::

::: exercise exr:fejr-rate {level=3}
Let $f$ be Lipschitz on the circle: $|f(x) - f(y)| \le K |x - y|$ for $|x - y| \le \pi$, with the distance taken on the circle.

1. Show that $\lVert \sigma_N f - f \rVert_\infty \le \frac{K}{\pi} \int_0^\pi t F_N(t) \, dt$.
2. Split at $a = \frac{1}{N + 1}$ and use part 4 of @prop:fejr-fejer-formula to get
$$ \lVert \sigma_N f - f \rVert_\infty \le \frac{K}{\pi} \Big( \frac{1}{2(N + 1)} + \frac{\pi^2 \log (\pi (N + 1))}{N + 1} \Big) . $$
3. For $f = \cos \theta$ show that $\lVert \sigma_N f - f \rVert_\infty = \frac{1}{N + 1}$ for $N \ge 1$. So the order $\frac{1}{N}$ cannot be improved, whatever the smoothness of $f$.
:::

::: exercise exr:fejr-jordan-tauber {level=3}
This exercise gives a second proof of @thm:fejr-jordan for a function $f$ of bounded variation on $[-\pi, \pi]$, with the total variation $V$.

1. Write $f = f(-\pi) + p - q$ with $p$, $q$ increasing and $p(-\pi) = q(-\pi) = 0$ (@thm:bv-jordan). Use the layer cake formula of the proof of @thm:fejr-jordan to show that $|\hat f(n)| \le \frac{V}{\pi |n|}$ for $n \ne 0$.
2. Hardy's Tauberian theorem: let $\sum a_n$ be Cesàro summable to $s$ with $n |a_n| \le C$ for all $n \ge 1$. For $M > N$ show
$$ s_N - \sigma_M = \frac{N + 1}{M - N} (\sigma_M - \sigma_N) - \frac{1}{M - N} \sum_{k=N+1}^{M} (s_k - s_N) , $$
and with $M = \lfloor (1 + \varepsilon) N \rfloor$ deduce $\limsup_N |s_N - s| \le C \varepsilon$. So $s_N \to s$.
3. Combine parts 1 and 2 with part 3 of @thm:fejr-fejer to prove @thm:fejr-jordan for such $f$.
:::

::: exercise exr:fejr-gibbs-sawtooth {level=3}
Let $Q_N(x) = \sum_{k=1}^{N} \frac{\sin kx}{k}$, the partial sums of the sawtooth $\frac{\pi - x}{2}$ of @ex:cip-sawtooth.

1. Show that $Q_N(x) = \frac12 \int_0^x D_N(t) \, dt - \frac{x}{2}$.
2. With $h$ as in the proof of @lem:fejr-dirichlet-integrals, show that $Q_N(x) = \operatorname{Si} \big( (N + \frac12) x \big) - \frac{x}{2} + R_N(x)$, where $R_N(x) = \frac12 \int_0^x h(t) \sin \big( (N + \frac12) t \big) \, dt$. Integrate by parts to show $|R_N(x)| \le \frac{C}{N}$ for $0 \le x \le \pi$, with $C$ independent of $x$ and $N$.
3. Deduce that $\max_{[0, \pi]} Q_N \to \operatorname{Si}(\pi)$, that $Q_N \to \frac{\pi - x}{2}$ uniformly on $[\delta, \pi]$ for each $\delta > 0$, and that the overshoot is $(\operatorname{Si}(\pi) - \frac{\pi}{2})/\pi = 0.0895$ of the jump $\pi$.
:::

::: exercise exr:fejr-tauber {level=3 source=tauber1897}
Tauber proved in 1897 that an Abel summable series with small terms converges. Let $\sum a_n$ be Abel summable to $s$, with $n a_n \to 0$. Show that
$$ \Big| s_N - \sum_n a_n r^n \Big| \le (1 - r) \sum_{n \le N} n |a_n| + \frac{1}{N (1 - r)} \sup_{n > N} n |a_n| , $$
take $r = 1 - \frac1N$, and conclude that $s_N \to s$. Then use @exr:fejr-abel-not-cesaro to show that the hypothesis $n a_n \to 0$ cannot be dropped.
:::

::: exercise exr:fejr-lebesgue-fejer-1900 {level=4 source=fejer1900}
Fejér proved that the means converge to $\frac12 (f(\theta+) + f(\theta-))$ at each point where the one-sided limits exist. Prove a stronger form for unbounded functions. Let $f \in L^1(\mathbb{T})$, let $c$ be a number, and let
$$ \int_0^h |f(\theta + t) + f(\theta - t) - 2c| \, dt = o(h) \qquad (h \to 0+) . $$

1. Show that $\sigma_N f(\theta) \to c$, by the splitting of the proof of @cor:fejr-lebesgue-points.
2. Deduce Fejér's result for integrable $f$ with one-sided limits at $\theta$, bounded or not away from $\theta$.
3. Let $f(\theta) = \log |\theta|$ on $[-\pi, \pi]$ and $\theta_0 = \frac{\pi}{2}$. Which of Dini's test, the Dirichlet-Jordan test and part 1 apply at $\theta_0$? Which apply at $0$?
:::

::: exercise exr:fejr-dense-divergence {level=4 source=duboisreymond1876}
Du Bois-Reymond found a continuous function whose Fourier series diverges at a point. This exercise spreads the divergence to a dense set. Let $x_1, x_2, \dots$ be a sequence of points of the circle in which every rational multiple of $\pi$ occurs infinitely often, and let $f(\theta) = \sum_q \frac{1}{q^2} B_{m_q, n_q}(\theta - x_q)$, with the blocks of @thm:fejr-divergent.

1. Show that $f$ is continuous, and that $S_N$ of a translate is the translate of $S_N$.
2. Show that $S_{m_q} f(x_q) \ge q \log 2 - 2 (1 + \pi) \sum_{p \ge 1} \frac{1}{p^2}$.
3. Conclude that the partial sums of $f$ are unbounded at every rational multiple of $\pi$.
:::

::: exercise exr:fejr-gibbs-compute {level=2 compute=true}
Use @alg:fejr-gibbs to compute the largest value of $S_N w$ on $(0, \pi)$ for $N = 9$, $99$ and $999$, and the point where it is taken. Check the values $1.18233$, $1.17901$ and $1.17898$ and the points $\frac{\pi}{N + 1}$. Then compute $\frac{2}{\pi} \operatorname{Si}(\pi)$ with Simpson's rule, and estimate how fast the peaks approach it.
:::

::: exercise exr:fejr-lean-summable {level=2 lean=true}
In Lean with Mathlib, let `f : C(AddCircle T, ℂ)` be a continuous function on the circle of length `T` whose Fourier coefficients `fourierCoeff f` are summable. Prove that its Fourier series converges to `f x` at every point `x`, in the form `HasSum (fun n : ℤ => fourierCoeff f n * fourier n x) (f x)`. Use `has_pointwise_sum_fourier_series_of_summable`, and compare with the second consequence of Fejér's theorem in Section 2.5.
:::

## Talk about it

- Fourier claimed that an arbitrary function is the sum of its Fourier series. This chapter found that continuous functions may fail and that means succeed. Discuss what "the sum of a series" should mean, and whether Cesàro and Abel sums deserve the name.
- The Gibbs overshoot does not shrink as $N$ grows, yet the series converges at every point. Explain to a classmate how both can be true, with @fig:fejr-gibbs and the difference between pointwise and uniform convergence.
- Teach the idea of a good kernel to someone who knows only averages: why does a weighted average with weights concentrated near $0$ and of total $1$ recover the value of a continuous function? Use @fig:fejr-good-kernel and one formula.
- Project: write a short program that draws $S_N f$ and $\sigma_N f$ for a function of your choice with a jump and a corner, for $N$ up to $200$. Measure the largest error near the jump and away from it, and present the two rates you find.
