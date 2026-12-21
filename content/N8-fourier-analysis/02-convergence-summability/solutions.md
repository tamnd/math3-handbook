---
title: Solutions
---

## Check yourself

::: answer chk:fejr-examples
1. $\sin \frac{k\pi}{2} = (-1)^{(k-1)/2}$ for odd $k$, so $S_N w(\frac{\pi}{2}) = \frac{4}{\pi} (1 - \frac13 + \frac15 - \dots)$, a partial sum of Leibniz's series. The rule predicts $w(\frac{\pi}{2}) = 1$, so the series should be $\frac{\pi}{4}$.
2. $\sin \frac{k\pi}{2}$ is $0$ for even $k$, so $S_N v(\frac{\pi}{2}) = 2 (1 - \frac13 + \frac15 - \dots)$ again, now with the predicted sum $\frac{\pi}{2}$.
3. Near $\pi$, $w$ goes from $1$ to $-1$ and $v$ from $\pi$ to $-\pi$. So $f$ goes from $1 + \pi$ to $-1 - \pi$, and the mean of the two sides is $0$.
:::

::: answer chk:fejr-dirichlet
1. $1 + 2 \cos t = 0$ gives $t = \pm \frac{2\pi}{3}$. The closed form vanishes where $\frac{3t}{2}$ is a nonzero multiple of $\pi$, that is at $t = \frac{2\pi j}{3}$, and in $[-\pi, \pi]$ only $j = \pm 1$ remain.
2. $D_N * f(\theta) = \frac{1}{2\pi} \int D_N(t) e^{ik(\theta - t)} \, dt = e^{ik\theta} \sum_{|n| \le N} \frac{1}{2\pi} \int e^{i(n - k)t} \, dt$. The mean of $e^{i(n-k)t}$ is $1$ for $n = k$ and $0$ otherwise.
3. $L_N = \frac{1}{2\pi} \int |D_N| \ge \big| \frac{1}{2\pi} \int D_N \big| = 1$.
:::

::: answer chk:fejr-pointwise
1. $0$. By @prop:fejr-localization, $S_N f(0)$ has the same limit behaviour as $S_N 0(0) = 0$.
2. The hypothesis makes $G = \varphi \cot \frac{t}{2}$ integrable. The term with $\cos Nt$ needs only that $\varphi$ is integrable, which holds since $f$ is.
3. At $0$ the one-sided limits are $1$ and $0$, so the limit is $\frac12$. At $\frac{\pi}{2}$ the function is continuous, and the limit is $1$. At $\pi$ the left limit is $1$ and the right limit is $f(-\pi+) = 0$, so the limit is $\frac12$.
:::

::: answer chk:fejr-good-kernels
1. $K_n \ge 0$ and $\frac{1}{2\pi} (n + 1) \frac{2\pi}{n + 1} = 1$, so properties 1 and 2 hold with $A = 1$. For a given $\delta$, $K_n = 0$ on $\delta \le |t| \le \pi$ once $\frac{2\pi}{n + 1} < \delta$. The convolution $K_n * f(\theta)$ is the mean of $f$ over $[\theta - \frac{2\pi}{n+1}, \theta]$, which is not a trigonometric polynomial in general.
2. If $K_n \ge 0$, then $|K_n| = K_n$ and the mean of $|K_n|$ is $1$.
3. Property 3. The mean of $|1 + 2 \cos nt|$ over $\delta \le |t| \le \pi$ does not tend to $0$: with $u = nt$ it tends to $\frac{\pi - \delta}{\pi}$ times the mean of $|1 + 2 \cos u|$ over a period.
:::

::: answer chk:fejr-fejer
1. Part 2 gives $F_1(t) = \frac12 e^{-it} + 1 + \frac12 e^{it} = 1 + \cos t$. Part 3 gives $\frac12 \sin^2 t / \sin^2 \frac{t}{2} = \frac12 \cdot 4 \cos^2 \frac{t}{2} = 1 + \cos t$.
2. By @eq:fejr-fejer-mean, $\sigma_N f = 0$ for $N = 0, 1, 2$, $\sigma_3 f = \frac14 \cos 3\theta$ and $\sigma_4 f = \frac25 \cos 3\theta$. In general $\sigma_N f = (1 - \frac{3}{N + 1}) \cos 3\theta$ for $N \ge 3$, with the error $\frac{3}{N + 1}$ in the sup norm.
3. $f - g$ is continuous with all coefficients $0$, so its Fejér means are $0$. By part 1 of @thm:fejr-fejer they converge to $f - g$ uniformly, so $f - g = 0$ at every point.
:::

::: answer chk:fejr-abel
1. $\cos 2\theta = \frac12 (e^{2i\theta} + e^{-2i\theta})$, so $A_r f(\theta) = r^2 \cos 2\theta$. With $z = re^{i\theta} = x + iy$ this is $\operatorname{Re} z^2 = x^2 - y^2$, the harmonic function of N5.
2. $P_{0.8}(\pi) = \frac{0.36}{1 + 1.6 + 0.64} = \frac{1}{9}$, which is $\frac{1 - r}{1 + r}$, the smallest value of $P_r$. The bound @eq:fejr-poisson-bound with $\delta = \pi$ is $\frac{0.36}{1.6 \cdot 2} = \frac{9}{80}$, which is larger than $\frac19$.
3. The Abel mean is $\frac{1 - r^2}{1 - r^3} = \frac{1 + r}{1 + r + r^2}$, which tends to $\frac23$.
:::

::: answer chk:fejr-gibbs
1. The derivative is $\frac{4}{\pi} (\cos \theta + \cos 3\theta) = \frac{8}{\pi} \cos 2\theta \cos \theta$, with the zeros $\frac{\pi}{4}$, $\frac{\pi}{2}$ and $\frac{3\pi}{4}$ in $(0, \pi)$. The maxima are at $\frac{\pi}{4}$ and $\frac{3\pi}{4}$, with the value $\frac{8\sqrt2}{3\pi}$, and $\frac{\pi}{2}$ is a minimum with the value $\frac{8}{3\pi}$. Here $m = 2$, and $\frac{\pi}{4} = \frac{\pi}{N + 1}$, as part 2 says.
2. A constant $c$ changes only the coefficient $\hat f(0)$, so it adds $c$ to every partial sum and to the function. The jump and the overshoot stay the same.
3. $0 \le \sigma_N f \le 1$ for all $N$, since $F_N \ge 0$ has mean $1$. The partial sums may leave $[0, 1]$: for the indicator of $(0, \pi)$, which is $\frac12 (1 + w)$, they rise above $1$ near $0+$, by 8.95 percent of the jump $1$, as in @thm:fejr-gibbs.
:::

::: answer chk:fejr-divergence
1. $B_{3,1} = \cos 2\theta - \cos 4\theta$, and $S_3 B_{3,1}(0) = 1$. $B_{4,2} = \cos 3\theta - \cos 5\theta + \frac12 (\cos 2\theta - \cos 6\theta)$, and $S_4 B_{4,2}(0) = 1 + \frac12 = \frac32$.
2. If two bands overlapped, $S_{m_q}$ would cut another block in the middle of its band. The part kept could be as large as the main term, with either sign, and the lower bound would be lost.
3. Carleson's theorem needs $f \in L^2(\mathbb{T})$. Kolmogorov's function is integrable but not square integrable.
:::

## Solutions

::: solution exr:fejr-kernels-at-zero
At $t = 0$ every term $e^{int}$ is $1$. So $D_N(0) = 2N + 1$, and $F_N(0) = \sum_{|n| \le N} (1 - \frac{|n|}{N + 1}) = 2N + 1 - \frac{N(N + 1)}{N + 1} = N + 1$. For the limits, $\sin ((N + \frac12) t) / \sin \frac{t}{2} \to (N + \frac12)/\frac12 = 2N + 1$, and $\sin^2 (\frac{(N + 1) t}{2}) / \sin^2 \frac{t}{2} \to (N + 1)^2$, which divided by $N + 1$ gives $N + 1$.
:::

::: solution exr:fejr-grandi
$s_N = 1$ for even $N$ and $0$ for odd $N$. So $\sigma_0 = 1$, $\sigma_1 = \frac12$, $\sigma_2 = \frac23$ and $\sigma_3 = \frac12$. For $N = 2k$ there are $k + 1$ ones among $s_0, \dots, s_N$, so $\sigma_{2k} = \frac{k + 1}{2k + 1}$. For $N = 2k + 1$ there are $k + 1$ ones among $2k + 2$ terms, so $\sigma_{2k+1} = \frac12$. Both tend to $\frac12$.
:::

::: solution exr:fejr-abel-sum
The power series $\sum (-1)^n r^n$ has the radius $1$, and may be differentiated term by term inside it: $\sum_{n \ge 1} (-1)^n n r^{n-1} = -\frac{1}{(1 + r)^2}$. Multiply by $r$. As $r \to 1-$, $-\frac{r}{(1 + r)^2} \to -\frac14$.
:::

::: solution exr:fejr-square-quarter
$w$ is continuous at $\frac{\pi}{4}$ with the value $1$, so $S_N w(\frac{\pi}{4}) \to 1$. For odd $k$, $\sin \frac{k\pi}{4} = \frac{\sqrt2}{2}$ for $k \equiv 1, 3$ and $-\frac{\sqrt2}{2}$ for $k \equiv 5, 7 \pmod 8$. So $\frac{4}{\pi} \cdot \frac{\sqrt2}{2} (1 + \frac13 - \frac15 - \frac17 + \dots) = 1$, and the series is $\frac{\pi}{2\sqrt2}$. The limit of the partial sums $S_N$ is taken along all odd $N$, so the series converges in the given order.
:::

::: solution exr:fejr-cesaro-trig
$\hat P(\pm 1) = \hat P(\pm 2) = \frac12$, and the other coefficients are $0$. So $\sigma_0 P = 0$, $\sigma_1 P = \frac12 \cos \theta$, and $\sigma_N P = \frac{N}{N + 1} \cos \theta + \frac{N - 1}{N + 1} \cos 2\theta$ for $N \ge 2$. Then $P - \sigma_N P = \frac{1}{N + 1} (\cos \theta + 2 \cos 2\theta)$, whose largest absolute value is $\frac{3}{N + 1}$, at $\theta = 0$. The partial sum $S_N P$ keeps every term of degree at most $N$ with the weight $1$, while $\sigma_N$ gives the weight $1 - \frac{|n|}{N + 1} < 1$ to every term with $n \ne 0$.
:::

::: solution exr:fejr-fejer-square
$\big| \sum_{k=0}^{N} e^{ikt} \big|^2 = \sum_{j,k=0}^{N} e^{i(k - j)t}$, and the pairs $(j, k)$ with $k - j = n$ number $N + 1 - |n|$. By part 2 of @prop:fejr-fejer-formula this is $(N + 1) F_N(t)$. So $F_N \ge 0$, and its mean is the coefficient of $e^{i0t}$, which is $1$. For $t \notin 2\pi\mathbb{Z}$, $\sum_{k=0}^N e^{ikt} = \frac{e^{i(N+1)t} - 1}{e^{it} - 1}$, and $|e^{is} - 1| = 2 |\sin \frac{s}{2}|$ gives $\big| \sum e^{ikt} \big|^2 = \frac{\sin^2 ((N+1) t/2)}{\sin^2 (t/2)}$.
:::

::: solution exr:fejr-poisson-lebesgue
1. The function $1 - \cos t = 2 \sin^2 \frac{t}{2}$, and $|\sin \frac{t}{2}| \ge \frac{|t|}{\pi}$ for $|t| \le \pi$. So $1 - \cos t \ge \frac{2t^2}{\pi^2}$. The denominator of $P_r$ is $(1 - r)^2 + 2r (1 - \cos t) \ge 2r \cdot \frac{2t^2}{\pi^2} \ge \frac{2 t^2}{\pi^2}$ for $r \ge \frac12$, and the numerator is $1 - r^2 \le 2(1 - r)$. This gives $P_r(t) \le \frac{\pi^2 (1 - r)}{t^2}$. Also $P_r \le P_r(0) = \frac{1 + r}{1 - r} \le \frac{2}{1 - r}$.
2. Let $a = 1 - r$ and let $\Phi$, $\varepsilon$, $\eta$ and $J$ be as in the proof of @cor:fejr-lebesgue-points, with $a \le \eta$. On $|t| \le a$ use $P_r \le \frac{2}{a}$; this part is at most $\frac{2}{2\pi a} \cdot 2\varepsilon a = \frac{2\varepsilon}{\pi}$. On the shell $2^j a < |t| \le 2^{j+1} a$ use $P_r \le \frac{\pi^2 a}{4^j a^2}$; this part is at most $\frac{\pi}{2 \cdot 4^j a} \cdot 2\varepsilon \, 2^{j+1} a = \frac{2\pi\varepsilon}{2^j}$, with the sum at most $4\pi\varepsilon$. On $|t| > \frac{\eta}{2}$, $P_r \le \frac{4\pi^2 a}{\eta^2}$, and this part tends to $0$ with $a$. Since $P_r \ge 0$ has mean $1$, $\limsup_{r \to 1} |A_r f(\theta) - f(\theta)| \le (\frac{2}{\pi} + 4\pi) \varepsilon$.
:::

::: solution exr:fejr-holder
With $c = f(\theta)$, $|\varphi(t)| \le |f(\theta + t) - f(\theta)| + |f(\theta - t) - f(\theta)| \le 2K t^\alpha$ for $0 < t \le \eta$. So $\int_0^\eta \frac{|\varphi(t)|}{t} \, dt \le 2K \int_0^\eta t^{\alpha - 1} \, dt = \frac{2K \eta^\alpha}{\alpha}$. On $[\eta, \pi]$, $\frac{|\varphi(t)|}{t} \le \frac{|\varphi(t)|}{\eta}$, which is integrable. So @thm:fejr-dini applies. For $f = \sqrt{|\theta|}$ at $0$, $|f(t) - f(0)| = |t|^{1/2}$, so $\alpha = \frac12$ and $K = 1$, and $S_N f(0) \to 0$.
:::

::: solution exr:fejr-abel-not-cesaro
The partial sums are $0, -1, 1, -2, 2, \dots$; by induction $s_{2k} = k$ and $s_{2k+1} = s_{2k} - (2k + 1) = -(k + 1)$, and $s_{2k+2} = -(k + 1) + (2k + 2) = k + 1$. The pairs give $s_{2j} + s_{2j+1} = -1$, so $s_0 + \dots + s_{2k+1} = -(k + 1)$ and $\sigma_{2k+1} = -\frac12$. Adding $s_{2k+2} = k + 1$ gives the total $0$ for $N = 2k + 2$, so $\sigma_{2k} = 0$ for all $k$. The means oscillate between $0$ and $-\frac12$. For the converse of @prop:fejr-cesaro-abel one would need the Cesàro means to converge, which is what fails; the Abel mean $-\frac{r}{(1 + r)^2}$ still tends to $-\frac14$.
:::

::: solution exr:fejr-vallee-poussin
1. By part 2 of @prop:fejr-fejer-formula, for $|n| \le N + 1$, $\hat T_N(n) = 2 \big( 1 - \frac{|n|}{2N + 2} \big) - \big( 1 - \frac{|n|}{N + 1} \big)^+ = 1$, where $x^+ = \max(x, 0)$. Then $T_N * e^{ik\theta} = \hat T_N(k) e^{ik\theta} = e^{ik\theta}$ for $|k| \le N + 1$.
2. The mean of $T_N$ is $2 - 1 = 1$, the mean of $|T_N|$ is at most $2 + 1 = 3$, and $\int_{\delta \le |t| \le \pi} |T_N| \le 2 \int_{\delta \le |t|} F_{2N+1} + \int_{\delta \le |t|} F_N \to 0$. At $t = \frac{\pi}{N + 1}$, part 3 of @prop:fejr-fejer-formula gives $F_{2N+1}(t) = 0$, since $\sin \big( (N + 1) t \big) = \sin \pi = 0$. It also gives $F_N(t) = \frac{1}{(N + 1) \sin^2 (\pi / (2N + 2))} > 0$. So $T_N \big( \frac{\pi}{N + 1} \big) < 0$ for every $N$.
3. $T_N * P = P$, so $T_N * f - f = T_N * (f - P) - (f - P)$, and its sup norm is at most $3 \lVert f - P \rVert_\infty + \lVert f - P \rVert_\infty$.
:::

::: solution exr:fejr-rate
1. By part 1 of @prop:fejr-fejer-formula, $|\sigma_N f(\theta) - f(\theta)| \le \frac{1}{2\pi} \int_{-\pi}^{\pi} F_N(t) K |t| \, dt = \frac{K}{\pi} \int_0^\pi t F_N(t) \, dt$, since $F_N$ is even.
2. On $[0, a]$, $t F_N(t) \le (N + 1) t$, with the integral $\frac{(N + 1) a^2}{2} = \frac{1}{2(N + 1)}$. On $[a, \pi]$, $t F_N(t) \le \frac{\pi^2}{(N + 1) t}$, with the integral $\frac{\pi^2}{N + 1} \log \frac{\pi}{a} = \frac{\pi^2 \log (\pi (N + 1))}{N + 1}$.
3. $\hat f(\pm 1) = \frac12$, so $\sigma_N \cos = \frac{N}{N + 1} \cos$ for $N \ge 1$, and $\lVert \sigma_N f - f \rVert_\infty = \frac{1}{N + 1}$. This function is as smooth as possible, and still the error is of the order $\frac1N$.
:::

::: solution exr:fejr-jordan-tauber
1. For $n \ne 0$ the constant $f(-\pi)$ has the coefficient $0$. For the increasing $p \ge 0$ write $p(\theta) = \int_0^{p(\pi)} \mathbf{1}_{E_s}(\theta) \, ds$, where $E_s = \{ p > s \}$ is an interval with the right end $\pi$. Fubini's theorem gives $\int p(\theta) e^{-in\theta} \, d\theta = \int_0^{p(\pi)} \int_{E_s} e^{-in\theta} \, d\theta \, ds$. The inner integral over an interval is at most $\frac{2}{|n|}$, so $|\hat p(n)| \le \frac{p(\pi)}{\pi |n|}$. The same holds for $q$, and $p(\pi) + q(\pi) = V$ by @thm:bv-jordan.
2. $(M + 1) \sigma_M - (N + 1) \sigma_N = \sum_{k=N+1}^{M} s_k = (M - N) s_N + \sum_{k=N+1}^{M} (s_k - s_N)$. Solve for $s_N$ and subtract $\sigma_M$; this is the identity. For $N < k \le M$, $|s_k - s_N| \le \sum_{j=N+1}^{k} \frac{C}{j} \le \frac{C (M - N)}{N}$. With $M = \lfloor (1 + \varepsilon) N \rfloor$ and $N$ large, $M - N \ge \frac{\varepsilon N}{2}$ and $\frac{M - N}{N} \le \varepsilon$. So $|s_N - \sigma_M| \le \frac{2(N + 1)}{\varepsilon N} |\sigma_M - \sigma_N| + C \varepsilon$. The first term tends to $0$ since $\sigma_M$ and $\sigma_N$ tend to $s$. So $\limsup |s_N - s| \le C\varepsilon$ for every $\varepsilon > 0$.
3. At a point $\theta$, the series has the terms $a_0 = \hat f(0)$ and $a_n = \hat f(n) e^{in\theta} + \hat f(-n) e^{-in\theta}$, with $n |a_n| \le \frac{2V}{\pi}$ by part 1. Its Cesàro means are the $\sigma_N f(\theta)$, which converge to $\frac12 (f(\theta+) + f(\theta-))$ by part 3 of @thm:fejr-fejer, since $f$ is bounded with one-sided limits. By part 2 the partial sums $S_N f(\theta)$ converge to the same value.
:::

::: solution exr:fejr-gibbs-sawtooth
1. $Q_N'(x) = \sum_{k=1}^N \cos kx = \frac12 (D_N(x) - 1)$, and $Q_N(0) = 0$.
2. $\frac12 D_N(t) = \frac{\sin ((N + \frac12) t)}{t} + \frac12 h(t) \sin ((N + \frac12) t)$, and $\int_0^x \frac{\sin ((N + \frac12) t)}{t} \, dt = \operatorname{Si}((N + \frac12) x)$. The function $h$ extends to a function with a continuous derivative on $[0, \pi]$, by its power series $h(t) = \frac{t}{12} + \dots$ near $0$. With $M = N + \frac12$, $\int_0^x h(t) \sin Mt \, dt = \big[ -\frac{h(t) \cos Mt}{M} \big]_0^x + \frac{1}{M} \int_0^x h'(t) \cos Mt \, dt$, which is at most $\frac{1}{M} \big( \max |h| + \pi \max |h'| \big)$ in absolute value.
3. On $[0, \pi]$, $Q_N(x) = \operatorname{Si}(Mx) - \frac{x}{2} + O(\frac1N)$. At $x = \frac{\pi}{M}$ this is $\operatorname{Si}(\pi) + O(\frac1N)$. Everywhere it is at most $\operatorname{Si}(\pi) + O(\frac1N)$, since $\operatorname{Si} \le \operatorname{Si}(\pi)$ and $x \ge 0$. So the maximum tends to $\operatorname{Si}(\pi)$. On $[\delta, \pi]$, $Mx \ge M\delta \to \infty$ and $\operatorname{Si}(Mx) \to \frac{\pi}{2}$ uniformly, so $Q_N \to \frac{\pi - x}{2}$ uniformly. The right limit of the sawtooth at $0$ is $\frac{\pi}{2}$ and the jump is $\pi$, so the overshoot is $\frac{\operatorname{Si}(\pi) - \pi/2}{\pi} = 0.0895$ of the jump.
:::

::: solution exr:fejr-tauber
$s_N - \sum_n a_n r^n = \sum_{n \le N} a_n (1 - r^n) - \sum_{n > N} a_n r^n$. Since $1 - r^n = (1 - r)(1 + r + \dots + r^{n-1}) \le n(1 - r)$, the first sum is at most $(1 - r) \sum_{n \le N} n |a_n|$. In the second, $|a_n| \le \frac{1}{N} \sup_{n > N} n |a_n|$ and $\sum r^n \le \frac{1}{1 - r}$. With $r = 1 - \frac1N$ the bound is $\frac1N \sum_{n \le N} n |a_n| + \sup_{n > N} n |a_n|$. The second term tends to $0$ since $n a_n \to 0$, and the first is a Cesàro mean of a sequence tending to $0$, so it tends to $0$ as well. Since $\sum a_n r^n \to s$ as $r = 1 - \frac1N \to 1$, $s_N \to s$. For $\sum (-1)^n n$, $n a_n = \pm n^2$ does not tend to $0$, and the series is Abel summable but diverges.
:::

::: solution exr:fejr-lebesgue-fejer-1900
1. By @eq:fejr-symmetric with $F_N$ in place of $D_N$, $\sigma_N f(\theta) - c = \frac{1}{2\pi} \int_0^\pi F_N(t) \varphi(t) \, dt$, with $\varphi(t) = f(\theta + t) + f(\theta - t) - 2c$. Let $\Psi(r) = \int_0^r |\varphi|$, so $\Psi(r) \le \varepsilon r$ for $r \le \eta$. The three parts of the proof of @cor:fejr-lebesgue-points, on $[0, a]$, on the shells and on $[\frac{\eta}{2}, \pi]$, give the bounds $\frac{\varepsilon}{2\pi}$, $2\pi\varepsilon$ and $\frac{4\pi^2}{(N + 1)\eta^2} \cdot \frac{1}{2\pi} \int_0^\pi |\varphi|$.
2. If $f(\theta\pm)$ exist and $c = \frac12 (f(\theta+) + f(\theta-))$, then $\varphi(t) \to 0$ as $t \to 0+$, so $\Psi(h) = o(h)$. No bound on $f$ away from $\theta$ is used.
3. At $\frac{\pi}{2}$, $f$ is smooth near the point, so all three apply. At $0$, $\varphi(t) = 2 \log t - 2c$ for every $c$, and $\int_0^h |\varphi| \ge h \log \frac1h$ for small $h$, so part 1 fails. Dini's test fails too, and so does the Dirichlet-Jordan test, since $f$ has unbounded variation near $0$. So none of the three applies at $0$; indeed $f(0\pm) = -\infty$.
:::

::: solution exr:fejr-dense-divergence
1. Each term is at most $\frac{2(1 + \pi)}{q^2}$, so the series converges uniformly. The coefficient of $g(\theta - x)$ at $n$ is $\hat g(n) e^{-inx}$, so $S_N$ commutes with translations.
2. The band of the $q$th block is still $n_q \le |j| \le 3 n_q$, since a translation does not move frequencies. As in the proof of @thm:fejr-divergent, $S_{m_q} f = \sum_{p < q} \frac{1}{p^2} B_p(\theta - x_p) + \frac{1}{q^2} S_{m_q} B_q(\theta - x_q)$. At $\theta = x_q$ the last term is $\frac{1}{q^2} \sum_{k \le n_q} \frac1k \ge q \log 2$, and the others are at most $\frac{2(1 + \pi)}{p^2}$ in absolute value.
3. A rational multiple $x$ of $\pi$ equals $x_q$ for infinitely many $q$, and for these $S_{m_q} f(x) \ge q \log 2 - 2(1 + \pi) \frac{\pi^2}{6}$, which is unbounded.
:::

::: solution exr:fejr-gibbs-compute
The program of @alg:fejr-gibbs gives the peaks $1.18233$, $1.17901$ and $1.17898$, at points within $10^{-12}$ of $\frac{\pi}{N + 1}$, as part 2 of @thm:fejr-gibbs predicts. Simpson's rule gives $\operatorname{Si}(\pi) = 1.85194$ and $\frac{2}{\pi} \operatorname{Si}(\pi) = 1.17898$. The differences between the peaks and the limit, multiplied by $(N + 1)^2$, are close to $\frac13$ for $N = 99$ and $999$. So the peaks approach the limit like $\frac{1}{3 (N + 1)^2}$, and $N = 999$ already gives five correct digits.
:::

::: solution exr:fejr-lean-summable
The lemma of Mathlib states the result with a scalar multiplication, and `smul_eq_mul` turns it into a product.

```lean
import Mathlib.Analysis.Fourier.AddCircle

example {T : ℝ} [Fact (0 < T)] (f : C(AddCircle T, ℂ)) (h : Summable (fourierCoeff f))
    (x : AddCircle T) :
    HasSum (fun n : ℤ => fourierCoeff f n * fourier n x) (f x) := by
  simpa [smul_eq_mul] using has_pointwise_sum_fourier_series_of_summable h x
```

The proof in Mathlib uses the same uniqueness argument, but takes uniqueness from the completeness of the Fourier basis in $L^2$ (`hasSum_fourier_series_L2`), not from Fejér's theorem.
:::
