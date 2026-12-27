---
title: Solutions
---

## Check yourself

::: answer chk:bmc-opening
1. It is $2^{-8} \approx 0.0039$. The largest step $0.0179$ is about $4.6$ times as large, which is of the size $\sqrt{2 \ln 65536} \approx 4.7$.
2. No. On a segment the increments over the two halves of the step are equal, and not independent. At the grid times the joined path has the right joint law.
3. The first event is a countable intersection of events $\{B_q = 0\}$. An event of the product σ-algebra is decided by the values at countably many times (@thm:kext-countable-coordinates). If the second one were such an event, the zero function changed at one other time would belong to it, and it does not.
:::

::: answer chk:bmc-modifications
1. The set where $X_t \ne Y_t$ for some $t \in T$ is a countable union of null sets, so it is a null set.
2. They have the same finite-dimensional laws, since $-Z$ has the law of $Z$. $Y$ is not a modification of $X$, since $\mathbb{P}(tZ = -tZ) = \mathbb{P}(Z = 0) = 0$ for $t \ne 0$.
3. No. At the time $\frac13$ the two processes differ with probability $\frac12$.
:::

::: answer chk:bmc-chentsov
1. Here $\alpha = 6$ and $\beta = 1$, so for the orders below $\frac16$.
2. $\gamma < \beta/\alpha$ makes the sum in Step 1 finite, and such a $\gamma > 0$ exists only for $\beta > 0$.
3. On the side of $s$ the chain goes from $\frac{8}{64}$ to $\frac{12}{64}$, $\frac{14}{64}$ and $\frac{15}{64}$, with one step at each of the levels $4$, $5$ and $6$. On the side of $t$ it goes from $\frac{16}{64}$ to $\frac{20}{64}$ at the level $4$, stays there at the level $5$, and goes to $\frac{21}{64}$ at the level $6$.
:::

::: answer chk:bmc-existence
1. It is $15 \lvert t - s \rvert^3$. So $\alpha = 6$ and $\beta = 2$, and the orders are those below $\frac13$.
2. The moment $2m$ gives the orders below $\frac12 - \frac1{2m}$. This is above $0.45$ for $m > 10$, so the moment of order $22$ is enough.
3. The theorem works with one finite $\alpha$ at a time, and the constant $(2m - 1)!!$ grows without bound. Each $m$ has its own null set, and there are countably many of them.
:::

::: answer chk:bmc-sharp
1. Each step is at most $L \, 2^{-3n/4}$. So the sum is at most $2^n L^2 2^{-3n/2} = L^2 2^{-n/2}$.
2. A continuously differentiable function on $[a, b]$ is Lipschitz there, so it has the order $1 > \frac12$.
3. The probability that all $2^n$ bounds hold is the product $q^{2^n}$ by independence.
:::

::: answer chk:bmc-wiener-series
1. The supremum of the term $k$ is $\sqrt2 \, \lvert \xi_k \rvert / (k \pi)$. By the strong law, the mean of $\lvert \xi_k \rvert$ over $2^n \le k < 2^{n+1}$ tends to $\mathbb{E} \lvert \xi_1 \rvert > 0$ almost surely. So the block sums of these suprema do not tend to $0$, and the series of the suprema diverges.
2. All sines vanish at $t = 1$, so the variance is $1$ for each $n$. It comes from $\xi_0 t$.
3. $\frac14 + 2 \sum_{k \text{ odd}} \frac{1}{k^2 \pi^2} = \frac12$, so $\sum_{k \text{ odd}} \frac{1}{k^2} = \frac{\pi^2}{8}$.
:::

::: answer chk:bmc-dimensions
1. The first is $\langle u, B_t \rangle$ for a unit vector $u$, so its law is $N(0, t)$. The second has the law $N(0, 5t)$.
2. For $w(t) = t$ each maximum is $n \ge 1$, so $\rho = \sum_n 2^{-n} = 1$. For $w = \frac12$ it is $\frac12$.
3. Yes. By continuity it is the intersection of the events $\{w(q) \ge 0\}$ over the rational $q \in [0, 1]$. And it is closed for $\rho$, since uniform limits on $[0, 1]$ keep the inequality.
:::

::: answer chk:bmc-fields
1. The moment $2m$ gives the exponent $m$, and we need $m > 3$. So $m = 4$, the eighth moment.
2. $\operatorname{Var} X_{(1/2, 1/2)} = \frac12 \cdot \frac12 = \frac14$. The covariance is $\min(\frac12, 1) \cdot \min(1, \frac12) = \frac14$.
3. The coordinates $s_i$ and $t_i$ differ by at most $r < 2^{-m}$. Two numbers at such a distance, rounded down to multiples of $2^{-m}$, give the same multiple or two neighbouring ones.
:::

## Exercises

::: solution exr:bmc-moments
1. Let $\sigma^2 = \lvert t - s \rvert$ and let $m_k$ be the moments. The coefficient of $u^4$ in $e^{-\sigma^2 u^2 / 2}$ is $\frac{\sigma^4}{8}$, and it equals $\frac{i^4 m_4}{4!}$. So $m_4 = 3 \sigma^4$. The coefficient of $u^6$ is $-\frac{\sigma^6}{48} = \frac{i^6 m_6}{6!}$, so $m_6 = 15 \sigma^6$.
2. $\mathbb{E} \lvert Z \rvert^3 = \frac{2}{\sqrt{2\pi}} \int_0^\infty z^3 e^{-z^2/2} \, dz = \frac{4}{\sqrt{2\pi}} = 2 \sqrt{2/\pi}$, and the increment is $\lvert t - s \rvert^{1/2} Z$ in law.
3. $\mathbb{E} \lvert B_t - B_s \rvert^\alpha = c_\alpha \lvert t - s \rvert^{\alpha/2}$ with $c_\alpha = \mathbb{E} \lvert Z \rvert^\alpha < \infty$. This is @eq:bmc-moment with $\beta = \frac\alpha2 - 1$, which is positive for $\alpha > 2$. The orders are those below $\beta/\alpha = \frac12 - \frac1\alpha$.
:::

::: solution exr:bmc-rational-shift
1. $\mathbb{P}(B'_t \ne B_t) = \mathbb{P}(V \in t - \mathbb{Q}) = 0$, since $t - \mathbb{Q}$ is countable and $V$ has a density.
2. Let $t \ge 0$. Near $t$ there are times $p_n \to t$ with $p_n - V$ rational and times $q_n \to t$ with $q_n - V$ irrational. Then $B'_{p_n} = B_{p_n} + 1 \to B_t + 1$ and $B'_{q_n} = B_{q_n} \to B_t$. So $B'$ has no limit at $t$.
:::

::: solution exr:bmc-planar-angle
1. $\operatorname{Cov}(W^1_s, W^1_t) = (\cos^2 \theta + \sin^2 \theta) \min(s, t) = \min(s, t)$, and the same for $W^2$. Further $\operatorname{Cov}(W^1_s, W^2_t) = (\cos \theta \sin \theta - \sin \theta \cos \theta) \min(s, t) = 0$. The values of $W$ at finitely many times are linear in a Gaussian vector, so they are Gaussian, and the two groups are independent as in the proof of @prop:bmc-rotation. The paths are continuous for almost every $\omega$.
2. $\operatorname{Cov}(W^1_s, B^1_t) = \cos \theta \, \min(s, t)$. All these variables are jointly Gaussian, so independence holds exactly when $\cos \theta = 0$. Then $W^1$ is $-B^2$ or $B^2$.
3. By @ex:bmc-direction it is $1 - e^{-1/2} \approx 0.393$.
:::

::: solution exr:bmc-small-index
1. The moment $2m$ has the exponent $2mH = 0.2 m$. It is above $1$ for $m \ge 6$, so the twelfth moment is the first. Then $\beta = 0.2$ and $\alpha = 12$, and the orders are those below $\frac1{60}$.
2. We need $H - \frac1{2m} > 0.05$, that is $m > 10$. So the moment of order $22$ is the first one.
3. Now $0.2 m > 2$ is needed, so $m = 11$ and the moment of order $22$. Then $\beta = 0.2$, and the orders are those below $\frac{0.2}{22} = \frac1{110}$. Higher moments give all orders below $0.1$.
:::

::: solution exr:bmc-left-limits
1. For $t > 0$ and $0 < h < t$, $\mathbb{P}(N_t \ne N_{t-}) \le \mathbb{P}(N_t - N_{t-h} \ge 1) = 1 - e^{-h}$, and $h \downarrow 0$ gives $0$. At $t = 0$ the two are equal. On each path the first jump time is a $t$ with $N_t \ne N_{t-}$. So the event that all values agree is empty.
2. Take an event of probability $1$ on which $X_0 = Y_0$, $X_q = Y_q$ for all rational $q > 0$, and both paths are left-continuous on $(0, \infty)$. For $t > 0$ take rational $q_n \uparrow t$ with $0 < q_n < t$ and pass to the limit. The time $0$ has no times on its left, so there we use directly that $\mathbb{P}(X_0 = Y_0) = 1$.
:::

::: solution exr:bmc-scaling
1. $W_t = T^{-1/2} B_{Tt}$ is a Brownian motion (@thm:brown-invariance). With $s = T s'$ and $t = T t'$ the quotient is $T^{1/2 - \gamma} \lvert W_{t'} - W_{s'} \rvert / \lvert t' - s' \rvert^\gamma$. By continuity the suprema may be taken over rational pairs $s', t'$, so their law depends only on the finite-dimensional laws. Hence $L_T$ has the law of $T^{1/2 - \gamma} L_1$.
2. If $B$ has the order $\gamma$ on $[0, \infty)$ with the constant $c$, then $L_T \le c$ for all $T$. Since $L_1 \ge \lvert B_1 \rvert$,
$$ \mathbb{P}(L_T \le c) = \mathbb{P}(L_1 \le c \, T^{\gamma - 1/2}) \le \mathbb{P}(\lvert B_1 \rvert \le c \, T^{\gamma - 1/2}) \to 0 \quad (T \to \infty) . $$
So the event has probability $0$ for each $c = 1, 2, \ldots$, and so has the union.
:::

::: solution exr:bmc-linear-image
1. The increments of $B$ over disjoint intervals are independent, and $A$ acts on each of them. The covariance matrix of $A(B_t - B_s)$ is $(t - s) A A^{\mathsf T}$. If $A A^{\mathsf T}$ is the identity, the proof of @prop:bmc-rotation applies, since it uses only $Q Q^{\mathsf T} = I$. Conversely a $k$-dimensional Brownian motion has the covariance matrix $I$ at the time $1$. So the condition is $A A^{\mathsf T} = I$: the rows of $A$ are orthonormal.
2. Let $d = 2$, $X = B^1$ and $Y = \rho B^1 + \sqrt{1 - \rho^2} \, B^2$. Then $Y = \langle u, B \rangle$ for a unit vector $u$, so it is a Brownian motion, and $\operatorname{Cov}(X_s, Y_t) = \rho \min(s, t)$.
3. Let $\lvert x \rvert = \lvert y \rvert$. There is an orthogonal $Q$ with $Qx = y$. Then $\lvert x + B_t \rvert = \lvert Qx + Q B_t \rvert = \lvert y + Q B_t \rvert$ for all $t$, and $QB$ has the law of $B$.
:::

::: solution exr:bmc-path-functions
1. If $\rho(v, w) < \varepsilon/2$ with $\varepsilon < 1$, the first term of the sum gives $\max_{[0, 1]} \lvert v - w \rvert < \varepsilon$. Then $\lvert m(v) - m(w) \rvert < \varepsilon$.
2. Let $w(0) = 0 < a$. By the intermediate value theorem $T_a(w) \le t$ holds exactly when $\max_{[0, t]} w \ge a$. This maximum is the supremum over the rational times in $[0, t]$, so it is $\mathcal{C}$-measurable. For the second claim let $w(t) = a \min(t, 1)$ and $w_k = (1 - \frac1k) w$. Then $w_k \to w$ uniformly and $T_a(w) = 1$, but $T_a(w_k) = \infty$ for all $k$.
3. $H_\gamma$ is the union over $L = 1, 2, \ldots$ of the sets of the $w$ with $\lvert w(t) - w(s) \rvert \le L \lvert t - s \rvert^\gamma$ for all $s, t \in [0, 1]$. Each of them is closed, since a limit keeps each inequality. So $H_\gamma \in \mathcal{C}$. By @cor:bmc-holder, @prop:bmc-half and @prop:bmc-not-holder, $\mathbb{W}(H_\gamma)$ is $1$ for $\gamma < \frac12$ and $0$ for $\gamma \ge \frac12$.
:::

::: solution exr:bmc-sheet-boxes
1. The covariance of $X_s$ and $X_t$ is $\int \mathbf{1}_{R_s} \mathbf{1}_{R_t}$. The same combination of indicators as in $\Delta$ is the indicator of the box $S = (x, x'] \times (y, y']$. Covariances are bilinear, so $\operatorname{Cov}(\Delta, \Delta') = \int \mathbf{1}_S \mathbf{1}_{S'} = \lvert S \cap S' \rvert$ for two boxes. For $S = S'$ this is the area. For boxes without a common interior point it is $0$. Finitely many $\Delta$ are jointly Gaussian with the mean $0$, so uncorrelated ones are independent (@prop:lind-uncorrelated-independent).
2. Both processes are Gaussian with the mean $0$ and have continuous paths. The covariances are $\min(u, v)^2$ and $\min(u^2, v^2)$, which are equal. So the finite-dimensional laws agree.
:::

::: solution exr:bmc-coefficients
1. The integrand is continuous in $t$, so each $\xi_k$ is the limit of its Riemann sums on every path. These sums and $B_1$ are linear in values of $B$. So for each $n$ the vector $(\xi_0, \ldots, \xi_n)$ is a limit of centred Gaussian vectors, and it is Gaussian. By Fubini, with $\operatorname{Cov}(B_s - s B_1, B_t - t B_1) = \min(s, t) - st$ and the integral from the proof of @lem:bmc-sine-covariance,
$$ \mathbb{E}[\xi_j \xi_k] = 2 j k \pi^2 \int_0^1 \sin(j \pi s) \, \frac{\sin(k \pi s)}{k^2 \pi^2} \, ds = \begin{cases} 1 & j = k , \\ 0 & j \ne k , \end{cases} \qquad j, k \ge 1 . $$
The variable $B_1$ has the variance $1$, and $\operatorname{Cov}(B_1, B_t - t B_1) = t - t = 0$, so $\mathbb{E}[\xi_0 \xi_k] = 0$. An uncorrelated Gaussian vector has independent coordinates.
2. By @thm:bmc-wiener-series the series converges uniformly almost surely, to $W$ say. Then $f(t) = (B_t - t B_1) - (W_t - t \xi_0)$ is continuous with $f(0) = f(1) = 0$. The uniformly convergent series may be integrated term by term. So $\int_0^1 (W_t - t \xi_0) \sin(k \pi t) \, dt = \frac{\sqrt2 \, \xi_k}{k \pi} \cdot \frac12 = \frac{\xi_k}{\sqrt2 \, k \pi}$, and this is $\int_0^1 (B_t - t B_1) \sin(k \pi t) \, dt$ too. By @lem:bmc-sine-complete $f = 0$, and $B = W$ since $\xi_0 = B_1$.
:::

::: solution exr:bmc-holder-moments
1. Let $K = \sup_n 2^{n\gamma} M_n$ with $N = 1$. A supremum is at most the sum, so @eq:bmc-max-step gives
$$ \mathbb{E}[K^\alpha] \le \sum_{n \ge 0} 2^{n \alpha \gamma} \, \mathbb{E}[M_n^\alpha] \le C \sum_{n \ge 0} 2^{-n(\beta - \alpha\gamma)} = \frac{C}{1 - 2^{-(\beta - \alpha\gamma)}} . $$
By @eq:bmc-chain, $\lvert X_t - X_s \rvert \le \frac{2^{1 + \gamma} K}{1 - 2^{-\gamma}} \lvert t - s \rvert^\gamma$ for dyadic $s, t \in [0, 1]$ with $\lvert t - s \rvert < 1$. By continuity it holds for $\tilde X$ and all $s, t \in [0, 1]$, almost surely. So $L \le \frac{2^{1 + \gamma}}{1 - 2^{-\gamma}} K$ almost surely, and $A = \big(\frac{2^{1+\gamma}}{1 - 2^{-\gamma}}\big)^\alpha \, \frac{1}{1 - 2^{-(\beta - \alpha\gamma)}}$ works. $L$ is a random variable, since by continuity it is a supremum over rational pairs.
2. Choose $m$ with $2m \ge p$ and $\gamma < \frac12 - \frac1{2m}$, and use $\alpha = 2m$, $\beta = m - 1$. Almost every path of $B$ is continuous, so $B$ is indistinguishable from $\tilde B$ and has the same $L$ almost surely. So $\mathbb{E}[L^{2m}] < \infty$, and $\mathbb{E}[L^p] < \infty$. Finally $\lvert B_t \rvert = \lvert B_t - B_0 \rvert \le L t^\gamma \le L$ on $[0, 1]$.
:::

::: solution exr:bmc-fbm-rough
1. The increment has the law of $h^H Z$ with $Z \sim N(0, 1)$. So the probability is $\mathbb{P}(\lvert Z \rvert \le L h^{\gamma - H}) \le \frac{2}{\sqrt{2\pi}} L h^{\gamma - H} \to 0$.
2. For rational $a \ge 0$ and $\gamma' > H$ and whole $L, j \ge 1$ let $E$ be the event that $\lvert X_{a+h} - X_a \rvert \le L h^{\gamma'}$ for all $h \in (0, \frac1j]$. By part 1 $\mathbb{P}(E) = 0$, and there are countably many such events. Suppose that a path has the order $\gamma > H$ on an interval $[a', b']$ with $a' < b'$. Choose a rational $a \in [a', b')$ and a rational $\gamma' \in (H, \gamma)$. For $h \le 1$ we have $h^\gamma \le h^{\gamma'}$, so the path lies in one of the events $E$. For $H = \frac12$ this proves @prop:bmc-not-holder again, without the quadratic variation and without independent increments.
3. $\mathbb{E}[Q_n] = 2^n \cdot 2^{-2nH} = 2^{n(1 - 2H)}$. It tends to $\infty$ for $H < \frac12$, is $1$ for $H = \frac12$, and tends to $0$ for $H > \frac12$. So for $H > \frac12$ the sum of squares cannot show that the paths are rough.
:::

::: solution exr:bmc-series-speed
1. Let $\gamma < \delta < \frac12$. In Step 2 use the level $2^{-n\delta}$. Since $\sigma \le 2^{-n/2}/2$, it is at least $2 \cdot 2^{n(1/2 - \delta)}$ standard deviations, so the probability in @eq:bmc-block-tail with this level is at most $2^n (4^n + 1) \exp(-2 \cdot 2^{n(1 - 2\delta)})$. The sum over $n$ is finite. By Markov's inequality $\mathbb{P}(4^{-n} R_n \ge 2^{-n\delta}) \le \sqrt2 \cdot 2^{-n(1 - \delta)}$, with a finite sum too. So almost surely $\lVert P_{n,m} \rVert \le 2 \cdot 2^{-n\delta}$ for all large $n$ and all $m$ of the block $n$. Let $2^n \le m < 2^{n+1}$. Then
$$ \lVert B - S_m \rVert \le \lVert P_{n, 2^{n+1} - 1} \rVert + \lVert P_{n,m} \rVert + \sum_{j > n} \lVert P_{j, 2^{j+1} - 1} \rVert \le c \, 2^{-n\delta} \le c \, 2^\delta m^{-\delta} , $$
with a constant $c$ that depends on $\delta$ only. This is at most $m^{-\gamma}$ for large $m$.
2. The variable $B_{1/2} - S_m(\frac12)$ is normal with the mean $0$ and the variance
$$ v_m = 2 \sum_{k > m, \, k \text{ odd}} \frac{1}{k^2 \pi^2} \ge \frac{1}{\pi^2} \int_{m+2}^\infty \frac{dx}{x^2} = \frac{1}{\pi^2 (m + 2)} , $$
since the first odd $k > m$ is at most $m + 2$ and $\frac{2}{k^2} \ge \int_k^{k+2} x^{-2} \, dx$. So the event $A_m = \{\lVert B - S_m \rVert \le m^{-\gamma}\}$ has $\mathbb{P}(A_m) \le \mathbb{P}(\lvert Z \rvert \le m^{-\gamma} v_m^{-1/2}) \to 0$, because $\gamma > \frac12$. The probability that $A_m$ holds for all large $m$ is at most $\liminf_m \mathbb{P}(A_m) = 0$.
:::

::: solution exr:bmc-log-field
1. We have $\varphi'(r) = -1 / \big(r (1 + \ln(\sqrt d / r))\big)$. The function $r (1 + \ln(\sqrt d / r))$ has the derivative $\ln(\sqrt d / r) \ge 0$, so $\lvert \varphi' \rvert$ decreases. On the event $\lvert t - U \rvert \ge R - h \ge R/2$, and the two radii differ by at most $h$. By the mean value theorem $\lvert X_t - X_s \rvert \le h \lvert \varphi'(R/2) \rvert = 2h / \big(R (1 + \ln(2 \sqrt d / R))\big)$, which is at most the claimed bound.
2. Both radii are below $3h$ and at most $\sqrt d$, so they are at most $r$. Since $\varphi$ decreases, both values are at least $\varphi(r)$ and at most $\varphi(r')$. With $y = \ln(\sqrt d / r) \ge 0$,
$$ \varphi(r') - \varphi(r) = \ln \frac{1 + y + \ln(r/r')}{1 + y} \le \ln\big(1 + \ln(r/r')\big) \le \ln(r/r') . $$
3. Let $\omega_d$ be the area of the unit sphere. The density of $U$ is at most $1$. With $v = \ln(\sqrt d / R)$, part 1 gives
$$ \begin{aligned} \mathbb{E}\big[\lvert X_t - X_s \rvert^d ; \lvert s - U \rvert \ge 2h\big] &\le (2h)^d \int_0^{\sqrt d} \frac{\omega_d R^{d-1} \, dR}{R^d (1 + \ln(\sqrt d / R))^d} \\ &= (2h)^d \omega_d \int_0^\infty \frac{dv}{(1 + v)^d} = \frac{\omega_d (2h)^d}{d - 1} . \end{aligned} $$
This is finite since $d \ge 2$. By part 2 the other part is at most the sum over the two radii of $\omega_d \int_0^r \ln(r/R)^d R^{d-1} \, dR = \omega_d r^d \int_0^1 \ln(1/u)^d u^{d-1} \, du$, and $r \le 3h$. So the bound holds with $\alpha = d$ and $\beta = 0$. Let $Y$ be a modification of $X$. Almost surely $Y_q = X_q$ for all $q$ with rational coordinates, and $U$ is not one of them. As $q \to U$ along these points, $Y_q = \varphi(\lvert q - U \rvert) \to \infty$. So $Y$ is unbounded on the compact cube, and its path is not continuous.
:::

::: solution exr:bmc-chentsov1956
1. Fix $\gamma \in (0, \beta/\alpha)$, and let $L^n$ be the smallest Hölder constant of order $\gamma$ of $X^n$ on $[0, 1]$. The paths of $X^n$ are continuous, so @exr:bmc-holder-moments gives $\mathbb{E}[(L^n)^\alpha] \le AC$ for all $n$. By Markov's inequality there is an $R$ with $\mathbb{P}(L^n > R) \le \varepsilon/2$ for all $n$. The laws of $X^n_0$ converge weakly on $\mathbb{R}$, so they are tight, and we may take $R$ so large that $\mathbb{P}(\lvert X^n_0 \rvert > R) \le \varepsilon/2$ for all $n$. Let $F$ be the set of the $f$ with $\lvert f(0) \rvert \le R$ and $\lvert f(t) - f(s) \rvert \le R \lvert t - s \rvert^\gamma$ for all $s, t$. It is closed, bounded by $2R$ and equicontinuous. So it is compact by the theorem of Arzelà and Ascoli (@thm:asc-arzela-ascoli).
2. By part 1 the laws $P_n$ of $X^n$ are tight. So each subsequence has a further subsequence that converges weakly to some law $\nu$ (@thm:wconv-prokhorov). The evaluation at finitely many times is continuous on $C[0, 1]$. So by @thm:wconv-mapping $\nu$ has the finite-dimensional laws of $X$. They fix a law on the Borel sets of $C[0, 1]$, which the coordinates generate, by the proof of @prop:bmc-borel-cylinder. Hence $\nu$ is the law of $X$ for each such subsequence. If $\int f \, dP_n$ did not converge to $\int f \, d\nu$ for some bounded continuous $f$, some subsequence would stay away from the limit, a contradiction.
3. *Finite-dimensional laws.* Let $S_k = \zeta_1 + \cdots + \zeta_k$ and $0 \le t_1 < \cdots < t_l \le 1$. $X^n_t$ differs from $n^{-1/2} S_{\lfloor nt \rfloor}$ by at most $n^{-1/2} \lvert \zeta_{\lfloor nt \rfloor + 1} \rvert$, which tends to $0$ in probability. The increments of $S$ over disjoint blocks are independent. By the central limit theorem (@thm:chf-clt) those between $\lfloor n t_{i-1} \rfloor$ and $\lfloor n t_i \rfloor$, over $\sqrt n$, converge to $N(0, t_i - t_{i-1})$. So the finite-dimensional laws converge to those of $B$.
*Moments.* Note $\kappa \ge (\mathbb{E} \zeta_1^2)^2 = 1$. Expanding the power, $\mathbb{E}[S_k^4] = k \kappa + 3 k (k - 1) \le 3 \kappa k^2$. So for grid times $\mathbb{E} \lvert X^n_t - X^n_s \rvert^4 \le 3 \kappa (t - s)^2$. For $s, t$ in one cell $X^n_t - X^n_s = \sqrt n \, (t - s) \zeta_k$, with the fourth moment $n^2 (t - s)^4 \kappa \le \kappa (t - s)^2$. For general $s < t$ cut $[s, t]$ at the first and the last grid time in it, and use $(x + y + z)^4 \le 27 (x^4 + y^4 + z^4)$. This gives $\mathbb{E} \lvert X^n_t - X^n_s \rvert^4 \le 81 \kappa (t - s)^2$. So part 2 applies with $\alpha = 4$ and $\beta = 1$.
:::

::: solution exr:bmc-paley1933
1. Let $n$ be so large that $(m + 1)/n \le \delta$, and let $k = \lceil tn \rceil \le n$. The times $\frac kn, \ldots, \frac{k+m}{n}$ lie in $[t, t + \frac{m+1}{n}]$. For $i = 1, \ldots, m$, by the triangle inequality through $B_t$, $\lvert B_{(k+i)/n} - B_{(k+i-1)/n} \rvert \le 2L \big(\frac{m+1}{n}\big)^\gamma$. The first step starts at $\frac kn \in [0, 1]$.
2. Let $E_n$ be the event that such an index $k \in \{0, \ldots, n\}$ exists. For a fixed $k$ the $m$ steps are independent, and each has the law of $n^{-1/2} Z$. So the probability for one $k$ is
$$ \mathbb{P}\big(\lvert Z \rvert \le 2L (m+1)^\gamma \, n^{1/2 - \gamma}\big)^m \le \big(c \, n^{1/2 - \gamma}\big)^m , \qquad c = \tfrac{4}{\sqrt{2\pi}} L (m+1)^\gamma . $$
Hence $\mathbb{P}(E_n) \le (n + 1) \, c^m \, n^{-m(\gamma - 1/2)} \to 0$, since $m(\gamma - \frac12) > 1$.
3. Fix $L$ and $\delta$. A path as in part 1 lies in $E_n$ for all large $n$. The event that $E_n$ holds for all large $n$ has a probability of at most $\liminf_n \mathbb{P}(E_n) = 0$, so these paths lie in a null set. Take the union over $L = 1, 2, \ldots$, over $\delta = 1, \frac12, \frac13, \ldots$ and over rational $\gamma > \frac12$. A bound with the order $\gamma$ gives one with each smaller order for $\lvert s - t \rvert \le 1$, so all real $\gamma > \frac12$ are covered. For $t \in [j, j + 1]$ apply the result to the Brownian motion $B_{j + u} - B_j$. If $B$ has a derivative at $t$, then $\lvert B_s - B_t \rvert \le L \lvert s - t \rvert$ near $t$ for some $L$. This is the case $\gamma = 1$ with $m = 3$.
:::

::: solution exr:bmc-compute
1. For the path of seed $4$ from @alg:bmc-levy the program finds:

| $\gamma$ | $n = 4$ | $n = 8$ | $n = 12$ | $n = 16$ | $n = 20$ |
| --- | --- | --- | --- | --- | --- |
| $0.3$ | $1.719$ | $1.719$ | $1.719$ | $1.719$ | $1.719$ |
| $0.4$ | $1.988$ | $1.996$ | $1.996$ | $1.996$ | $1.996$ |
| $0.5$ | $2.623$ | $3.026$ | $4.006$ | $4.337$ | $5.362$ |
| $0.6$ | $3.461$ | $4.921$ | $8.587$ | $13.148$ | $21.448$ |
| $0.7$ | $4.567$ | $8.568$ | $19.702$ | $39.858$ | $85.791$ |

The seeds $5$ and $6$ give at $n = 20$ the values $1.554$, $2.050$, $4.984$, $19.936$, $79.743$ and $1.600$, $2.263$, $5.039$, $18.949$, $75.796$.

2. For $\gamma = 0.3$ and $0.4$ the maximum is reached at a coarse grid, with $n \le 8$, and later grids do not change it. For $\gamma \ge \frac12$ it grows. At $n = 20$ we have $\sqrt{40 \ln 2} \approx 5.27$, and the comparison values for $\gamma = 0.5$, $0.6$ and $0.7$ are $5.27$, $21.1$ and $84.2$. The simulated values are within $11$ percent of them. For $\gamma = \frac12$ the growth is of the order $\sqrt n$ and hard to see in such a table.
:::

::: solution exr:bmc-lean
The theorem of Mathlib asks for the covariance only for $s \le t$, where the minimum is $s$. The second statement is a lemma of the library. There `nndist s t` is the distance $\lvert s - t \rvert$ as an element of `ℝ≥0`, which is the type that `gaussianReal` needs for a variance.

```lean
import Mathlib.Probability.BrownianMotion.Basic
open MeasureTheory ProbabilityTheory
open scoped NNReal

variable {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω}

example (X : ℝ≥0 → Ω → ℝ) (hX : IsGaussianProcess X P)
    (hmean : ∀ t, ∫ ω, X t ω ∂P = 0) (hcov : ∀ s t, cov[X s, X t; P] = min s t) :
    IsPreBrownianReal X P := by
  refine hX.isPreBrownianReal_of_covariance hmean fun s t hst => ?_
  rw [hcov, min_eq_left (by exact_mod_cast hst)]

example (X : ℝ≥0 → Ω → ℝ) (hX : IsPreBrownianReal X P) (s t : ℝ≥0) :
    HasLaw (X s - X t) (gaussianReal 0 (nndist s t)) P :=
  hX.hasLaw_sub s t
```
:::
