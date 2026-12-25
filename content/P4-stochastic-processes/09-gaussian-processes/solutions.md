---
title: Solutions
---

## Check yourself

::: answer chk:gpr-opening
1. The variances are $1$, and $\operatorname{Cov}(X_0, X_1) = 1$. So $\operatorname{Var}(X_0 - X_1) = 0$, and in the same way $\operatorname{Var}(X_1 - X_2) = 0$. Then $\operatorname{Var}(X_0 - X_2) = 0$, but $\operatorname{Cov}(X_0, X_2) = 0$ gives the variance $2$.
2. The model was chosen to agree with these data. Its error on values that it has seen says little about its error on new ones.
:::

::: answer chk:gpr-covariance
1. No. The variance $K(t, t) = 0$ for all $t$ would make all covariances $0$.
2. For sets of positive times. The time $0$ gives a row of zeros. For positive times see @exr:gpr-min.
3. $X_t = Z$ for all $t$, with one variable $Z$ of variance $1$.
:::

::: answer chk:gpr-stationary
1. No, since $\operatorname{Var} B_t = t$.
2. $r(h) = 3$ for all $h$, so $\operatorname{Var}(X_t - X_0) = 0$. For each $t$ almost surely $X_t = X_0$, and the variance is $3$.
3. Yes: $r(t - s) = \int \mathbf{1}_{[s, s+1]}(u) \mathbf{1}_{[t, t+1]}(u) \, du$, and $\sum a_i a_j r(t_i - t_j)$ is the integral of a square. The density is $f(x) = \frac1\pi \int_0^1 (1 - t) \cos(tx) \, dt = \frac{1 - \cos x}{\pi x^2}$ for $x \ne 0$, and $f(0) = \frac{1}{2\pi}$.
:::

::: answer chk:gpr-ou
1. $e^{-\lambda} = \frac12$, so $\lambda = \ln 2$. By the Markov property the value $X_0 = 5$ does not matter: the law is $\mathcal{N}(\frac12, \frac34)$.
2. It is a covariance, by @ex:gpr-four-covariances and part 1 of @prop:gpr-closure. It is not of the form $\sigma^2 e^{-\lambda |h|}$, because $r(2) > r(1)^2$ by the strict convexity of the square, while $r(0) = 1$. As $r$ is continuous, the process is continuous in probability, so by @prop:gpr-doob it is not Markov.
:::

::: answer chk:gpr-bridge
1. The law of $X_{1/2} + \frac32$, which is $\mathcal{N}(\frac32, \frac14)$.
2. Yes. Its covariance is $\min(1 - s, 1 - t) - (1 - s)(1 - t) = s + t - \max(s, t) - st = \min(s, t) - st$, and the paths stay continuous.
3. No, for no $H$: the variance $t^{2H}$ depends on $t$. The increments over intervals of a fixed length are stationary.
:::

::: answer chk:gpr-karhunen
1. One term: $\lambda_1 = 1$ and $e_1 = 1$.
2. The continuity of the paths. It makes each integral finite, and the integral is a limit of Riemann sums, so it is measurable.
3. The functions $t, \sin(\pi t), \sin(2 \pi t), \ldots$ are not orthogonal in $L^2$. So @eq:gpr-wiener-series is a series with independent coefficients, but not the expansion in the eigenfunctions of $\min(s, t)$.
:::

::: answer chk:gpr-regression
1. $A$ has two equal rows, so it is singular. The two values are almost surely equal. If the data are equal, leave one out. If not, the model without noise is wrong.
2. $k(100)$ is practically $0$, so the mean is $0$ and the standard deviation is $1$.
3. $\hat K$ depends on the times only. An outlier shows in the likelihood, or in the error when $y_i$ is predicted from the other values.
:::

## Exercises

::: solution exr:gpr-min
1. We have $\min(t_i, t_j) = \sum_{k \le \min(i, j)} (t_k - t_{k-1})$. Exchange the sums: the interval $k$ occurs with the factor $\sum_{i, j \ge k} a_i a_j = (a_k + \cdots + a_n)^2$. Each term is $\ge 0$. A time $0$ adds a row and a column of zeros, and equal times can be joined, so $\min(s, t)$ is a covariance function. If the sum is $0$, then all $a_k + \cdots + a_n$ are $0$, so $a_n = 0$, then $a_{n-1} = 0$, and so on.
2. By part 1, $M = U D U^{\mathsf T}$ with $D$ diagonal with the entries $t_k - t_{k-1}$ and $U$ lower triangular with all entries $1$ on and below the diagonal. So $\det M = \prod_k (t_k - t_{k-1})$.
3. No. The variance at $0$ would be $0$, but the covariance of the values at $0$ and $1$ would be $1$.
:::

::: solution exr:gpr-bridge-numbers
1. The variance is $t - 2t \cdot t + t^2 = t(1 - t)$. The covariance at $\frac14, \frac34$ is $\frac14 - \frac{3}{16} = \frac{1}{16}$, and both variances are $\frac{3}{16}$. The correlation is $\frac13$.
2. $X_{1/2}$ has the standard deviation $\frac12$, so the probability is $\mathbb{P}(|Z| > 2) \approx 0.0455$. For $B_{1/2}$ it is $\mathbb{P}(|Z| > \sqrt2) \approx 0.157$. The condition at the end halves the variance at $\frac12$.
:::

::: solution exr:gpr-cosine
1. $X_t = A \cos t + B \sin t$ with independent standard normal $A$ and $B$. Its covariance is $\cos s \cos t + \sin s \sin t = \cos(t - s)$.
2. Let $D = X_t - X_0 \cos t - X_{\pi/2} \sin t$. Here $\operatorname{Cov}(X_0, X_{\pi/2}) = 0$, $\operatorname{Cov}(X_t, X_0) = \cos t$ and $\operatorname{Cov}(X_t, X_{\pi/2}) = \sin t$. So $\operatorname{Var} D = 1 + \cos^2 t + \sin^2 t - 2 \cos^2 t - 2 \sin^2 t = 0$.
3. The maximum over $t$ is $\sqrt{A^2 + B^2}$, and $A^2 + B^2$ is exponential with the mean $2$. The probability is $e^{-x^2/2}$.
:::

::: solution exr:gpr-closure
1. This is part 4 of @prop:gpr-closure with $f(t) = K(t, t)^{-1/2}$.
2. The powers $K^n$ are covariance functions by part 2, and $K^0 = 1$ is one. So are the partial sums of $\sum_{n \ge 0} K^n$ and $\sum_{n \ge 1} K^n/n$. For $|K| < 1$ they converge at each point to the two functions, and part 3 applies.
3. Take the times $0, u, 2u$ and $a_1 = a_2 = a_3 = 1$. The sum in @eq:gpr-psd is $3 + 4e^{-u} + 2 e^{-2u} - \frac92$, which is negative for large $u$.
:::

::: solution exr:gpr-stationary
1. For each $h$ the variable $U + h$ modulo $2\pi$ is uniform on $[0, 2\pi)$, so $(X_{t_i + h})_i$ and $(X_{t_i})_i$ have the same law. The mean is $0$, and $\mathbb{E}[X_s X_t] = \mathbb{E}[\cos(s - t) + \cos(s + t + 2U)] = \cos(s - t)$. The variable $X_0$ is bounded by $\sqrt2$ and has the variance $1$, so it is not normal.
2. $(X_{t_1 + h}, \ldots, X_{t_n + h})$ is the same function of the shifted sequence $(\xi_{n + h})$, which has the same law. $r(0) = 1 + c^2$, $r(\pm 1) = c$, and $r(h) = 0$ for $|h| \ge 2$.
3. In part 2 the ratio is $c/(1 + c^2)$. As $1 + c^2 \ge 2|c|$, it takes exactly the values in $[-\frac12, \frac12]$. In general, let $a_1, \ldots, a_n = \pm 1$ be of one sign for $r(1) < 0$ and alternate for $r(1) > 0$. Then @eq:gpr-psd gives $n \, r(0) - 2(n - 1) |r(1)| \ge 0$ for each $n$, so $|r(1)| \le \frac12 r(0)$. The two sets are equal.
:::

::: solution exr:gpr-ou-inverse
Finitely many values of $W$ are a linear image of a Gaussian vector, so $W$ is a centered Gaussian process. For $0 < s \le t$ its covariance is $\sqrt{st} \, e^{-(\ln t - \ln s)/2} = \sqrt{st} \sqrt{s/t} = s$. With $W_0 = 0$ this is $\min(s, t)$ for all $s, t \ge 0$. The paths are almost surely continuous on $(0, \infty)$. Let $B$ be a Brownian motion. The countable families $(W_q)$ and $(B_q)$ with rational $q \ge 0$ have the same law (@prop:kext-fdd-determine). The event that $x_q \to 0$ as $q \to 0$ along the rationals is measurable, and it has the probability $1$ for $B$, so also for $W$. By the continuity on $(0, \infty)$ then $W_t \to 0$ as $t \to 0$ through all reals.
:::

::: solution exr:gpr-bridge-time
$Y$ is a centered Gaussian process. For $s \le t < 1$ we have $\frac{s}{1-s} \le \frac{t}{1-t}$, so the covariance is $(1 - s)(1 - t) \frac{s}{1 - s} = s - st$. For $t = 1$ both sides are $0$. The paths are continuous on $[0, 1)$ where those of $B$ are. With $u = t/(1-t)$ we have $1 - t = 1/(1 + u)$ and $Y_t = B_u/(1 + u) \to 0$ as $t \to 1$, almost surely, by @prop:brown-lln.

For continuous paths the event on the left is given by the countably many rational $t$, so it has the same probability for all bridges, and we can take $X = Y$. Divide $Y_t \le a(1 - t) + bt$ by $1 - t$. It becomes $B_u \le a + bu$, and $u$ runs through $[0, \infty)$ as $t$ runs through $[0, 1)$. At $t = 1$ the condition is $0 \le b$.
:::

::: solution exr:gpr-eigenvalues
For continuous $f$ let $u(s) = \int_0^1 \min(s, t) f(t) \, dt = \int_0^s t f(t) \, dt + s \int_s^1 f(t) \, dt$. Then $u'(s) = \int_s^1 f(t) \, dt$ and $u'' = -f$, with $u(0) = 0$ and $u'(1) = 0$. If $u = \lambda f$ with $\lambda > 0$, then $\lambda f'' = -f$, $f(0) = 0$ and $f'(1) = 0$. So $f$ is a multiple of $\sin(\omega t)$ with $\omega > 0$, $\lambda = 1/\omega^2$ and $\cos \omega = 0$, that is $\omega = (k - \frac12)\pi$. Conversely, for such $f$ the functions $u$ and $f/\omega^2$ have the same second derivative and the same boundary conditions, so they are equal. As in @ex:gpr-bridge-expansion, the list of @prop:gpr-mercer contains each of these. Further $\int_0^1 \sin^2(\omega t) \, dt = \frac12 - \frac{\sin 2\omega}{4 \omega} = \frac12$, which gives the factor $\sqrt2$. The equation @eq:gpr-trace is $\frac12 = \sum_k \frac{4}{(2k-1)^2 \pi^2}$, or $\sum_k \frac{1}{(2k-1)^2} = \frac{\pi^2}{8}$.
:::

::: solution exr:gpr-hurst
1. $K_1(s, t) = \frac12 (s^2 + t^2 - (s - t)^2) = st$. The process $X_t = tZ$ has this covariance. Its paths are straight lines with a random slope.
2. A process with the covariance $K_H$ would have $\operatorname{Var}(X_2 - 2 X_1) = 2^{2H} - 4 \cdot \frac12 (2^{2H} + 1 - 1) + 4 = 4 - 2^{2H}$. This is negative for $H > 1$.
3. Near $0$ the function $(1 - \cos x)|x|^{-1-2H}$ behaves like $\frac12 |x|^{1 - 2H}$, which is not integrable for $H \ge 1$. So $C_H = \infty$.
:::

::: solution exr:gpr-existence
1. Let $K_n$ be the matrix of the first $n$ times, and suppose that $K_n = L_n L_n^{\mathsf T}$ with $L_n$ lower triangular. Let $c = (K(t_i, t_{n+1}))_{i \le n}$ and $\kappa = K(t_{n+1}, t_{n+1})$. If $K_n a = 0$, then @eq:gpr-psd for the vector $(xa, 1)$ is $2x \langle a, c \rangle + \kappa \ge 0$ for all real $x$, so $\langle a, c \rangle = 0$. Thus $c$ is orthogonal to the kernel of the symmetric matrix $K_n$, and $c = K_n b$ for some $b$. The new row is $(l, d)$ with $l = L_n^{\mathsf T} b$. It satisfies $L_n l = K_n b = c$ and $|l|^2 = \langle b, K_n b \rangle = \langle b, c \rangle$. By @eq:gpr-psd for $(-b, 1)$, $\kappa - \langle b, c \rangle \ge 0$, and we take $d = \sqrt{\kappa - |l|^2}$. The start is $L_{11} = \sqrt{K(t_1, t_1)}$. The process $X_{t_n} = \sum_{j \le n} L_{nj} Z_j$ is Gaussian with the covariance $K$.
2. For rational $q, q' \to t$ we have $\mathbb{E}[(X_q - X_{q'})^2] = K(q, q) - 2 K(q, q') + K(q', q') \to 0$. So $X_q$ has a limit $X_t$ in mean square, and for rational $t$ it is the old $X_t$ almost surely. Linear combinations of values $X_t$ are limits in mean square of centered normal variables or zeros, so they are normal or constant. By the continuity of $K$ the covariance of the limits is $K$.
:::

::: solution exr:gpr-herglotz
If $r$ has the integral form, then $\sum a_j a_k r(j - k) = \int |\sum a_j e^{ijx}|^2 \mu_s(dx) \ge 0$, where $\mu_s(A) = \frac12(\mu(A) + \mu(-A))$ is the symmetric form of $\mu$, with the same integrals of cosines. As $r$ is even, @thm:gpr-existence gives the process.

Conversely let $r$ be such a covariance. If $r(0) = 0$, then $r = 0$, and $\mu = 0$ has the integral form. Now let $r(0) > 0$. As in the proof of @thm:gpr-spectral, $\sum r(j - k) z_j \overline{z_k} \ge 0$ for complex $z_j$, and $z_j = e^{-ijx}$ gives $f_N \ge 0$. Among the pairs $(j, k)$ there are $N - |n|$ with $j - k = n$, so
$$ \int_{-\pi}^{\pi} e^{inx} f_N(x) \, dx = \Big( 1 - \frac{|n|}{N} \Big) r(n) \qquad (|n| < N) . $$
For $n = 0$ the integral is $r(0)$. So $f_N(x) \, dx / r(0)$ are laws on the compact set $[-\pi, \pi]$, and they are tight. By @thm:wconv-prokhorov a subsequence converges weakly to a law $\nu$. The function $e^{inx}$ is bounded and continuous, so $\int e^{inx} \nu(dx) = r(n)/r(0)$. The real part with $\mu = r(0) \nu$ is the claim.
:::

::: solution exr:gpr-markov
1. Let the equation hold and let $t < u$. Put $W = X_u - \frac{K(t, u)}{K(t, t)} X_t$. For $s \le t$ we have $\operatorname{Cov}(W, X_s) = K(s, u) - K(t, u) K(s, t)/K(t, t) = 0$. As in the proof of @prop:gpr-ou-time-change, $W$ is independent of $\mathcal{F}_t$, and the conditional law of $X_u$ given $\mathcal{F}_t$ depends only on $X_t$. Conversely, if $X$ is Markov, then $\mathbb{E}[X_u \mid \mathcal{F}_t] = \mathbb{E}[X_u \mid X_t] = \frac{K(t, u)}{K(t, t)} X_t$. Multiply by $X_s$ and take the mean.
2. For Brownian motion both sides are $st$. For the bridge both are $s(1 - u) t (1 - t)$. For a continuous stationary covariance the equation is $r(a + b) r(0) = r(a) r(b)$, and the last step of the proof of @prop:gpr-doob solves it.
3. Let $a = 2H$. Then $K(1, 3) = \frac12(1 + 3^a - 2^a)$, $K(2, 2) = 2^a$, $K(1, 2) = \frac12 2^a$ and $K(2, 3) = \frac12(2^a + 3^a - 1)$. The equation becomes $g(a) = 3^a - 3 \cdot 2^a + 3 = 0$. It holds for $a = 1$ and $a = 2$. The derivative $g'(a) = 2^a \big( (\frac32)^a \ln 3 - 3 \ln 2 \big)$ has one zero, so $g$ has at most two zeros. In $0 < a < 2$ the only one is $a = 1$, which is $H = \frac12$. There the process is Markov by part 2.
:::

::: solution exr:gpr-posterior
1. Let $Aa = 0$. Then $\operatorname{Var}(\sum_i a_i X_{t_i}) = \langle a, Aa \rangle = 0$, so $\langle a, k(s) \rangle = \operatorname{Cov}(X_s, \sum_i a_i X_{t_i}) = 0$. So $k(s)$ is orthogonal to the kernel of the symmetric matrix $A$, and it lies in its range.
2. Two solutions differ by some $a$ with $Aa = 0$, and $\langle a, Y - m_n \rangle$ has the mean $0$ and the variance $0$. Let $R_s = X_s - \hat m(s)$. The covariances of $R_s$ with $Y$ are $k(s) - A w(s) = 0$. The rest of the proof of the theorem does not change: $R$ is independent of $Y$, and $\operatorname{Cov}(R_s, R_t) = \operatorname{Cov}(R_s, X_t) = K(s, t) - \langle w(s), k(t) \rangle$.
3. Here $k(s) = (\cos s, \sin s, -\cos s)$, and the third row of $A$ is minus the first. One solution is $w(s) = (\cos s, \sin s, 0)$. So $\hat m(s) = X_0 \cos s + X_{\pi/2} \sin s$ and $\hat K(s, t) = \cos(s - t) - \cos s \cos t - \sin s \sin t = 0$. Two values fix the path, as in @exr:gpr-cosine.
:::

::: solution exr:gpr-bridge-square
1. Let $S_n(t) = \sum_{k \le n} \sqrt{\lambda_k} Z_k e_k(t)$, with the norm $\|\cdot\|$ of $L^2$. By @eq:gpr-kl, $\mathbb{E}\|X - S_n\|^2 \to 0$, so $\|S_n\| \to \|X\|$ in mean square, and almost surely along a subsequence. As the $e_k$ are orthonormal, $\|S_n\|^2 = \sum_{k \le n} \lambda_k Z_k^2$, which increases with $n$. So it converges almost surely to $\|X\|^2 = U$.
2. By monotone convergence $\mathbb{E}[U] = \sum \lambda_k = \frac16$. The partial sums have the variance $2 \sum_{k \le n} \lambda_k^2$, and by monotone convergence for the second moments $\operatorname{Var} U = 2 \sum_k \frac{1}{k^4 \pi^4} = \frac{2}{90} = \frac{1}{45}$.
3. For $v \ge 0$ we have $\mathbb{E}[e^{-v Z_1^2}] = \frac{1}{\sqrt{2\pi}} \int e^{-(1 + 2v) z^2/2} \, dz = (1 + 2v)^{-1/2}$. The independence gives the product for the partial sums, and dominated convergence gives the limit.
:::

::: solution exr:gpr-displacement
1. $D_t$ is the limit of Riemann sums, which are centered and normal, and their variances converge. So $D_t$ is normal, with the variance
$$ \int_0^t \!\! \int_0^t \sigma^2 e^{-\lambda |s - u|} \, ds \, du = 2 \sigma^2 \int_0^t (t - h) e^{-\lambda h} \, dh = \frac{2 \sigma^2}{\lambda^2} (\lambda t - 1 + e^{-\lambda t}) =: v(t) . $$
For small $t$ it is close to $\sigma^2 t^2$, as for a constant velocity. For large $t$ it is close to $2 \sigma^2 t/\lambda$, as for Brownian motion.
2. $D$ is a centered Gaussian process, and $\mathbb{E}[(D_t - D_s)^2] = v(t - s)$ for $s \le t$ because $V$ is stationary. So $\operatorname{Cov}(D_s, D_t) = \frac12 (v(s) + v(t) - v(t - s))$. With $2\sigma^2/\lambda = c$ we have $v(t) = c \big( t - (1 - e^{-\lambda t})/\lambda \big) \to ct$. So the covariance tends to $cs = c \min(s, t)$. The characteristic functions of the vectors $(D_{t_1}, \ldots, D_{t_n})$ converge, and with them those of all linear combinations. By @thm:chf-cramer-wold the laws converge.
3. The two cases have different formulas. The abstract of the paper takes a given initial velocity $u_0$ and shows that $s - \frac{u_0}{\beta}(1 - e^{-\beta t})$ is normal, where $s$ is the displacement and $\beta$ is our $\lambda$. So the start is fixed there. If $V_0 = v_0$ is fixed, then $D_t$ has the mean $v_0 (1 - e^{-\lambda t})/\lambda$ and the variance $\frac{\sigma^2}{\lambda^2} (2 \lambda t - 3 + 4 e^{-\lambda t} - e^{-2 \lambda t})$. The mean square of $D_t$, averaged over $v_0 \sim \mathcal{N}(0, \sigma^2)$, is $v(t)$ again.
:::

::: solution exr:gpr-mercer
1. For continuous $f$, $\langle \mathcal{K} f, f \rangle = \iint K(s, t) f(s) f(t) \, ds \, dt$ is the limit of the sums $m^{-2} \sum_{i,j} K(\frac im, \frac jm) f(\frac im) f(\frac jm) \ge 0$. The continuous functions are dense in $L^2$, so the inequality holds for all $f$. Hence $\lambda_k = \langle \mathcal{K} e_k, e_k \rangle \ge 0$, and $\lambda_k \ne 0$. The function $\mathcal{K} e_k$ is continuous, since $K$ is uniformly continuous. So $e_k = \mathcal{K} e_k/\lambda_k$ has a continuous version.
2. Let $K_n = K - \sum_{k \le n} \lambda_k e_k(s) e_k(t)$, and let $\mathcal{K}_n$ be its operator. Then $\langle \mathcal{K}_n f, f \rangle = \sum_{k > n} \lambda_k \langle f, e_k \rangle^2 \ge 0$. If $K_n(t_0, t_0) < 0$, then $K_n < 0$ on $J \times J$ for a short interval $J$ around $t_0$, and $f = \mathbf{1}_J$ gives a negative value. So $K_n(t, t) \ge 0$, and the bound follows as $n \to \infty$.
3. By the Cauchy-Schwarz inequality
$$ \sum_{m < k \le n} \lambda_k |e_k(s) e_k(t)| \le \Big( \sum_{m < k \le n} \lambda_k e_k(s)^2 \Big)^{1/2} K(t, t)^{1/2} . $$
The first factor is small for large $m$, and $K(t, t)$ is bounded. So the series converges uniformly in $t$ to a continuous function $q_s(t)$. Let $f \in L^2$. Then $\int q_s f = \sum_k \lambda_k e_k(s) \langle f, e_k \rangle$. By the same inequality this series converges uniformly in $s$, since $\sum_k \lambda_k^2 e_k(s)^2 \le \lambda_1 K(s, s)$ and $\sum_k \langle f, e_k \rangle^2 \le \|f\|^2$. In $L^2$ its sum is $\mathcal{K} f$. Both are continuous in $s$, so $\int q_s f = \int K(s, t) f(t) \, dt$ for every $s$ and $f$, and $q_s = K(s, \cdot)$.
4. For $t = s$ the partial sums of $\sum_k \lambda_k e_k(s)^2$ are continuous and increase to the continuous limit $K(s, s)$. By Dini's theorem they converge uniformly. Then the inequality of part 3 gives uniform and absolute convergence on $[0, 1]^2$.
5. This part needs the paper [@mercer1909]. Compare its hypothesis on $K$ with the two forms used here, sums over points and double integrals with a continuous function. Step 1 and the idea of step 2 show that for a continuous $K$ they are equivalent.
:::

::: solution exr:gpr-fit
Parts 1 and 2 are the two columns of the table in Section 9.7, from `FitMaunaLoa` with $30$ starts and seed $1$. The parameters $\theta_1, \ldots, \theta_{11}$ are

- $195.2$, $127.4$, $2.816$, $145.8$, $1.506$, $0.6870$, $1.213$, $1$, $0.1990$, $0.1293$, $0.1975$ with the log likelihood $-162.09$, mean error $2.30$ ppm, $50$ of $120$ months in the band,
- $60.29$, $35.65$, $2.804$, $143.8$, $1.504$, $0.5869$, $1.057$, $1$, $0.1956$, $0.1267$, $0.1971$ with the log likelihood $-162.27$, mean error $0.98$ ppm, $117$ of $120$ months.

Part 3. The rule is the one of the text: take the highest log likelihood. There are $574$ months to December 2005. The $30$ starts end at three maxima. The best has the log likelihood $-128.22$, from $19$ starts, with $\theta_1 = 81.95$ and $\theta_2 = 76.89$. For 2006 to 2015 its mean error is $1.84$ ppm, and $94$ of the $120$ months are in the band. In December 2015 the error is $4.63$ ppm and the half width $3.53$ ppm. So the rule gives a band that is too narrow again.

The second maximum, from $9$ starts, has the log likelihood $-130.16$, with $\theta_1 = 37.03$ and $\theta_2 = 20.08$. Its mean error is $-0.72$ ppm and all $120$ months are in the band, but the half width in December 2015 is $9.84$ ppm. In both tests the maximum with the shorter length of the trend does better. This is a reason to try another rule on a new decade, and no proof that the rule is right: the two decades that suggested it cannot test it.
:::

::: solution exr:gpr-lean-min
The matrix is positive semidefinite, and this is the inequality for its quadratic form.

```lean
import Mathlib.Probability.BrownianMotion.GaussianProjectiveFamily

open ProbabilityTheory

example (I : Finset NNReal) (a : I → ℝ) :
    0 ≤ a ⬝ᵥ (BrownianReal.covMatrix I).mulVec a := by
  simpa using (BrownianReal.posSemidef_covMatrix I).dotProduct_mulVec_nonneg a
```
:::
