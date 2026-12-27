---
title: Solutions
---

## Check yourself

::: answer chk:taub-opening
1. The mean of $\psi(\frac xn)$ is $\sum_{n \le x} \frac1n \, q \big( \frac xn \big)$ with $q(y) = \psi(y)/y \to c$ and $q$ bounded. For given $\varepsilon$ we have $|q(y) - c| \le \varepsilon$ for $y \ge Y$. The terms with $n > \frac xY$ have a bounded sum of weights, so the mean is $c \ln x + r(x)$ with $|r(x)| \le \varepsilon \ln x + O(1)$. By @eq:taub-factorial-mean it is also $\ln x + O(1)$. Hence $c = 1$.
2. With $y = e^u$ and $t = e^x$ it is $\int_{-\infty}^{x} e^{-(x - u)} h(u) \, du$. So $k(v) = e^{-v}$ for $v \ge 0$ and $k(v) = 0$ for $v < 0$.
3. For none. For odd $n$ we have $n a_n = -n$, and this has no lower bound.
:::

::: answer chk:taub-tauber
1. At most $0.01 + 0.01 = 0.02$.
2. The Abel means tend to $\frac12$. The mean $\frac1n \sum_{k=1}^{n} k (-1)^k$ is $\frac12$ for even $n$ and $-\frac{n + 1}{2n}$ for odd $n$. It does not tend to 0, so the series does not converge.
3. The functions $-x$ and $\lfloor x \rfloor$ are slowly decreasing. The function $-x^2$ is not, because it falls by more than $2x\delta$ on $[x, x + \delta]$. The function $-\lfloor x \rfloor$ is not, because it falls by 1 at each integer.
:::

::: answer chk:taub-karamata
1. $D(x) = \frac{1}{1 - x} + \frac{1}{1 + x}$, so $(1 - x) D(x) \to 1 = A$. The terms are $2, 0, 2, 0, \dots$, and $\frac1N \sum_{n \le N} d_n \to 1$.
2. $p(0) \le g(0) = 0$, and $P(1) \ge g(1) = 1$.
3. It does not apply. We have $n a_n = (-1)^n \sqrt n$, and this is not bounded below. The series converges, because its terms alternate in sign and their absolute values decrease to 0.
:::

::: answer chk:taub-division
1. It is $\frac12$, the value in the middle of the linear part.
2. For $0 \le A < 1$. The transform is 0 at $\xi = \pm 1$ by @ex:taub-zero, and it has no zero with $|\xi| < 1$.
3. Outside this interval $\hat V$ is not 1, and $1 - \hat w = \hat k / \hat k(\xi_0)$ is not true any more. There we use $\hat G = 0$ to see that $\hat E = 0$.
:::

::: answer chk:taub-wiener
1. For $k(x) = e^{-|x|}$ we have $\hat k(0) = 2$, so $c = 3$. The transform has no zero. The mean over $[x, x + 1]$ has a kernel with the integral 1, so its limit is 3.
2. No. A uniformly continuous function is slowly decreasing.
3. The first part, because the transform of $\mathbf{1}_{[0, 1]}$ is 0 at $\xi = 1$.
:::

::: answer chk:taub-littlewood
1. With $k(v) = e^{-v}$ for $v \ge 0$, $\hat k(\xi) = \int_0^\infty e^{-v (1 + 2\pi i \xi)} \, dv = \frac{1}{1 + 2\pi i \xi}$.
2. By @prop:taub-abel-kernel and @thm:taub-pitt, $h(x) \to 2$, because $\hat k(0) = 1$.
3. $(k * h)(x) = \operatorname{Re} \big( \hat k(1) e^{2\pi i x} \big)$. This oscillates between $\pm 0.000325$, while $h$ oscillates between $\pm 1$. A table of the Abel means with three decimals would show only zeros.
:::

::: answer chk:taub-prime
1. $2 (u - 2) - (u - a - 2) - (u - b - 2) = a + b$.
2. Exactly if $\frac ab$ is irrational. The transform at $\xi \ne 0$ is 0 if and only if $e^{-2\pi i a \xi} = e^{-2\pi i b \xi} = 1$, that is, if $a\xi$ and $b\xi$ are integers. If $\frac ab = \frac mn$ with integers $m, n \ge 1$, then $\xi = \frac ma = \frac nb$ is such a point.
3. $\pi(2x) \frac{\ln x}{x} = \frac{\pi(2x) \ln 2x}{2x} \cdot 2 \cdot \frac{\ln x}{\ln 2x} \to 2$. We subtract $\pi(x) \frac{\ln x}{x} \to 1$.
:::

::: answer chk:taub-ikehara
1. $F(s) = \sum_m m^{-2s} = \zeta(2s)$. It is continuous for $\operatorname{Re} s \ge 1$, so $c = 0$. The corollary says that the number of squares up to $x$ divided by $x$ tends to 0. This is right, since there are $\lfloor \sqrt x \rfloor$ of them.
2. In the limit $\sigma \to 0+$ on the left side. The integrands with $h$ are $\ge 0$ and increase, so monotone convergence applies, although we do not know yet that $F_\lambda * h$ is finite. Step 2 uses $F_1 \ge 0$ again.
3. $S(t)$ is the sum with $a_n = 1$, so $f(s) = \frac{\zeta(s)}{s}$. Then $f(s) - \frac{1}{s - 1} = \frac1s \big( \zeta(s) - \frac{1}{s - 1} - 1 \big)$, and this is continuous for $\operatorname{Re} s \ge 1$ by @thm:gz-zeta-continuation.
:::

::: answer chk:taub-remainder
1. For $n = 6$: $\mu(3) \ln 2 + \mu(2) \ln 3 = -\ln 6$, and $-\mu(6) \ln 6 = -\ln 6$. For $n = 12$: the divisors with $\Lambda(\frac nd) \ne 0$ are $d = 6, 3, 4$, and $\mu(6) \ln 2 + \mu(3) \ln 2 + \mu(4) \ln 3 = 0$. For $n = 8$: $(\mu(4) + \mu(2) + \mu(1)) \ln 2 = 0$.
2. Let $E(x)$ and $U(x)$ be the numbers with an even and with an odd number of prime factors. Then $E + U = Q$ and $E - U = M$. So $E = \frac12 (Q + M) = \frac12 \big( \frac{6}{\pi^2} + o(1) \big) x$.
3. The function $R(y) = \psi(y) - \lfloor y \rfloor$ is at most $\varepsilon y + 1$ in absolute value for $y \ge Y$. So the terms with $d \le \frac xY$ add up to at most $\varepsilon x (1 + \ln x) + \frac xY$. We divide by $x \ln x$ and see that the upper limit of $|M(x)|/x$ is at most $\varepsilon$.
:::

::: answer chk:taub-link-prime-numbers
1. With $x = e^t$ the integral is $\int_1^\infty \frac{\psi(x) - x}{x^2} \, dx$. Its convergence implies $\psi(x) \sim x$, because $\psi$ is nondecreasing.
2. The step "no zero". The formula would give $\hat K \big( \frac{\tau}{2\pi} \big) = 0$, and Wiener's theorem could not be used for $K$.
:::

## Solutions

::: solution exr:taub-cosine
1. Let $f(x) = \sum_{n \ge 1} \frac{\cos n\theta}{n} x^n$. We differentiate term by term inside the interval of convergence:
$$ f'(x) = \operatorname{Re} \sum_{n=1}^{\infty} e^{i n \theta} x^{n-1} = \operatorname{Re} \frac{e^{i\theta}}{1 - x e^{i\theta}} = \frac{\cos \theta - x}{1 - 2x \cos \theta + x^2} . $$
This is the derivative of $-\frac12 \ln (1 - 2x \cos \theta + x^2)$, and both functions are 0 at $x = 0$.
2. As $x \to 1-$ the function tends to $-\frac12 \ln (2 - 2 \cos \theta) = -\frac12 \ln \big( 4 \sin^2 \frac\theta2 \big) = -\ln \big( 2 \sin \frac\theta2 \big)$, because $0 < \frac\theta2 < \pi$. Since $n |a_n| \le 1$, @cor:taub-littlewood gives convergence to this value. The first theorem of Tauber needs $n a_n = \cos n\theta \to 0$, and this is false: if $\cos n\theta$ is close to 0, then $\cos 2n\theta = 2 \cos^2 n\theta - 1$ is close to $-1$.
3. For $\theta = 0$ the function is $-\ln (1 - x)$ and tends to infinity. The series is the harmonic series, and it diverges. The hypothesis on the limit of $f$ fails.
:::

::: solution exr:taub-shift
1. The bound is the same. For given $\varepsilon$ we take the same $\delta$ and $X - a$ in the place of $X$.
2. If $\delta_1, X_1$ and $\delta_2, X_2$ belong to $\frac\varepsilon2$ for the two functions, then $\delta = \min(\delta_1, \delta_2)$ and $X = \max(X_1, X_2)$ belong to $\varepsilon$ for the sum. The bounds add.
3. Let $h(x) = 1 - (x - \lfloor x \rfloor)$, as in @fig:taub-slowly. The function $-h$ falls by 1 at each integer, and no $\delta$ works for $\varepsilon < 1$. The constant function $-1$ is bounded and slowly decreasing, and its product with $h$ is $-h$. So the product need not be slowly decreasing. For two functions that are also $\ge 0$ the product is slowly decreasing: with $0 \le h_1, h_2 \le M$, $h_1(y) h_2(y) - h_1(x) h_2(x) = (h_1(y) - h_1(x)) h_2(y) + h_1(x) (h_2(y) - h_2(x)) \ge -2M\varepsilon$.
:::

::: solution exr:taub-trapezoid-kernel
1. For $x \ne 0$ the integral is real, since the first factor is even. By parts,
$$ 2 \int_0^\lambda \Big( 1 - \frac\xi\lambda \Big) \cos 2\pi x \xi \, d\xi = \frac{2}{\lambda} \int_0^\lambda \frac{\sin 2\pi x \xi}{2\pi x} \, d\xi = \frac{1 - \cos 2\pi \lambda x}{2 \pi^2 \lambda x^2} = \frac{\sin^2 \pi \lambda x}{\pi^2 \lambda x^2} = F_\lambda(x) . $$
For $x = 0$ it is the area $\lambda = F_\lambda(0)$ of the triangle.
2. By part 1, $F_\lambda(x) = \frac{1 - \cos 2\pi\lambda x}{2\pi^2 \lambda x^2}$. So
$$ V_r(x) = \frac{2 (1 - \cos 4\pi r x)}{4 \pi^2 r x^2} - \frac{1 - \cos 2\pi r x}{2\pi^2 r x^2} = \frac{\cos 2\pi r x - \cos 4 \pi r x}{2\pi^2 r x^2} . $$
Moreover $V_r(0) = 2 \cdot 2r - r = 3r$. For $rx = \frac12$ the numerator is $-1 - 1 = -2$, so $V_r \big( \frac{1}{2r} \big) = -\frac{4r}{\pi^2} < 0$.
3. Let $v \ge 0$ almost everywhere. Then $\int v = \hat v(0) = 1$, and $\operatorname{Re} \hat v(r) = \int v(x) \cos 2\pi r x \, dx = 1$. So $\int v(x) (1 - \cos 2\pi r x) \, dx = 0$. The integrand is $\ge 0$, and $1 - \cos 2\pi r x$ is 0 only on a countable set. So $v = 0$ almost everywhere, and this contradicts $\int v = 1$.
:::

::: solution exr:taub-alternating
1. We have $f(x) = \frac{1}{1 + x}$ and $f(1 - \frac1N) = \frac{N}{2N - 1}$. The partial sum $s_N$ is 1 for even $N$ and 0 for odd $N$. So the difference is $\frac{N - 1}{2N - 1}$ or $-\frac{N}{2N - 1}$, and it comes close to $\frac12$ and to $-\frac12$ in turn.
2. The power series converges for $0 \le x < 1$ and $f(x) \to \frac12$. So the hypotheses on the mean hold. The conditions $n a_n \to 0$ and $n a_n \ge -C$ both fail, because $n a_n = -n$ for odd $n$.
3. $f'(x) = -\frac{1}{(1 + x)^2}$ is bounded, so $(1 - x) f'(x) \to 0$. Step 1 of the proof has the right conclusion here, although its hypothesis fails. Step 2 fails: there is no constant $C$ for which the numbers $n a_n + C$ are all $\ge 0$, and Karamata's theorem does not apply. Its conclusion is false too, because $\frac1n \sum_{k \le n} k a_k$ is close to $\pm \frac12$.
:::

::: solution exr:taub-power-weight
1. With $t = e^{-v}$ and then $y = (m + 1) v$,
$$ \int_0^1 t^m w(t) \, dt = \frac{1}{\Gamma(\alpha)} \int_0^\infty e^{-(m+1) v} v^{\alpha - 1} \, dv = \frac{1}{\Gamma(\alpha)} \cdot \frac{\Gamma(\alpha)}{(m + 1)^\alpha} = (m + 1)^{-\alpha} . $$
For $q(t) = t^m$ and $y = x^{m+1}$,
$$ (1 - x)^\alpha \sum_{n=0}^{\infty} d_n x^{n (m+1)} = \Big( \frac{1 - x}{1 - x^{m+1}} \Big)^\alpha (1 - y)^\alpha D(y) \to \frac{A}{(m + 1)^\alpha} \qquad (x \to 1-) . $$
Both sides of the claim are linear in $q$.
2. Let $g$, $G_+$, $G_-$ be as in the proof of @thm:taub-karamata, with $0 < \eta \le \frac14$, and choose $p$ and $P$ as there. Then $p \le g \le P$ and $P - p \le (G_+ - G_-) + 4\eta$. The function $G_+ - G_-$ is at most $e$, and it is 0 outside $[\frac1e - \eta, \frac1e + \eta]$. On $[\frac1e - \frac14, \frac1e + \frac14]$ the weight $w$ is bounded, and $\int_0^1 w \, dt = 1$ by part 1. So $\int_0^1 (P - p) w \, dt = O(\eta)$, with a constant that depends on $\alpha$. As in step 2 there, the limits of $(1 - e^{-1/N})^\alpha \sum_{n \le N} d_n$ lie between $A \int p w$ and $A \int P w$. So this sequence tends to
$$ A \int_0^1 g w \, dt = \frac{A}{\Gamma(\alpha)} \int_{1/e}^{1} \Big( \ln \frac1t \Big)^{\alpha - 1} \frac{dt}{t} = \frac{A}{\Gamma(\alpha)} \int_0^1 v^{\alpha - 1} \, dv = \frac{A}{\alpha \Gamma(\alpha)} = \frac{A}{\Gamma(1 + \alpha)} . $$
Finally $N^\alpha (1 - e^{-1/N})^\alpha \to 1$.
3. Here $d_n = n + 1$, $\alpha = 2$ and $A = 1$. The sum is $\frac{(N + 1)(N + 2)}{2}$, and divided by $N^2$ it tends to $\frac12 = \frac{1}{\Gamma(3)}$.
:::

::: solution exr:taub-cesaro
1. For large $n$ we have $m > n$, and the mean is
$$ \frac{(m + 1) \sigma_m - (n + 1) \sigma_n}{m - n} = \sigma_m + \frac{n + 1}{m - n} (\sigma_m - \sigma_n) . $$
Here $\frac{n + 1}{m - n} \to \frac{1}{\lambda - 1}$ stays bounded and $\sigma_m - \sigma_n \to 0$. So the limit is $s$.
2. For $n < k \le m$ we have $s_k - s_n = \sum_{j=n+1}^{k} a_j \ge -C \, \frac{k - n}{n} \ge -C (\lambda - 1)$. We take the mean over $k$ and get $s_n \le (\text{mean}) + C (\lambda - 1)$. So the upper limit of $s_n$ is at most $s + C (\lambda - 1)$.
3. Let $l = \lfloor n / \lambda \rfloor$. The mean of $s_k$ over $l < k \le n$ tends to $s$ as in part 1, because $\frac{l + 1}{n - l} \to \frac{1}{\lambda - 1}$. For these $k$ we have $s_n - s_k \ge -C \, \frac{n - k}{k + 1} \ge -C \, \frac{n - l}{l + 1}$. Since $l + 1 > \frac n\lambda$ and $n - l < n - \frac n\lambda + 1$, this is at least $-C \big( \lambda - 1 + \frac\lambda n \big)$. So the lower limit of $s_n$ is at least $s - C (\lambda - 1)$. Both bounds hold for each $\lambda > 1$, so $s_n \to s$.
:::

::: solution exr:taub-fourier
1. By @thm:bv-jordan the function $f$ is bounded and has one-sided limits. Fix $\theta$, let $a_0 = \hat f(0)$ and $a_n = \hat f(n) e^{in\theta} + \hat f(-n) e^{-in\theta}$ for $n \ge 1$. The partial sums of $\sum a_n$ are $S_N(\theta)$, and the arithmetic means $\sigma_N$ are those of Fejér. By part 3 of @thm:fejr-fejer they tend to $s = \frac12 (f(\theta+) + f(\theta-))$. By @prop:fser-bounded-variation, $n |a_n| \le \frac{2V}{\pi}$. We apply @exr:taub-cesaro with $C = \frac{2V}{\pi}$ to the real parts and to the imaginary parts.
2. Now $\sigma_N \to f$ uniformly, by part 1 of @thm:fejr-fejer. Let $\varepsilon_n$ be the supremum of $|\sigma_N(\theta) - f(\theta)|$ over all $\theta$ and all $N \ge n$. In the solution of @exr:taub-cesaro the mean over $n < k \le m$ differs from $s$ by at most $\varepsilon_n + 2 \varepsilon_n \frac{n + 1}{m - n}$, and the constant $C$ does not depend on $\theta$. The same holds for the mean over $l < k \le n$, with $\varepsilon_l$. So for each $\lambda > 1$ there is $n_0$ such that the real part and the imaginary part of $S_n(\theta) - f(\theta)$ are at most $2C (\lambda - 1)$ in absolute value for all $n \ge n_0$ and all $\theta$, if $C > 0$. For $C = 0$ the function is constant. This is uniform convergence.
:::

::: solution exr:taub-closure-l2
1. Let $T$ be the closure of the set of linear combinations. By @thm:hilb-decomposition, $T = L^2(\mathbb{R})$ if and only if 0 is the only $g \in L^2(\mathbb{R})$ that is orthogonal to all translates. The transform of $k(\cdot - y)$ is $e^{-2\pi i y \xi} \hat k(\xi)$. By @thm:plch-plancherel the inner product of $g$ with $k(\cdot - y)$ is
$$ \int_{\mathbb{R}} \hat g(\xi) \, \overline{\hat k(\xi)} \, e^{2\pi i y \xi} \, d\xi . $$
The function $H = \hat g \, \overline{\hat k}$ is in $L^1(\mathbb{R})$, and the integral is $\hat H(-y)$. So $g$ is orthogonal to all translates if and only if $\hat H = 0$, that is, if $H = 0$ almost everywhere (@cor:ftr-injective). If $\hat k \ne 0$ almost everywhere, then $\hat g = 0$ almost everywhere and $g = 0$. If $\hat k = 0$ on a set of positive measure, take a subset $B$ of finite positive measure, and let $g$ be the function with $\hat g = \mathbf{1}_B$. It is orthogonal to all translates, and it is not 0.
2. By @ex:taub-zero the transform is 0 only at the integers $\xi \ne 0$, and these are a set of measure 0. So the combinations are dense in $L^2(\mathbb{R})$. They are not dense in $L^1(\mathbb{R})$ by @thm:taub-closure.
:::

::: solution exr:taub-pi-psi
A prime $p \le x$ contributes $\ln p$ to $\psi(x)$ for each power $p^j \le x$, and to $\vartheta(x)$ only for $j = 1$. A power with $j \ge 2$ exists only for $p \le \sqrt x$. The contribution of such a prime to the difference is less than $\lfloor \frac{\ln x}{\ln p} \rfloor \ln p \le \ln x$, and there are at most $\sqrt x$ such primes. This gives $0 \le \psi(x) - \vartheta(x) \le \sqrt x \ln x$. Divided by $x$, the difference tends to 0. So the first two statements are equivalent.

For $\vartheta$ and $\pi$ we have, for $0 < \alpha < 1$ and $x > 1$,
$$ \alpha \Big( \frac{\pi(x) \ln x}{x} - \frac{\ln x}{x^{1 - \alpha}} \Big) \le \frac{\vartheta(x)}{x} \le \frac{\pi(x) \ln x}{x} . $$
The right side holds because each $\ln p$ is at most $\ln x$. For the left side we keep only the primes with $p > x^\alpha$. There are at least $\pi(x) - x^\alpha$ of them, and for each one $\ln p > \alpha \ln x$. If $\pi(x) \ln x/x \to 1$, then the upper limit of $\vartheta(x)/x$ is at most 1 and the lower limit is at least $\alpha$ for each $\alpha < 1$. If $\vartheta(x)/x \to 1$, then the lower limit of $\pi(x) \ln x/x$ is at least 1 and the upper limit is at most $\frac1\alpha$ for each $\alpha < 1$.
:::

::: solution exr:taub-nth-prime
1. For $x = p_n$ the theorem says $\frac{n \ln p_n}{p_n} \to 1$. We take logarithms: $\ln n + \ln \ln p_n - \ln p_n \to 0$. We divide by $\ln p_n \to \infty$ and use $\frac{\ln \ln p_n}{\ln p_n} \to 0$. This gives $\frac{\ln n}{\ln p_n} \to 1$. So
$$ \frac{p_n}{n \ln n} = \frac{p_n}{n \ln p_n} \cdot \frac{\ln p_n}{\ln n} \to 1 . $$
2. For $x \ge 2$ let $n = \pi(x)$, so $p_n \le x < p_{n+1}$. By hypothesis $\frac{p_n}{n \ln n} \to 1$ and $\frac{p_{n+1}}{n \ln n} \to 1$, because $\frac{(n + 1) \ln (n + 1)}{n \ln n} \to 1$. So $\frac{x}{n \ln n} \to 1$ as $x \to \infty$. Logarithms give $\ln x - \ln n - \ln \ln n \to 0$ and $\frac{\ln x}{\ln n} \to 1$. Therefore $\frac{\pi(x) \ln x}{x} = \frac{n \ln n}{x} \cdot \frac{\ln x}{\ln n} \to 1$.
3. The quotients are $1.175$, $1.146$ and $1.137$. They are not close to 1, and they decrease slowly. The factor $\frac{\ln p_n}{\ln n}$ is $1 + \frac{\ln \ln n}{\ln n}$ up to smaller terms, and this tends to 1 only slowly. The approximation $n (\ln n + \ln \ln n - 1)$ is better: for $n = 10000$ the prime divided by it is $1.004$.
:::

::: solution exr:taub-phi
1. For $\operatorname{Re} s > 1$ the series $\zeta(s + 1) = \sum m^{-1-s}$ and $\sum \varphi(n) n^{-1-s}$ converge absolutely, because $\varphi(n) \le n$. Their product is
$$ \sum_{N=1}^{\infty} N^{-1-s} \sum_{n \mid N} \varphi(n) = \sum_{N=1}^{\infty} N \cdot N^{-1-s} = \zeta(s) . $$
By @thm:gz-euler-product, $\zeta(s + 1) \ne 0$, and we can divide.
2. For $\operatorname{Re} s \ge 1$ the function $\frac{1}{\zeta(s + 1)}$ is holomorphic, since $\operatorname{Re}(s + 1) \ge 2$. By @thm:gz-zeta-continuation, $\frac{\zeta(s)}{\zeta(s + 1)} - \frac{c}{s - 1}$ with $c = \frac{1}{\zeta(2)} = \frac{6}{\pi^2}$ extends to a holomorphic function near each point with $\operatorname{Re} s \ge 1$. The numbers $\frac{\varphi(n)}{n}$ are $\ge 0$, so @cor:taub-ikehara-dirichlet gives the claim. For $x = 10^4$ the mean is $0.607938$, and $\frac{6}{\pi^2} = 0.607927$.
3. Let $B(t) = \sum_{n \le t} \frac{\varphi(n)}{n} = c t + r(t)$ with $\frac{r(t)}{t} \to 0$. Since $n = x - \int_n^x dt$,
$$ \sum_{n \le x} \varphi(n) = \sum_{n \le x} n \, \frac{\varphi(n)}{n} = x B(x) - \int_0^x B(t) \, dt = c x^2 - \frac{c x^2}{2} + x r(x) - \int_0^x r(t) \, dt . $$
The last two terms divided by $x^2$ tend to 0. So the limit is $\frac c2 = \frac{3}{\pi^2}$.
:::

::: solution exr:taub-zero-constant
1. Let $h(t) = e^{-t} S(t)$ for $t \ge 0$ and $h(t) = 0$ for $t < 0$, and let $\kappa = \frac{\lambda}{2\pi}$. In step 1 of the proof of @thm:taub-wiener-ikehara with $c = 0$ and the kernel $F_\kappa$ only the values of $f(1 + \sigma + 2\pi i \xi)$ with $|\xi| \le \kappa$ occur, that is, $|\tau| \le \lambda$. So $(F_\kappa * h)(x) = J_\kappa(x) \to 0$ as $x \to \infty$. Since $S$ is nondecreasing, $h(t) \ge e^{-1} h(x)$ for $x \le t \le x + 1$. As in step 2 there,
$$ h(x) \le \frac{e}{b} \, (F_\kappa * h) \big( x + \tfrac12 \big) , \qquad b = \int_{-1/2}^{1/2} F_\kappa(y) \, dy > 0 , $$
and the right side tends to 0.
2. The series $F(s) = \sum a_n n^{-s}$ converges uniformly for $\operatorname{Re} s \ge 1$, because $|a_n n^{-s}| \le \frac{a_n}{n}$. So $F$ is continuous there. For $S(t) = \sum_{n \le e^t} a_n$ we have $f(s) = \frac{F(s)}{s}$, and it is uniformly continuous for $1 \le \operatorname{Re} s \le 2$, $|\operatorname{Im} s| \le 1$. Part 1 gives $e^{-t} S(t) \to 0$. The direct proof: for $x \ge Y \ge 1$,
$$ \frac1x \sum_{n \le x} a_n \le \frac1x \sum_{n \le Y} a_n + \sum_{n > Y} \frac{a_n}{n} . $$
The last sum is small for large $Y$, and then the first term is small for large $x$.
:::

::: solution exr:taub-stieltjes
1. For $q(t) = t^m$ we have $x^\alpha \int_0^\infty e^{-xt} q(e^{-xt}) \, dU(t) = x^\alpha \omega((m + 1) x) \to A (m + 1)^{-\alpha}$. With the weight $w$ of @exr:taub-power-weight the limit is $A \int_0^1 q w \, d\tau$ for each polynomial $q$, where $\tau$ is the variable in $(0, 1)$. Let $p \le g \le P$ be the polynomials of that solution, and let $x = \frac1T$. For $0 \le t \le T$ we have $e^{-xt} \ge \frac1e$ and
$$ e^{-xt} p(e^{-xt}) \le 1 \le e^{-xt} P(e^{-xt}) . $$
For $t > T$ we have $p(e^{-xt}) \le 0 \le P(e^{-xt})$, and by continuity this holds also at $t = T$. Since $U$ is nondecreasing, we integrate these inequalities over $[0, T]$ and over $[T, R]$, let $R \to \infty$, and get
$$ \int_0^\infty e^{-xt} p(e^{-xt}) \, dU(t) \le U(T) - U(0) = U(T) \le \int_0^\infty e^{-xt} P(e^{-xt}) \, dU(t) . $$
We multiply by $x^\alpha = T^{-\alpha}$. The outer sides tend to $A \int p w$ and $A \int P w$, and both are within $O(\eta)$ of $A \int g w = \frac{A}{\Gamma(1 + \alpha)}$.
2. Let $\lambda > 1$. Since $u$ is nondecreasing, $(\lambda - 1) T u(T) \le U(\lambda T) - U(T)$ and $(1 - \frac1\lambda) T u(T) \ge U(T) - U(\frac T\lambda)$. We divide by $T^\alpha$ and use part 1. The upper limit of $T^{1 - \alpha} u(T)$ is at most $B \, \frac{\lambda^\alpha - 1}{\lambda - 1}$, and the lower limit is at least $B \, \frac{1 - \lambda^{-\alpha}}{1 - \lambda^{-1}}$. For $\lambda \to 1$ both numbers tend to $\alpha B = \frac{A}{\Gamma(\alpha)}$.
3. The two inequalities at the start of part 2 need it. Let $u(t) = 2$ for $2j \le t < 2j + 1$, $j = 0, 1, 2, \dots$, and $u(t) = 0$ otherwise. Then $|U(T) - T| \le 1$, and $x \omega(x) = x^2 \int_0^\infty U(t) e^{-xt} \, dt \to 1$, so $\alpha = 1$ and $A = 1$. But $u(T)$ has no limit.
:::

::: solution exr:taub-lambert
1. The function $\ell$ is positive, continuous and decreasing, and $\ell(w) \to 0$ as $w \to \infty$. In fact $\frac{1}{\ell(w)} = \frac{e^w - 1}{w} = \sum_{j \ge 0} \frac{w^j}{(j + 1)!}$ increases. Since $a_n \ge -\frac Cn$ and $\sum \frac1n \ell(nw) < \infty$, the negative terms of $L(w)$ have a finite sum. The series converges, so the positive terms have a finite sum too. With $\ell(\frac nt) = -\int_n^\infty \ell'(\frac yt) \, \frac{dy}{t}$ and @thm:fub-fubini,
$$ L \Big( \frac1t \Big) = \sum_{n=1}^{\infty} a_n \, \ell \Big( \frac nt \Big) = - \int_0^\infty s(y) \, \ell' \Big( \frac yt \Big) \, \frac{dy}{t} . $$
With $t = e^x$ and $y = e^u$ this is $\int k(x - u) h(u) \, du$. Moreover $k \ge 0$, and $\int k \, dv = -\int_0^\infty \ell'(y) \, dy = \ell(0) = 1$.
2. With $y = e^{-v}$ we have $\hat k(\xi) = -\int_0^\infty \ell'(y) \, y^{z} \, dy$ for $z = 2\pi i \xi$. Let first $0 < \operatorname{Re} z < 1$. By parts, and with $\frac{1}{e^y - 1} = \sum_{m \ge 1} e^{-my}$ and @thm:fub-fubini,
$$ -\int_0^\infty \ell'(y) \, y^z \, dy = z \int_0^\infty \frac{y^{z}}{e^y - 1} \, dy = z \sum_{m=1}^{\infty} \frac{\Gamma(1 + z)}{m^{1 + z}} = z \, \Gamma(1 + z) \, \zeta(1 + z) . $$
Now let $z = \sigma + 2\pi i \xi$ and $\sigma \to 0+$. On the left, $|\ell'(y) y^z| \le |\ell'(y)| (1 + y)$, which is integrable, so dominated convergence applies. On the right we use @thm:gz-zeta-continuation, for $\xi = 0$ in the form $z \zeta(1 + z) \to 1$. This proves both formulas. For $\xi \ne 0$ the factors $z$, $\Gamma(1 + z)$ and $\zeta(1 + z)$ are not 0, by @cor:gz-gamma-no-zeros and @thm:gz-no-zeros-line.
3. For $E = e^{nw}$ we have $\frac{1}{E - 1} - \frac{2}{E^2 - 1} = \frac{1}{E + 1}$. We multiply by $nw \, a_n$ and add over $n$. As $w \to 0+$, $L(w) \to s$. So there is $w_0 \in (0, 1]$ with $|L(w) - L(2w)| \le 1$ and $|L(w)| \le |s| + 1$ for $0 < w \le w_0$. Also $w \sum_{n \ge 1} \frac{C}{e^{nw} + 1} \le \frac{Cw}{e^w - 1} \le C$. So for $d_n = n a_n + C \ge 0$,
$$ w \sum_{n=1}^{\infty} \frac{d_n}{e^{nw} + 1} \le 1 + C \qquad (0 < w \le w_0) . $$
Let $w = \frac1t$. For $n \le t$ the denominator is at most $e + 1$. So $\sum_{n \le t} d_n \le (e + 1)(1 + C) \, t$ for $t \ge \frac{1}{w_0}$. For $1 \le t \le \frac{1}{w_0}$ the sum is bounded.
4. For $w > 0$ we have $0 \le 1 - \ell(w) \le \frac w2$, since $\ell(w) + \frac w2 = \frac w2 \cdot \frac{e^{w/2} + e^{-w/2}}{e^{w/2} - e^{-w/2}} \ge 1$. Moreover $n |a_n| \le d_n + C$. For $t \ge \frac{1}{w_0}$,
$$ \Big| s(t) - L \Big( \frac1t \Big) \Big| \le \sum_{n \le t} \frac{d_n + C}{n} \cdot \frac{n}{2t} + \sum_{n > t} \frac{d_n + C}{n} \cdot \frac{n/t}{e^{n/t} - 1} . $$
The first sum is $\frac{1}{2t} \sum_{n \le t} (d_n + C) = O(1)$ by part 3. In the second sum $\frac nt > 1$, so $\frac{1}{e^{n/t} - 1} \le \frac{e + 1}{e - 1} \cdot \frac{1}{e^{n/t} + 1}$, and by part 3 the sum is at most $\frac{e + 1}{e - 1} (1 + 2C)$. So $s(t)$ is bounded for $t \ge \frac{1}{w_0}$, because $|L(\frac1t)| \le |s| + 1$. For smaller $t$ the function $s(t)$ has only finitely many values.

So $h$ is bounded, it is slowly decreasing by @eq:taub-slowly-sums, $(k * h)(x) \to s = s \, \hat k(0)$, and $\hat k$ has no zero. @thm:taub-pitt gives $h(u) \to s$.
:::

::: solution exr:taub-mobius-sum
1. The double series $\sum_{n, m \ge 1} \mu(n) x^{nm}$ converges absolutely, because $\sum_n \frac{x^n}{1 - x^n} \le \frac{x}{(1 - x)^2}$. The coefficient of $x^N$ is $\sum_{n \mid N} \mu(n)$, and this is 1 for $N = 1$ and 0 for $N > 1$, as we saw in step 2 of the proof of @prop:taub-mobius.
2. Let $a_n = \frac{\mu(n)}{n}$. With $x = e^{-w}$,
$$ L(w) = \sum_{n=1}^{\infty} \frac{\mu(n)}{n} \cdot \frac{nw}{e^{nw} - 1} = w \sum_{n=1}^{\infty} \mu(n) \, \frac{x^n}{1 - x^n} = w e^{-w} \to 0 \qquad (w \to 0+) . $$
Moreover $n a_n = \mu(n) \ge -1$. So @exr:taub-lambert with $C = 1$ says that $\sum a_n$ converges to 0.
3. Let $m(t) = \sum_{n \le t} \frac{\mu(n)}{n} \to 0$. As in @exr:taub-phi, $M(x) = \sum_{n \le x} n \, \frac{\mu(n)}{n} = x \, m(x) - \int_0^x m(t) \, dt$. Both terms divided by $x$ tend to 0. The proof uses that $\zeta$ has no zero on the line $\operatorname{Re} s = 1$, in part 2 of @exr:taub-lambert. It does not use the prime number theorem. The sums are small at first too: $m(10^3) = 0.0044$ and $m(10^6) = 0.0002$.
:::

::: solution exr:taub-other-shifts
1. For $v \ge \max(1, \theta)$ the constants in $k(v) = 1 - e^{-v} (e^v - \lfloor e^v \rfloor)$ cancel, and $|K_\theta(v)| \le (2 + e + e^\theta) e^{-v}$. For smaller $v$ it is bounded, and it is 0 for $v < 0$. So $K_\theta \in L^1(\mathbb{R})$. By @lem:taub-ingham, $h * K_\theta$ tends to $2 (u - 2) - (u - 3) - (u - \theta - 2) = 1 + \theta$. As in @lem:taub-kernel-transform,
$$ \hat K_\theta(\xi) = \big( 2 - e^{-z} - e^{-\theta z} \big) \, \frac{\zeta(1 + z)}{1 + z} \quad (z = 2\pi i \xi \ne 0) , \qquad \hat K_\theta(0) = 1 + \theta . $$
A zero of the first factor with $\xi \ne 0$ needs that $\xi$ and $\theta \xi$ are integers, and then $\theta$ is rational.
2. At $\xi = q$ both $e^{-2\pi i q}$ and $e^{-2\pi i \theta q} = e^{-2\pi i p}$ are 1, so $\hat K_\theta(q) = 0$. The function $h_1(x) = \cos 2\pi q x$ is bounded and uniformly continuous, and $(K_\theta * h_1)(x) = \operatorname{Re} \big( \hat K_\theta(q) e^{2\pi i q x} \big) = 0$. It has no limit.
3. Let $k_a(v) = k(v) - k(v - a)$ for $a > 0$. As in part 1, $k_a \in L^1(\mathbb{R})$, $(h * k_a)(u) \to (u - 2) - (u - a - 2) = a$, and
$$ \hat k_a(\xi) = \big( 1 - e^{-az} \big) \, \frac{\zeta(1 + z)}{1 + z} \quad (\xi \ne 0) , \qquad \hat k_a(0) = a . $$
The zeros of $\hat k_a$ are the points $\frac ma$ with integers $m \ne 0$. For $a = 1$ and $a = \sqrt2$ no zero is common, because $\frac{m}{\sqrt2}$ is not an integer. So condition 2 of @thm:taub-pitt holds for $\mathcal{K} = \{k_1, k_{\sqrt2}\}$ with $c = 1$, and $h(u) \to 1$.
:::

::: solution exr:taub-littlewood-best
1. Since $\varphi > 0$ and $\varphi(n) \to \infty$, the infimum over $m \ge n$ is attained and positive. It is nondecreasing in $n$, and it tends to infinity. The same is true for $1 + \ln n$, so it holds for $\Phi$. The function $\omega$ joins these values by line segments. The points $\ln n$ begin at 0 and tend to infinity, so $\omega$ is defined on $[0, \infty)$ and has the claimed properties.
2. For $n = 1$ we have $s_1 = \cos G(0) = 1$ and $a_1 = 0$. For $n \ge 2$ let $I_n = [\ln (n - 1), \ln n]$. Since $|\cos \alpha - \cos \beta| \le |\alpha - \beta|$ and $\omega$ is nondecreasing,
$$ |a_n| \le \int_{I_n} \omega(v) \, dv \le \omega(\ln n) \ln \frac{n}{n - 1} \le \frac{\omega(\ln n)}{n - 1} \le \frac{2 \, \omega(\ln n)}{n} . $$
Moreover $2 \omega(\ln n) = 2\Phi(n) \le \varphi(n)$. The numbers $G(\ln n)$ increase to infinity. Their steps are at most $\frac{2\omega(\ln n)}{n} \le \frac{1 + \ln n}{n}$, and this tends to 0. So $G(\ln n)$ comes as close as we want to numbers $2\pi j$ and to numbers $2\pi j + \pi$, again and again. Hence $s_n$ comes close to $1$ and to $-1$ again and again, and it does not converge.
3. The function $G$ has the derivative $\omega > 0$. So $\int_x^y \cos G(u) \, du = \int_x^y \frac{1}{\omega(u)} \, \omega(u) \cos G(u) \, du$. The first factor is monotone, and the second is the derivative of $\sin G$. By @prop:bv-second-mean-value there is $\xi \in [x, y]$ such that the integral is
$$ \frac{\sin G(\xi) - \sin G(x)}{\omega(x)} + \frac{\sin G(y) - \sin G(\xi)}{\omega(y)} . $$
With $A = \sin G(x)$, $B = \sin G(\xi)$, $D = \sin G(y)$ and $0 < \frac{1}{\omega(y)} \le \frac{1}{\omega(x)}$ this is $\frac{B - A}{\omega(x)} + \frac{D - B}{\omega(y)} = \big( \frac{1}{\omega(x)} - \frac{1}{\omega(y)} \big) B - \frac{A}{\omega(x)} + \frac{D}{\omega(y)}$. Its absolute value is at most $\frac{1}{\omega(x)} - \frac{1}{\omega(y)} + \frac{1}{\omega(x)} + \frac{1}{\omega(y)} = \frac{2}{\omega(x)}$.
4. Let $T > 0$ and $I(u) = \int_u^T \cos G(v) \, dv$, so $|I(u)| \le \frac{2}{\omega(u)}$. By parts,
$$ \int_0^T e^u \cos G(u) \, du = I(0) + \int_0^T e^u I(u) \, du , $$
and the absolute value is at most $\frac{2}{\omega(0)} + \int_0^T \frac{2 e^u}{\omega(u)} \, du$. Divided by $e^T$ this tends to 0 as $T \to \infty$, because $\frac{1}{\omega(u)} \to 0$. With $t = e^T$ and $y = e^u$ we get $\frac1t \int_1^t \cos G(\ln y) \, dy \to 0$.

For $n \le y < n + 1$ the numbers $\cos G(\ln y)$ and $s_n$ differ by at most $G(\ln (n + 1)) - G(\ln n)$, and this tends to 0 by part 2. So $\frac1n \sum_{j=1}^{n-1} s_j \to 0$ too, and the arithmetic means $\sigma_n$ tend to 0. By @prop:fejr-cesaro-abel a series that is (C, 1) summable to 0 is Abel summable to 0.
:::

::: solution exr:taub-least-value
1. On the grid the smallest value is $0.0017$, at $\xi = 12$. This is more than 34 times the least value, because the minimum is narrow. The three deepest minima on finer grids are $4.996 \cdot 10^{-5}$ at $\xi = 12.0122$, $8.988 \cdot 10^{-5}$ at $\xi = 16.9827$ and $7.169 \cdot 10^{-4}$ at $\xi = 4.9705$.
2. Since $|e^{i\alpha} - e^{i\beta}| \le |\alpha - \beta|$, the difference is at most $2\pi \, |\xi - \xi'| \int_0^\infty v \, |K(v)| \, dv$. The integral is at most
$$ \int_0^{\sqrt2} 2v \, dv + \big( e + e^{\sqrt2} \big) \int_{\sqrt2}^\infty v e^{-v} \, dv = 2 + \big( e + e^{\sqrt2} \big) (1 + \sqrt2) \, e^{-\sqrt2} < 6.02 , $$
and $2\pi \cdot 6.02 < 38$.
3. By part 2, $|\hat K| \ge m$ on $[\xi, \xi + d]$ with $d = \frac{|\hat K(\xi)| - m}{38}$. So the program goes from $x$ to $x + d$ again and again. The steps are long where $|\hat K|$ is large, and short near a minimum that is close to 0.

```go file=examples/N23/tauber/kernel.go region=above
for x := a; x < b; steps++ {
    next := x + (f(x)-m)/L
    if next <= x {
        return steps, false
    }
    x = next
}
return steps, true
```

With $m = 4.99 \cdot 10^{-5}$ the walk from 0 to 20 needs 76486 steps. With $m = 5.01 \cdot 10^{-5}$ it stops near $12.012$. The interval $[-20, 0]$ needs no new computation, because $K$ is real and so $|\hat K(-\xi)| = |\hat K(\xi)|$. The formula with $\zeta$ and the additions have rounding errors near $10^{-13}$, so this is a careful computation and not a proof.

4. It is $6.529 \cdot 10^{-6}$, at $\xi = 28.99495$. There $\sqrt2 \, \xi = 41.0050$, so both $\xi$ and $\sqrt2 \, \xi$ are close to integers.
:::

::: solution exr:taub-lean
The first theorem is the estimate for one $N$. The sum over $n < N$ uses Bernoulli's inequality, and the rest is compared with a geometric series. The second theorem takes $x = 1 - \frac1N$ and three numbers that are each less than $\frac\varepsilon3$.

```lean
import Mathlib.Analysis.Asymptotics.SpecificAsymptotics
import Mathlib.Analysis.SpecificLimits.Normed

open Filter Finset Topology

theorem tauber_bound (a : ℕ → ℝ) (N : ℕ) (hN : 1 ≤ N) (S : ℝ)
    (hS : ∀ n, N ≤ n → (n : ℝ) * |a n| ≤ S)
    (hs : Summable fun n => a n * (1 - (N : ℝ)⁻¹) ^ n) :
    |∑ n ∈ range N, a n - ∑' n, a n * (1 - (N : ℝ)⁻¹) ^ n|
      ≤ (N : ℝ)⁻¹ * ∑ n ∈ range N, (n : ℝ) * |a n| + S := by
  have hN' : (1 : ℝ) ≤ N := by exact_mod_cast hN
  have hpos : (0 : ℝ) < N := by linarith
  have hi : (0 : ℝ) < (N : ℝ)⁻¹ := inv_pos.mpr hpos
  have hi1 : (N : ℝ)⁻¹ ≤ 1 := inv_le_one_of_one_le₀ hN'
  have hx0 : 0 ≤ 1 - (N : ℝ)⁻¹ := by linarith
  have hx1 : 1 - (N : ℝ)⁻¹ < 1 := by linarith
  have head : |∑ n ∈ range N, a n * (1 - (1 - (N : ℝ)⁻¹) ^ n)|
      ≤ (N : ℝ)⁻¹ * ∑ n ∈ range N, (n : ℝ) * |a n| := by
    rw [mul_sum]
    refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun n _ => ?_)
    have hb := one_add_mul_le_pow (a := -(N : ℝ)⁻¹) (by linarith) n
    have hp : (1 - (N : ℝ)⁻¹) ^ n ≤ 1 := pow_le_one₀ hx0 hx1.le
    have hb' : 1 - (1 - (N : ℝ)⁻¹) ^ n ≤ n * (N : ℝ)⁻¹ := by
      rw [← sub_eq_add_neg] at hb
      linarith
    rw [abs_mul, abs_of_nonneg (by linarith : 0 ≤ 1 - (1 - (N : ℝ)⁻¹) ^ n)]
    calc |a n| * (1 - (1 - (N : ℝ)⁻¹) ^ n)
        ≤ |a n| * (n * (N : ℝ)⁻¹) :=
          mul_le_mul_of_nonneg_left hb' (abs_nonneg _)
      _ = (N : ℝ)⁻¹ * (n * |a n|) := by ring
  have tail : |∑' n, a (n + N) * (1 - (N : ℝ)⁻¹) ^ (n + N)| ≤ S := by
    have hg := (hasSum_geometric_of_lt_one hx0 hx1).mul_left (S * (N : ℝ)⁻¹)
    have he : S * (N : ℝ)⁻¹ * (1 - (1 - (N : ℝ)⁻¹))⁻¹ = S := by
      field_simp
      ring
    rw [he] at hg
    rw [← Real.norm_eq_abs]
    refine tsum_of_norm_bounded hg fun n => ?_
    have h1 : (N : ℝ) * |a (n + N)| ≤ S := by
      refine le_trans ?_ (hS (n + N) (Nat.le_add_left N n))
      have : (N : ℝ) ≤ ((n + N : ℕ) : ℝ) := by exact_mod_cast Nat.le_add_left N n
      exact mul_le_mul_of_nonneg_right this (abs_nonneg _)
    have h2 : |a (n + N)| ≤ S * (N : ℝ)⁻¹ := by
      rw [← div_eq_mul_inv, le_div_iff₀ hpos]
      linarith
    have h3 : (1 - (N : ℝ)⁻¹) ^ (n + N) ≤ (1 - (N : ℝ)⁻¹) ^ n :=
      pow_le_pow_of_le_one hx0 hx1.le (Nat.le_add_right n N)
    rw [Real.norm_eq_abs, abs_mul, abs_of_nonneg (pow_nonneg hx0 _)]
    exact mul_le_mul h2 h3 (pow_nonneg hx0 _) ((abs_nonneg _).trans h2)
  have split := hs.sum_add_tsum_nat_add N
  have heq : ∑ n ∈ range N, a n - ∑' n, a n * (1 - (N : ℝ)⁻¹) ^ n
      = ∑ n ∈ range N, a n * (1 - (1 - (N : ℝ)⁻¹) ^ n)
        - ∑' n, a (n + N) * (1 - (N : ℝ)⁻¹) ^ (n + N) := by
    rw [← split]
    simp only [mul_sub, mul_one, sum_sub_distrib]
    ring
  rw [heq]
  exact (abs_sub _ _).trans (add_le_add head tail)

theorem tauber_first (a : ℕ → ℝ) (s : ℝ)
    (hs : ∀ x : ℝ, 0 ≤ x → x < 1 → Summable fun n => a n * x ^ n)
    (hf : Tendsto (fun x : ℝ => ∑' n, a n * x ^ n) (𝓝[<] 1) (𝓝 s))
    (ha : Tendsto (fun n : ℕ => (n : ℝ) * a n) atTop (𝓝 0)) :
    Tendsto (fun N => ∑ n ∈ range N, a n) atTop (𝓝 s) := by
  have hb : Tendsto (fun n : ℕ => (n : ℝ) * |a n|) atTop (𝓝 0) := by
    have h := ha.abs
    simpa [abs_mul] using h
  have hx : Tendsto (fun N : ℕ => 1 - (N : ℝ)⁻¹) atTop (𝓝[<] 1) := by
    refine tendsto_nhdsWithin_iff.mpr ⟨?_, ?_⟩
    · simpa using (tendsto_inv_atTop_nhds_zero_nat (𝕜 := ℝ)).const_sub 1
    · filter_upwards [eventually_ge_atTop 1] with N hN
      have : (0 : ℝ) < (N : ℝ)⁻¹ := by positivity
      simpa using this
  have hF := hf.comp hx
  have hc := hb.cesaro
  rw [Metric.tendsto_atTop] at hF hb hc ⊢
  intro ε hε
  obtain ⟨N₁, h₁⟩ := hF (ε / 3) (by linarith)
  obtain ⟨N₂, h₂⟩ := hb (ε / 3) (by linarith)
  obtain ⟨N₃, h₃⟩ := hc (ε / 3) (by linarith)
  refine ⟨max 1 (max N₁ (max N₂ N₃)), fun N hN => ?_⟩
  simp only [max_le_iff] at hN
  obtain ⟨hN0, hN1, hN2, hN3⟩ := hN
  have hN' : (1 : ℝ) ≤ N := by exact_mod_cast hN0
  have hi : (0 : ℝ) < (N : ℝ)⁻¹ := inv_pos.mpr (by linarith)
  have hi1 : (N : ℝ)⁻¹ ≤ 1 := inv_le_one_of_one_le₀ hN'
  have key := tauber_bound a N hN0 (ε / 3)
    (fun n hn => by
      have h := h₂ n (hN2.trans hn)
      rw [Real.dist_eq, sub_zero] at h
      exact (le_abs_self _).trans h.le)
    (hs _ (by linarith) (by linarith))
  have e1 := h₁ N hN1
  have e3 := h₃ N hN3
  rw [Real.dist_eq] at e1 e3 ⊢
  rw [sub_zero] at e3
  have e3' := (le_abs_self _).trans_lt e3
  simp only [Function.comp] at e1
  rw [abs_lt] at e1 ⊢
  rw [abs_le] at key
  constructor <;> linarith [key.1, key.2, e1.1, e1.2]
```
:::
