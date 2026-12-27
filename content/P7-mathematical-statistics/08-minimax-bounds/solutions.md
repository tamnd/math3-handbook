---
title: Solutions
---

## Check yourself

::: answer chk:mnlb-opening
1. The mean $E \hat f_h$ is the density $\varphi_{1 + h^2}$ of the sum of a datum and an independent $N(0, h^2)$ variable. So the integral is $\frac{1}{\sqrt{2\pi (2 + h^2)}}$. It enters the error with the factor $-2$, and this is the third term.
2. By the factor $2^{1/r}$.
3. The variance has the order $\frac{1}{nh}$. For a larger $n$ it is small also for a smaller $h$, and then the bias is smaller.
:::

::: answer chk:mnlb-kernel
1. Yes for $\beta = 1$, since $\big\lvert \lvert x \rvert - \lvert y \rvert \big\rvert \le \lvert x - y \rvert$. No for $\beta = 2$, because the function has no derivative at $0$.
2. The rate is $n^{-1/2}$. The order $m = 1$ is enough, because $m \ge \beta$ holds.
3. The polynomial $q(u) = \frac{9 - 15 u^2}{8}$ has a degree below $3$. So $\int K^2 = \int q K = q(0) = \frac98$.
:::

::: answer chk:mnlb-regression
1. For $l = 0$ we have $U = 1$, so $w_i = K(u_i)/\sum_k K(u_k)$.
2. For $g(x) = a + bx$, by part 2 of @lem:mnlb-weights. For a smooth $g$ with $g''(x) \ne 0$ and a symmetric $K$ the bias at an inner point $x$ has the order $h^2$ and is not $0$ for small $h$ and large $nh$.
3. Then $B_x$ is a multiple of $U(u_i) U(u_i)^{\mathsf T}$ and has the rank $1$. For $l \ge 1$ its least eigenvalue is $0$, and many polynomials have the same least sum of squares. The condition $nh \ge c_0$ excludes this.
:::

::: answer chk:mnlb-two-points
1. The larger risk is at least $\frac{s^2}{2}$ for every $n$. No amount of data helps.
2. Because $f_1$ must be a probability density, and $\int f_0 = 1$ already.
3. In the notation of the example, $s = 1$. So $1 - d_{TV} = 2 \Phi(-1) = 0.3173$, and the bound is $\frac{1 \cdot \Phi(-1)}{100} = 0.0016$.
:::

::: answer chk:mnlb-fano
1. The right side is $- \frac{D(P_1 \Vert P_2) + D(P_2 \Vert P_1)}{4 \ln 2} \le 0$. So it says nothing. For two laws one needs @prop:umpt-error-sum.
2. It uses one bump. The integrated squared distance and the relative entropy of one observation both have the order $m^{-2\beta - 1}$. So $m^{2\beta + 1}$ has the order $n$, and the bound has only the order $\frac1n$.
3. Then some pairs differ in one bump only. The number $4 s^2$ in @lem:mnlb-reduction is the least squared distance, so it would be smaller by a factor of the order $m$.
:::

::: answer chk:mnlb-assouad
1. The mean of the two risks is at least $\frac{s^2}{2} (1 - d_{TV})$ for two points at a distance of at least $2s$. This is @eq:mnlb-le-cam.
2. There are $10 \cdot 2^9 = 5120$ edges.
3. In the first step. The word $\hat w$ is defined for each value of $T$, and $d(q(\hat w), q(w)) \le 2 d(T, q(w))$ needs only the triangle inequality.
:::

::: answer chk:mnlb-series
1. We have $(10^4)^{1/3} = 21.5$, so $N = 21$. And $r = 0.01^{4/3} = 0.00215$. The bounds are $0.0043$ and $0.00017$.
2. Those with $a_j \ge \frac1\mu$. For $a_j = j^\beta$ these are all $j \ge \mu^{-1/\beta}$.
3. It is safe, because $\Theta(2, 1)$ is a subset of $\Theta(1, 1)$. But its rate need not be good there. The best linear rule for $\Theta(1, 1)$ has a variance of the order $\varepsilon^{4/3}$ also for $\theta = 0$. The minimax rate for $\Theta(2, 1)$ is $\varepsilon^{8/5}$, which is smaller.
:::

::: answer chk:mnlb-adaptation
1. The theorem gives $2 \ln d + 1$. The proof gives $d \cdot \rho(0) \le 1$.
2. There are $d$ coordinates, and nearly all $\theta_j$ may be $0$. With $\rho(0) \le 1$ the bound would be $d$, the risk without any threshold.
3. The values are $-1.5$, $0$ and $0.5$.
:::

::: answer chk:mnlb-privacy
1. $\varepsilon = \ln \frac{0.75}{0.25} = \ln 3 = 1.099$.
2. The law of the answer is the same for all values $x$. So the answer has no information.
3. With $p = 0.7311$ we get $\hat\pi = \frac{0.4 - 0.2689}{0.4621} = 0.284$.
:::

::: answer chk:mnlb-computing
1. The estimate at $x_i$ contains the bump of $x_i$ itself, of the height $\frac{K(0)}{nh}$. So $\frac1n \sum_i \hat f_h(x_i)$ goes to infinity for $h \to 0$. A criterion with this sum would take the smallest bandwidth.
2. Yes. By @eq:mnlb-cv-mean its mean is the error minus $\int f^2$, and for a good $h$ this is negative.
3. The slope is $-\frac23$.
:::

## Exercises

::: solution exr:mnlb-histogram
Let $x$ lie in the cell $[a, a + h)$, and let $p = \int_a^{a+h} f$. The number of data in the cell is binomial, so $E \hat f(x) = \frac ph$ is the mean of $f$ over the cell. For $f \in \mathcal{P}(1, L)$ it differs from $f(x)$ by at most $Lh$. The variance is $\frac{p(1-p)}{n h^2} \le \frac{Fh}{n h^2} = \frac{F}{nh}$ with $F$ from @lem:mnlb-bounded. So the squared error is at most $L^2 h^2 + \frac{F}{nh}$. For $h = n^{-1/3}$ it has the order $n^{-2/3}$.

Let $x = a$ be the left end of a cell. Then the bias is
$$ \frac1h \int_0^h \big( f(x + t) - f(x) \big) \, dt = \frac1h \int_0^h \big( f'(x) t + o(t) \big) \, dt = \frac h2 f'(x) + o(h) . $$
So the histogram does not profit from more smoothness. For $\beta = 2$ the kernel estimates have the rate $n^{-4/5}$. If $x$ is the left end of a cell for each $n$, the histogram has at best the rate $n^{-2/3}$ there.
:::

::: solution exr:mnlb-two-normals
The odd moments are $0$ by symmetry, and all moments are finite. The integral is $a + b$, and the second moment is $a + b c^2$. So we need $a + b = 1$ and $a + b c^2 = 0$. This gives
$$ b = - \frac{1}{c^2 - 1} , \qquad a = \frac{c^2}{c^2 - 1} . $$
For $c^2 = 2$ the kernel is $2 \varphi_1 - \varphi_2$.
:::

::: solution exr:mnlb-uniform-kernel
We have $R = \int_{-1}^1 \frac14 \, du = \frac12$ and $\kappa = \int_{-1}^1 \frac12 u^2 \, du = \frac13$. So $S = \frac19 \cdot \frac{3}{8 \sqrt\pi \, \sigma^5} = \frac{1}{24 \sqrt\pi \, \sigma^5}$. Hence
$$ h = \Big( \frac{R}{S n} \Big)^{1/5} = (12 \sqrt\pi)^{1/5} \, \sigma n^{-1/5} = 1.843 \, \sigma n^{-1/5} . $$
:::

::: solution exr:mnlb-die
The chance of a true answer is $p = \frac56$. The ratio of the chances of an answer for two different truths is at most $\frac{5/6}{1/6} = 5$, so $\varepsilon = \ln 5 = 1.609$. The estimate @eq:mnlb-warner is $\hat\pi = \frac{0.4 - 1/6}{2/3} = 0.35$. By @ex:mnlb-private-survey the variance is larger than for open answers by the factor $\big( \frac{5 + 1}{5 - 1} \big)^2 = 2.25$. So one needs $2250$ such answers.
:::

::: solution exr:mnlb-uniform-end
The densities of the two samples are $1$ on $[0, 1]^n$ and $(1 + \delta)^{-n}$ on $[0, 1 + \delta]^n$. The integral of their minimum is $1 - d_{TV} = (1 + \delta)^{-n}$. So $d_{TV} = 1 - (1 + \delta)^{-n}$.

Take $\delta = \frac2n \le 2$. The two parameters differ by $2s = \delta$. By @thm:mnlb-le-cam and $\big( 1 + \frac2n \big)^n \le e^2$ the larger risk is at least
$$ \frac{\delta^2}{8} (1 + \delta)^{-n} \ge \frac{1}{2 n^2} \, e^{-2} \ge \frac{0.067}{n^2} . $$
The maximum $M$ of the data has this rate. For $\theta = 1$ its density is $n t^{n-1}$, so
$$ E (1 - M)^2 = 1 - \frac{2n}{n + 1} + \frac{n}{n + 2} = \frac{2}{(n + 1)(n + 2)} . $$
For other $\theta$ this is multiplied by $\theta^2 \le 9$. The rate is $n^{-2}$ and not $n^{-1}$, because the support of the law depends on $\theta$.
:::

::: solution exr:mnlb-derivative
*Lower bound.* Go through the proof of @thm:mnlb-point-lower with the bump $K(u) = u \, \eta(u)$. It is odd, so $\int K = 0$. It vanishes outside $[-1, 1]$, and $\lvert K \rvert \le 1$ and $K'(0) = \eta(0) = 1$. With $f_1$ from @eq:mnlb-bump the derivatives at $x_0$ differ by $2s = L_1 h^{\beta - 1}$. The class and @eq:mnlb-chi-bound do not change, so $h = (2Cn)^{-1/(2\beta + 1)}$ gives $d_{TV} \le \frac12$ again. The larger risk is at least $\frac{s^2}{4} = \frac{L_1^2}{16} h^{2\beta - 2}$, which has the order $n^{-2(\beta - 1)/(2\beta + 1)}$.

*Upper bound.* We have $\hat f_h'(x) = - \frac{1}{n h^2} \sum_i K' \big( \frac{X_i - x}{h} \big)$. Integration by parts gives
$$ E \hat f_h'(x) = - \frac1h \int K'(u) f(x + hu) \, du = \int K(u) f'(x + hu) \, du . $$
The function $f'$ is in $\Sigma(\beta - 1, L)$. As in @thm:mnlb-kernel-upper the bias is at most $\frac{L}{(l-1)!} h^{\beta - 1} \int \lvert u \rvert^{\beta - 1} \lvert K \rvert$ in absolute value. The variance is at most $\frac{1}{n h^4} E K' \big( \frac{X_1 - x}{h} \big)^2 \le \frac{F}{n h^3} \int (K')^2$. For $h = n^{-1/(2\beta + 1)}$ both $h^{2\beta - 2}$ and $\frac{1}{n h^3}$ are equal to $n^{-2(\beta - 1)/(2\beta + 1)}$.
:::

::: solution exr:mnlb-many-dimensions
*Upper bound.* Let $K \ge 0$ be a bounded density on $\mathbb{R}^d$ that vanishes outside the unit ball. Take the estimate $\frac{1}{n h^d} \sum_i K \big( \frac{X_i - x}{h} \big)$. Its mean is $\int K(u) f(x + hu) \, du$, so the bias is at most $L h^\beta \int \lvert u \rvert^\beta K(u) \, du$. For $h = 1$ this also gives a bound $F = \sup K + L$ for all densities of the class, as in @lem:mnlb-bounded. The variance is at most $\frac{F}{n h^d} \int K^2$. For $h = n^{-1/(2\beta + d)}$ both terms have the order $n^{-2\beta/(2\beta + d)}$.

*Lower bound.* Take for $f_0$ the normal density with the mean $x_0$ and the covariance matrix $\tau^2 \mathbf{1}_d$. For a large $\tau$ it satisfies the condition with $\frac L2$. Take the bump $K(u) = \eta(\lvert u \rvert) - \eta(\lvert u - 2 e_1 \rvert)$ with the first unit vector $e_1$. Its integral is $0$, and $K(0) = 1$. In @eq:mnlb-chi-bound the volume of the bump is now $h^d$ and not $h$. So the relative entropy of the samples is at most $n C h^{2\beta + d}$. With $h = (2Cn)^{-1/(2\beta + d)}$ the bound $\frac{L_1^2}{16} h^{2\beta}$ has the order $n^{-2\beta/(2\beta + d)}$.

For $\beta = 1$ and $d = 10$ the exponent is $\frac{2}{12} = \frac16$. Half the error costs $2^6 = 64$ times the data.
:::

::: solution exr:mnlb-fano-normal
Let $W$ be a set of words from @lem:mnlb-varshamov-gilbert with $m = d$, and let $\theta_w = \delta w$ for $w \in W$. The squared distance of two of these points is at least $\frac{\delta^2 d}{8}$. We call this $(2s)^2$. The relative entropy of two samples is $\frac n2 \lvert \theta_w - \theta_{w'} \rvert^2 \le \frac{n \delta^2 d}{2}$. Since $\ln M \ge \frac d8 \ln 2$, the mean error in @lem:mnlb-fano is at least
$$ 1 - \frac{4 n \delta^2}{\ln 2} - \frac8d . $$
Take $\delta^2 = \frac{\ln 2}{16 n}$. For $d \ge 32$ the mean error is at least $1 - \frac14 - \frac14 = \frac12$. By @lem:mnlb-reduction some risk is at least $\frac{s^2}{2} = \frac{\delta^2 d}{64} = \frac{\ln 2}{1024} \cdot \frac dn$. The number is $c = \frac{\ln 2}{1024} \approx 0.00068$.
:::

::: solution exr:mnlb-assouad-normal
Take the $2^d$ points $\theta$ with the coordinates $\pm \delta$. Their squared distance is $4 \delta^2$ times the number of different signs, so @eq:mnlb-cube-distance holds with $s = \delta$. The means of two neighbours differ by $2\delta$ in one coordinate. Its sample mean is sufficient, so $1 - d_{TV} = 2 \Phi(-\sqrt n \, \delta)$. With $v = \sqrt n \, \delta$ the bound of @thm:mnlb-assouad is
$$ \frac d2 \, \delta^2 \cdot 2 \Phi(-v) = \frac dn \, v^2 \Phi(-v) . $$
By @ex:mnlb-normal-mean the largest value is $0.1657 \, \frac dn$. The true minimax risk is $\frac dn$, so the loss is a factor of $6$ for every $d$. Fano's bound from the last exercise loses a factor of about $1500$.
:::

::: solution exr:mnlb-finite-variance
Take the laws $N(t, \sigma^2)$ and $N(-t, \sigma^2)$ for one observation, and let $\psi$ be the test of @lem:mnlb-reduction for the points $q = \pm t$ with $s = t$. By this lemma each error of $\psi$ is at most the chance that $\lvert T - \mu \rvert \ge t$, so it is at most $\delta$. The relative entropy of the samples is $n \frac{(2t)^2}{2 \sigma^2} = \frac{2 n t^2}{\sigma^2}$. By @prop:umpt-error-sum and part 3 of @prop:umpt-affinity-bounds
$$ 2 \delta \ge 1 - d_{TV} \ge \tfrac12 \exp \Big( - \frac{2 n t^2}{\sigma^2} \Big) . $$
Solve this for $t$: we get $t \ge \sigma \sqrt{\ln (\frac{1}{4\delta})/(2n)}$.

The median of means has an error of at most about $5.7 \, \sigma \sqrt{\ln(\frac1\delta)/n}$ with a chance of $1 - \delta$. For small $\delta$ this has the same order as the lower bound, and only the constant is larger. So no estimator has a better order for all laws with a finite variance.
:::

::: solution exr:mnlb-square-integral
Let $B = \sup f$, $\Psi = \Psi(f)$ and $g = f - \Psi$. Then $E g(X) = \int f^2 - \Psi = 0$ and $\lvert g \rvert \le B$. For $\lvert t \rvert \le \frac1B$ the function $f_t = f (1 + t g)$ is a density. Since $\int f^2 g = E \big( g(X) f(X) \big) = \operatorname{Var} f(X) = V$, we have
$$ \Psi(f_t) = \int f^2 (1 + tg)^2 = \Psi + 2 t V + t^2 \int f^2 g^2 \ge \Psi + 2 t V . $$
By the first step of @eq:mnlb-chi-bound the relative entropy is at most
$$ D(f_t \Vert f) \le \ln \int \frac{f_t^2}{f} = \ln (1 + t^2 V) \le t^2 V . $$
Take $t = \frac{1}{\sqrt{2 n V}}$, which is at most $\frac1B$ for $n \ge \frac{B^2}{2V}$. Then the relative entropy of the samples is at most $\frac12$, and $d_{TV} \le \frac12$. By @thm:mnlb-le-cam with $s = tV$ the larger risk for $f$ and $f_t$ is at least $\frac{t^2 V^2}{4} = \frac{V}{8n}$.

We have $V = 0$ if and only if $f(X)$ is almost surely constant, that is, $f$ is constant on the set $\{f > 0\}$ up to a set of length $0$. An example is the uniform density. Then $g = 0$ on this set, and $f_t = f$. For the uniform density $\Psi$ has its least value $1$, so a small change of the density by the order $t$ changes $\Psi$ only by the order $t^2$.
:::

::: solution exr:mnlb-hard-threshold
Let $h(y) = y$ for $\lvert y \rvert > \lambda$ and $h(y) = 0$ otherwise. We look at one coordinate $y = \theta + \xi$ and its risk $\rho(\theta)$, and let $\theta \ge 0$.

*Let $\theta \ge 1$.* If $y$ is kept, the error is $\lvert \xi \rvert$. If not, it is $\theta \le \lvert y \rvert + \lvert \xi \rvert \le \lambda + \lvert \xi \rvert$. So $\rho(\theta) \le E (\lambda + \lvert \xi \rvert)^2 \le 2 \lambda^2 + 2$.

*Let $\theta \le 1$.* Then $\rho(\theta) \le \theta^2 + q(\theta)$ with
$$ q(\theta) = E \, \xi^2 \mathbf{1}_{\lvert \theta + \xi \rvert > \lambda} = \int_{\lambda - \theta}^\infty x^2 \varphi(x) \, dx + \int_{\lambda + \theta}^\infty x^2 \varphi(x) \, dx . $$
Let $\psi(x) = x^2 \varphi(x)$. Then $q'(\theta) = \psi(\lambda - \theta) - \psi(\lambda + \theta)$ and $q''(\theta) = - \psi'(\lambda - \theta) - \psi'(\lambda + \theta)$. Here $\psi'(x) = 2x \varphi(x) - x^3 \varphi(x)$. For $x \ge 0$ the first part lies in $[0, 0.484]$ and the second one in $[0, 0.463]$, with the maxima at $x = 1$ and $x = \sqrt3$. So $\lvert \psi' \rvert \le \frac12$, also for $x < 0$, and $\lvert q'' \rvert \le 1$. Since $q'(0) = 0$, we get $q(\theta) \le q(0) + \frac{\theta^2}{2}$.

Integration by parts gives $q(0) = 2 \big( \lambda \varphi(\lambda) + \Phi(-\lambda) \big)$. We have $e^{-\lambda^2/2} = \frac1d$, so $\varphi(\lambda) = \frac{1}{\sqrt{2\pi} \, d}$. And $\Phi(-\lambda) \le \frac12 e^{-\lambda^2/2} = \frac{1}{2d}$, as in the proof of @thm:mnlb-oracle. So $q(0) \le \frac{\lambda + 1}{d}$, and
$$ \rho(\theta) \le \tfrac32 \theta^2 + \frac{\lambda + 1}{d} \le (2 \lambda^2 + 2) \Big( \theta^2 + \frac1d \Big) . $$

In both cases $\rho(\theta) \le (4 \ln d + 2) \big( \frac1d + \min(\theta^2, 1) \big)$. The sum over the $d$ coordinates is the claim.
:::

::: solution exr:mnlb-unbiased-risk
Let $\rho_N = \sum_{j > N} \theta_j^2$, $W_N = \sum_{j \le N} (\xi_j^2 - 1)$ and $S_N = \sum_{j \le N} \theta_j \xi_j$.

*Part 1.* Put $y_j^2 = \theta_j^2 + 2 \varepsilon \theta_j \xi_j + \varepsilon^2 \xi_j^2$ into $C_N$. This gives
$$ C_N + \sum_j \theta_j^2 = R_N - \varepsilon^2 W_N - 2 \varepsilon S_N . $$
The means of $W_N$ and $S_N$ are $0$.

*Part 2.* For $0 \le v \le \frac14$ we have $\ln E e^{v (\xi^2 - 1)} = - v - \frac12 \ln(1 - 2v) = \sum_{k \ge 2} \frac{(2v)^k}{2k} \le \frac{v^2}{1 - 2v} \le 2 v^2$. By Markov's inequality for $e^{v W_N}$ with $v = \frac a4$ the chance is at most
$$ \exp \Big( 2 N \frac{a^2}{16} - \frac a4 (aN + t) \Big) = e^{-a^2 N/8 - at/4} . $$

*Part 3.* The loss of the projection on the first $N$ coefficients is $L_N = R_N + \varepsilon^2 W_N$. Let $N_0$ be a number with the least $R_N$ for $N \le m$. From $C_{\hat N} \le C_{N_0}$ we get
$$ R_{\hat N} \le R_{N_0} + \varepsilon^2 (W_{\hat N} - W_{N_0}) + 2 \varepsilon (S_{\hat N} - S_{N_0}) . $$
We bound the two random parts at the unknown place $\hat N$. Let $0 < a < \frac12$.

First let $Z_1 = \max_N (W_N - aN)_+$. By part 2 and $\sum_{N \ge 1} e^{-a^2 N/8} \le \frac{8}{a^2}$
$$ E Z_1 = \int_0^\infty P(Z_1 \ge t) \, dt \le \frac{8}{a^2} \int_0^\infty e^{-at/4} \, dt = \frac{32}{a^3} . $$
And $\varepsilon^2 W_{\hat N} \le a \varepsilon^2 \hat N + \varepsilon^2 Z_1 \le a R_{\hat N} + \varepsilon^2 Z_1$.

Second let $M_N = R_N + R_{N_0}$ and $Z_2 = \max_N \big( 2 \varepsilon (S_N - S_{N_0}) - a M_N \big)_+$. For fixed $N$ the variable $2 \varepsilon (S_N - S_{N_0})$ is normal with the mean $0$ and the variance $4 \varepsilon^2 \lvert \rho_N - \rho_{N_0} \rvert \le 4 \varepsilon^2 \rho$, where $\rho = \rho_N + \rho_{N_0}$. Since $M_N \ge \rho + N \varepsilon^2$, we have $M_N^2 \ge 2 \rho N \varepsilon^2$ and $M_N \ge \rho$. So for $t > 0$
$$ P \big( 2 \varepsilon (S_N - S_{N_0}) \ge a M_N + t \big) \le \exp \Big( - \frac{(a M_N + t)^2}{8 \varepsilon^2 \rho} \Big) \le e^{-a^2 N/4 - at/(4 \varepsilon^2)} . $$
For $\rho = 0$ the chance is $0$. The sum of $e^{-a^2 N/4}$ over $N \ge 0$ is at most $1 + \frac{4}{a^2} \le \frac{5}{a^2}$. Hence $E Z_2 \le \frac{5}{a^2} \cdot \frac{4 \varepsilon^2}{a} = \frac{20 \varepsilon^2}{a^3}$.

Take the mean in the first inequality of this part. Since $E W_{N_0} = 0$,
$$ E R_{\hat N} \le R_{N_0} + a E R_{\hat N} + \frac{32 \varepsilon^2}{a^3} + a E R_{\hat N} + a R_{N_0} + \frac{20 \varepsilon^2}{a^3} . $$
So $(1 - 2a) E R_{\hat N} \le (1 + a) R_{N_0} + 52 \varepsilon^2/a^3$. The risk is
$$ E L_{\hat N} = E R_{\hat N} + \varepsilon^2 E W_{\hat N} \le (1 + a) E R_{\hat N} + \frac{32 \varepsilon^2}{a^3} . $$
For $a = \frac18$ the factor of $R_{N_0}$ is $\frac{(9/8)^2}{3/4} = 1.6875 \le 2$. The factor of $\varepsilon^2$ is $512 \, (1.5 \cdot 52 + 32) = 56320$. The proof does not try to make it small.

*Ellipsoids.* Let $m$ be the least integer with $m \ge \varepsilon^{-2}$, and let $\beta$ and $Q$ be fixed. For small $\varepsilon$ the $N$ of @thm:mnlb-projection is at most $m$, and $\varepsilon^2 \le r$. So the worst risk over $\Theta(\beta, Q)$ is at most $4 r + C \varepsilon^2 \le (4 + C) r$. The rule uses neither $\beta$ nor $Q$. So it is an adaptive estimator for the family of all these ellipsoids, without a logarithm.
:::

::: solution exr:mnlb-pinsker
*Part 1.* Let $T = \mu^{-1/\beta}$, so $\frac1\mu = T^\beta$. Then @eq:mnlb-mu reads $\varepsilon^2 \sum_{j < T} j^\beta (T^\beta - j^\beta) = Q$. For $\varepsilon \to 0$ we have $T \to \infty$, and sums divided by $T$ go to integrals. So the left side is
$$ (1 + o(1)) \, \varepsilon^2 T^{2\beta + 1} \int_0^1 x^\beta (1 - x^\beta) \, dx = (1 + o(1)) \, \varepsilon^2 T^{2\beta + 1} \frac{\beta}{(\beta + 1)(2\beta + 1)} . $$
Hence $T = (1 + o(1)) \big( \frac{Q}{\varepsilon^2} \cdot \frac{(\beta + 1)(2\beta + 1)}{\beta} \big)^{1/(2\beta + 1)}$. The risk is
$$ \varepsilon^2 \sum_{j < T} \Big( 1 - \frac{j^\beta}{T^\beta} \Big) = (1 + o(1)) \, \varepsilon^2 T \int_0^1 (1 - x^\beta) \, dx = (1 + o(1)) \, \varepsilon^2 T \frac{\beta}{\beta + 1} . $$
Put $T$ into this. We have $\varepsilon^2 (Q/\varepsilon^2)^{1/(2\beta + 1)} = r$. The other factors are $\big( \frac{\beta}{\beta + 1} \big)^{1 - 1/(2\beta + 1)} (2\beta + 1)^{1/(2\beta + 1)} = P_\beta$.

*Part 2.* The risk for $N$ coefficients is $N \varepsilon^2 + \sum_{j > N} \theta_j^2$. Its largest value over the ellipsoid is $N \varepsilon^2 + Q (N + 1)^{-2}$, with all the weight in $\theta_{N+1}$. For $N = (c + o(1)) (Q/\varepsilon^2)^{1/3}$ this is $(c + c^{-2} + o(1)) \, r$. The least value of $c + c^{-2}$ is at $c = 2^{1/3}$, and it is $2^{1/3} + 2^{-2/3} = 3 \cdot 2^{-2/3}$. An $N$ of another order gives a larger risk.

*Part 3.* For a whole number $t$ we have $\sum_{j < t} j (t - j) = \frac{t (t^2 - 1)}{6}$. So @eq:mnlb-mu with $Q = 1$ says $\varepsilon^2 = \frac{6}{t (t^2 - 1)}$. The risk is $\varepsilon^2 \sum_{j < t} \big( 1 - \frac jt \big) = \varepsilon^2 \frac{t - 1}{2}$. For $t = 40$ this gives $\varepsilon = \sqrt{\frac{6}{40 \cdot 1599}} = 0.00969$. With $r = \varepsilon^{4/3}$ the risk is $0.8860 \, r$. The limit is $0.9086 \, r$, so the difference is $2.5$ percent.
:::

::: solution exr:mnlb-jump
We have $E \hat f_h(x) = \frac{1}{2h} \int_{x - h}^{x + h} f$. For $h \le x \le 1 - h$ this is $1$. For $-h \le x \le h$ it is $\frac{x + h}{2h}$, and the right end is symmetric.

*Bias.* On $[-h, 0]$ the squared bias is $\big( \frac{x + h}{2h} \big)^2$ with the integral $\frac{h}{12}$. On $[0, h]$ it is $\big( \frac{h - x}{2h} \big)^2$, again with the integral $\frac{h}{12}$. Both ends together give $\frac h3$.

*Variance.* The square of the kernel $\frac1h K \big( \frac{\cdot}{h} \big)$ is $\frac{1}{2h}$ times the kernel. So the variance of $\hat f_h(x)$ is $\frac1n \big( \frac{1}{2h} E \hat f_h(x) - (E \hat f_h(x))^2 \big)$. The integral of $E \hat f_h$ is $1$. The integral of its square is $1 - 2h + 2 \int_{-h}^h \big( \frac{x + h}{2h} \big)^2 dx = 1 - 2h + \frac{4h}{3} = 1 - \frac{2h}{3}$. The sum of both parts is the formula.

The derivative in $h$ is $\frac13 + \frac{2}{3n} - \frac{1}{2 n h^2}$. So the least error is at $h = \sqrt{\frac{3}{2n + 4}}$. The function `TestJump` in `examples/P7/rates/` computes the table:

| $n$ | Least error | Slope from the line before |
| --- | --- | --- |
| $10^2$ | $0.0725$ | |
| $10^3$ | $0.0248$ | $-0.465$ |
| $10^4$ | $0.00807$ | $-0.489$ |
| $10^5$ | $0.00257$ | $-0.496$ |
| $10^6$ | $0.000815$ | $-0.499$ |

For large $n$ the main terms are $\frac h3 + \frac{1}{2nh}$, with the least value $\sqrt{\frac{2}{3n}}$. So the limit of the slope is $-\frac12$. The uniform density has jumps at $0$ and $1$ and lies in no class $\Sigma(\beta, L)$ on $\mathbb{R}$. On a length of the order $h$ around each jump the bias has the order $1$. So the integrated squared bias has the order $h$ and not $h^4$, and the slope $-\frac45$ needs more smoothness.
:::

::: solution exr:mnlb-lean
For each $x$ the two terms on the right are at least $\min(p_0, p_1)$ times the squares, and $2 (T - a)^2 + 2 (T - b)^2 = (b - a)^2 + (2T - a - b)^2$.

```lean
example {X : Type*} [Fintype X] (p₀ p₁ T : X → ℝ) (a b : ℝ)
    (h₀ : ∀ x, 0 ≤ p₀ x) (h₁ : ∀ x, 0 ≤ p₁ x) :
    (b - a) ^ 2 / 2 * ∑ x, min (p₀ x) (p₁ x) ≤
      ∑ x, p₀ x * (T x - a) ^ 2 + ∑ x, p₁ x * (T x - b) ^ 2 := by
  rw [Finset.mul_sum, ← Finset.sum_add_distrib]
  apply Finset.sum_le_sum
  intro x _
  have hm : 0 ≤ min (p₀ x) (p₁ x) := le_min (h₀ x) (h₁ x)
  have h1 := mul_le_mul_of_nonneg_right (min_le_left (p₀ x) (p₁ x)) (sq_nonneg (T x - a))
  have h2 := mul_le_mul_of_nonneg_right (min_le_right (p₀ x) (p₁ x)) (sq_nonneg (T x - b))
  have h3 := mul_nonneg hm (sq_nonneg (2 * T x - a - b))
  nlinarith
```
:::
