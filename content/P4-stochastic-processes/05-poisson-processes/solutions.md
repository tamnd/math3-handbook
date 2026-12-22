---
title: Solutions
---

## Check yourself

::: answer chk:ppp-opening
1. Let $U_i = \mathbf{1}\{X_i \in A\}$ and $V_i = \mathbf{1}\{X_i \in B\}$. For $i \ne j$, $U_i$ and $V_j$ are independent. For $i = j$, $U_i V_i = 0$, so $\operatorname{Cov}(U_i, V_i) = -pq$. The covariance of the sums is $-npq$.
2. The mean is $m = 1.2694$. The probability is $1 - e^{-m}(1 + m) = 1 - 0.2810 \cdot 2.2694 = 0.362$.
3. One square kilometre holds four squares, so the mean is $4 \cdot 0.9323 = 3.73$.
:::

::: answer chk:ppp-point-processes
1. $L_N(t \mathbf{1}_A) = \mathbb{E}[e^{-t N(A)}]$. As $t \to \infty$, $e^{-tN(A)}$ tends to $\mathbf{1}\{N(A) = 0\}$ and is at most $1$. Dominated convergence gives the claim.
2. The points are independent, so $L_N(f) = \prod_{i=1}^{n} \mathbb{E}[e^{-f(X_i)}] = \big(\int e^{-f} \, d\mu\big)^n$.
3. For a Borel set $A$, $\Lambda(A) = \sum_n \mathbb{P}(U + n \in A) = \sum_n \int_n^{n+1} \mathbf{1}_A(x) \, dx$, the Lebesgue measure of $A$. The two counts are both $\mathbf{1}\{U < \frac12\}$, so they are equal and not independent.
:::

::: answer chk:ppp-poisson
1. The two sets are disjoint: the square starts at $x = 2$. The means are $2\pi$ and $2$, so the probability is $e^{-2\pi} \cdot 2 e^{-2} = 0.00051$.
2. By @prop:ppp-conditional the three points are independent and uniform on the square, so the probability is $(\frac12)^3 = \frac18$.
3. All points lie at $0$, and their number has the law $\operatorname{Poisson}(3)$. Part 3 fails, since $\Lambda(\{0\}) = 3 > 0$. The points coincide when there are at least two.
:::

::: answer chk:ppp-mapping
1. The ball of radius $r$ has the mass $\frac43 \pi \lambda r^3$, so the density is $4 \pi \lambda r^2$.
2. The kept points have the intensity $e^{-x} \, dx$, with the total mass $1$. So the number has the law $\operatorname{Poisson}(1)$.
3. Yes. The image measure gives each integer the mass $\lambda$ and is σ-finite, so @thm:ppp-mapping applies. It has atoms, and the points are not distinct: an integer holds a $\operatorname{Poisson}(\lambda)$ number of points.
:::

::: answer chk:ppp-campbell
1. The pairs $(X_i, Y_i)$ form a Poisson point process with the intensity $\lambda \, dx \otimes \nu$. With $f(x, y) = y h(t - x)$ the mean is $\lambda \int y \, \nu(dy) \int h$ and the variance is $\lambda \int y^2 \, \nu(dy) \int h^2$, when these integrals converge absolutely.
2. For $a > 0$ and $x \ge 1$ we have $x^{-a} \le 1$, so $\min(x^{-a}, 1) = x^{-a}$, and $\int_1^\infty x^{-a} \, dx$ is finite exactly for $a > 1$. For $a > 1$ the sum is finite almost surely with the mean $1/(a - 1)$. For $a \le 1$ it is infinite almost surely, by part 3.
3. No. The sum has $n$ independent terms, so its variance is $n \big(\int f^2 \, d\mu - (\int f \, d\mu)^2\big)$. With $\Lambda = n\mu$, part 2 would give $n \int f^2 \, d\mu$.
:::

::: answer chk:ppp-nonhomogeneous
1. $m(t) = 3t^2$, so $m(\frac12) = \frac34$ and the probability is $e^{-3/4} = 0.472$. Given one customer, the arrival time has the density $\lambda(t)/m(1) = 2t$ on $[0, 1]$.
2. Let $Y_1 < Y_2 < \cdots$ be the sums of independent $\operatorname{Exp}(1)$ gaps. Take $T_i = \sqrt{Y_i / 3}$, the solution of $m(T_i) = Y_i$, as long as $T_i \le 1$.
3. For $c$ before the first disaster $x_1$ we have $n_1 = 0$, and the first term of @eq:ppp-profile is $0$. To count the first disaster before the change, $c$ must be at least $x_1$, and $x_1 - a = 0.20$ years is not small, since the first disaster was in the middle of March $1851$.
:::

::: answer chk:ppp-levy
1. The product of the functions of part 2 of @prop:ppp-compound is
$$ \exp\big(t(\lambda_1 \varphi_1(u) + \lambda_2 \varphi_2(u) - \lambda_1 - \lambda_2)\big) = \exp\big(t \lambda (\varphi(u) - 1)\big) , $$
with $\lambda = \lambda_1 + \lambda_2$ and $\varphi = (\lambda_1 \varphi_1 + \lambda_2 \varphi_2)/\lambda$. So the rate is $\lambda$, and the jump law is the mixture $(\lambda_1 \rho_1 + \lambda_2 \rho_2)/\lambda$.
2. $\mathbb{E}[e^{iuX_t}] = e^{3iut} e^{-4u^2 t/2}$, so the triple is $(3, 4, 0)$.
3. It is $1$. For $c < \lambda\mu$, $S_n/n \to \mu - c/\lambda > 0$ almost surely, so $S_n \to \infty$ and passes $u$. For $c = \lambda\mu$ and exponential claims, compare with a premium rate $c' > c$: the surplus with $c'$ is larger, so the ruin probability with $c$ is at least $\frac{\lambda\mu}{c'} e^{-R'u}$ with $R' = \frac1\mu - \frac{\lambda}{c'}$. As $c' \downarrow c$ this tends to $1$.
:::

::: answer chk:ppp-link-p2
1. No parameter is estimated, so there are $6 - 1 = 5$.
2. The mean of $\chi^2(29)$ is $29$, and a value of $5$ or less has a probability far below $0.001$. The yearly counts would be too regular for independent points. The usual test, which rejects for large values, does not see this.
3. Each year has the same mean, and the counts of different years are still independent Poisson variables. So the counts of the years have the same law as for a constant rate.
:::

::: solution exr:ppp-clarke-three
A square has $3$ hits with the probability $p = e^{-0.9323} \, 0.9323^3 / 6 = 0.05316$. The expected number is $576p = 30.62$. The number is $\operatorname{Bin}(576, p)$, so its standard deviation is $\sqrt{576 \, p(1 - p)} = 5.38$. The observed number is $4.38/5.38 = 0.81$ standard deviations above the mean.
:::

::: solution exr:ppp-quake-month
The mean for a month is $15.2/12 = 1.267$, so the probability is $e^{-1.267} = 0.282$. For $90$ days the mean is $15.2 \cdot 90/365.25 = 3.745$, and the probability is $e^{-3.745} = 0.0236$. The gaps are exponential with the mean $365.25/15.2 = 24.0$ days.
:::

::: solution exr:ppp-sum
The sum starts at $0$, and its paths are increasing and continuous from the right. For $t_0 < t_1 < \cdots < t_k$ the $2k$ increments of the two processes are independent, so the sums of the pairs are independent. The sum over $(s, t]$ has the law $\operatorname{Poisson}((\lambda + \lambda')(t - s))$ by @lem:ppp-poisson-sum. This is the definition with the rate $\lambda + \lambda'$. For $0 \le k \le n$,
$$ \mathbb{P}(N_1 = k \mid N_1 + N'_1 = n) = \frac{e^{-\lambda} \lambda^k / k! \cdot e^{-\lambda'} \lambda'^{\,n-k} / (n - k)!}{e^{-\lambda - \lambda'} (\lambda + \lambda')^n / n!} = \binom{n}{k} \Big(\frac{\lambda}{\lambda + \lambda'}\Big)^k \Big(\frac{\lambda'}{\lambda + \lambda'}\Big)^{n-k} . $$
So the law is $\operatorname{Bin}(n, \lambda/(\lambda + \lambda'))$.
:::

::: solution exr:ppp-conditional
1. Given $\kappa$, each point gives the factor $1 - x$ with the probability $p$ and $1 - y$ with the probability $q$, independently. The mean of one factor is $1 - px - qy$. So the conditional mean of the product is $(1 - px - qy)^\kappa$.
2. With $y = 0$ and with $x = 0$, part 1 gives $\mathbb{E}[(1-x)^{N(A)}] = H(px)$ and $\mathbb{E}[(1-y)^{N(A^c)}] = H(qy)$. By independence $H(px + qy) = H(px) H(qy)$ for $x, y \in [0, 1]$. Put $u = px$ and $v = qy$.

   $H$ is decreasing and positive on $[0, 1)$, and continuous on $[0, 1]$ with $H(0) = 1$, since $\kappa$ is finite. Let $s = \min(p, q)$. For $u, v \in [0, s]$ we have $H(u + v) = H(u)H(v)$. So $H(jx) = H(x)^j$ for $jx \le s$, and $H(rs) = H(s)^r$ for rational $r \in [0, 1]$, first for $r = 1/n$ and then for $r = j/n$. By continuity $H(u) = e^{-cu}$ on $[0, s]$ with $c = -\ln H(s)/s \ge 0$. The equation with $v \le s$ extends this step by step: if $H(u) = e^{-cu}$ on $[0, w]$ and $x \in [w, w + s]$ with $x \le 1$, write $x = u + v$ with $u \le p$, $v \le q$ and $u, v \le w$. This is possible while $x \le \min(p, w) + \min(q, w)$. At $w = s$ the right side is $2s$. If $s < w$, it is $w + s$ when $w \le \max(p, q)$, and $1$ after that. So $H(x) = e^{-cx}$ on $[0, 1]$.

   Hence $\mathbb{E}[z^\kappa] = H(1 - z) = e^{-c(1 - z)} = \sum_k e^{-c} \frac{c^k}{k!} z^k$ for $z \in [0, 1]$. The coefficients of a power series are unique, so $\kappa \sim \operatorname{Poisson}(c)$.
:::

::: solution exr:ppp-thinning
Let first $0 < m = \Lambda(S) < \infty$ and $\mu = \Lambda/m$. The process has $\kappa \sim \operatorname{Poisson}(m)$ points $X_i$, independent with the law $\mu$ and independent of $\kappa$. Given the points, the coins are independent, and $\mathbb{P}(\varepsilon_i = 1 \mid X_i) = p(X_i)$. So the pairs $(X_i, \varepsilon_i)$ are independent, they do not depend on $\kappa$, and
$$ \mathbb{P}(X_i \in A, \varepsilon_i = 1) = \int_A p \, d\mu = \frac{\Lambda_1(A)}{m} , \qquad \mathbb{P}(X_i \in A, \varepsilon_i = 0) = \frac{\Lambda_0(A)}{m} . $$
A $\operatorname{Poisson}(m)$ number of independent points with one law $\hat\mu$ on $S \times \{0, 1\}$ is a Poisson point process with the intensity $m \hat\mu$, by Step 1 of @thm:ppp-existence. Here $m\hat\mu$ is $\Lambda_1$ on $S \times \{1\}$ and $\Lambda_0$ on $S \times \{0\}$. The kept points are its points in $S \times \{1\}$, and the others those in $S \times \{0\}$. By part 1 of @prop:ppp-restriction the two processes are independent and Poisson, with the intensities $\Lambda_1$ and $\Lambda_0$.

For a σ-finite $\Lambda$ the process is a sum of independent processes on pieces $B_1, B_2, \ldots$ of finite mass. The first part gives independent pairs of processes for the pieces. All these processes together are independent. Part 2 of @prop:ppp-restriction, used for the kept points and for the others, gives the intensities $\sum_j \Lambda_1(\cdot \cap B_j) = \Lambda_1$ and $\Lambda_0$. The two sums use disjoint groups of independent processes, so they are independent.
:::

::: solution exr:ppp-polar
1. The map $x \mapsto (\lvert x \rvert, \text{angle of } x)$ sends Lebesgue measure without the origin to $r \, dr \, d\theta$ on $(0, \infty) \times [0, 2\pi)$, by polar coordinates. By @thm:ppp-mapping the pairs $(R_i, \Theta_i)$ form a Poisson point process with the intensity
$$ \lambda r \, dr \, d\theta = (2\pi\lambda r \, dr) \otimes \frac{d\theta}{2\pi} . $$
This is also the intensity of a Poisson process of distances with the intensity $2\pi\lambda r \, dr$ and independent uniform marks, by @thm:ppp-marking. By part 2 of @thm:ppp-existence the two processes have the same law.
2. The values $\lambda\pi R_k^2$ are the arrival times of a Poisson process of rate $1$ (@ex:ppp-distances). So add independent $\operatorname{Exp}(1)$ gaps to get $Y_1 < Y_2 < \cdots$. Put $R_k = \sqrt{Y_k/(\lambda\pi)}$, give each point an independent uniform angle, and stop when $R_k$ passes the radius of the disc.
3. $\mathbb{P}(R > r) = e^{-ar^3}$ with $a = \frac43\pi\lambda$. The mean is
$$ \int_0^\infty e^{-ar^3} \, dr = \frac{1}{3} a^{-1/3} \int_0^\infty s^{-2/3} e^{-s} \, ds = \frac13 \Gamma\big(\tfrac13\big) a^{-1/3} = \Gamma\big(\tfrac43\big) \Big(\frac{3}{4\pi\lambda}\Big)^{1/3} \approx 0.554 \, \lambda^{-1/3} . $$
:::

::: solution exr:ppp-time-change
The function $m$ is continuous and increasing, with $m(0) = 0$. For $0 < y < m(\infty)$ the set $\{t : m(t) \ge y\}$ is closed and not empty, so its minimum $g(y)$ exists. Moreover $g(y) \le t$ if and only if $y \le m(t)$.

Let $Y_1 < Y_2 < \cdots$ be the arrival times of $(M_t)$. By @ex:ppp-line and @prop:ppp-restriction those in $(0, m(\infty))$ form a Poisson point process with Lebesgue measure as the intensity. The image of this measure under $g$ gives $[0, t]$ the mass of $\{y < m(\infty) : y \le m(t)\}$, which is $m(t)$. The sets $[0, t]$ form a π-system and have finite mass, so the image is $\lambda(s) \, ds$ by N6, @prop:salg-sigma-finite-uniqueness. By @thm:ppp-mapping the points $g(Y_i)$ form a Poisson point process with the intensity $\lambda(s) \, ds$.

The number of $i$ with $Y_i < m(\infty)$ and $g(Y_i) \le t$ is the number of $i$ with $Y_i \le m(t)$ and $Y_i < m(\infty)$. The event that some $Y_i$ is equal to $m(\infty)$ has probability $0$. Outside this event the number is $M_{m(t)}$, for all $t$ at once.

For the first point, $\mathbb{P}(T_1 > t) = \mathbb{P}(N_t = 0) = e^{-m(t)}$. If $m(\infty) < \infty$, there is no point with the probability $e^{-m(\infty)}$. Where $\lambda$ is continuous, $T_1$ has the density $\lambda(t) e^{-m(t)}$.
:::

::: solution exr:ppp-compound-sum
1. The pairs $(T_i, \xi_i)$ form a Poisson point process with the intensity $\lambda \, dx \otimes \rho$, and $X_s = \sum_i f_s(T_i, \xi_i)$ with $f_s(x, y) = y \mathbf{1}\{x \le s\}$. These functions are integrable and square integrable. Part 2 of @thm:ppp-campbell gives
$$ \operatorname{Cov}(X_s, X_t) = \int_0^\infty \int y^2 \, \mathbf{1}\{x \le s\} \mathbf{1}\{x \le t\} \, \rho(dy) \, \lambda \, dx = \lambda \min(s, t) \, \mathbb{E}[\xi_1^2] . $$
2. Let $\mu$ and $v$ be the mean and the variance of $\xi_1$. Given $N_t = n$ the sum has the mean $n\mu$ and the variance $nv$. So $\mathbb{E}[X_t] = \mu \, \mathbb{E}[N_t] = \lambda t \mu$, and
$$ \operatorname{Var}(X_t) = \mathbb{E}[N_t v] + \operatorname{Var}(N_t \mu) = \lambda t v + \lambda t \mu^2 = \lambda t \, \mathbb{E}[\xi_1^2] . $$
3. With $\lambda = 1$ a month and $\mathbb{E}[\xi_1^2] = 2$, the total of $12$ months has the mean $12$ and the variance $24$, so the standard deviation is $4.90$. The correlation is $6 \cdot 2 / \sqrt{12 \cdot 24} = \sqrt{1/2} = 0.707$.
:::

::: solution exr:ppp-largest
The pairs $(T_i, \xi_i)$ form a Poisson point process with the intensity $\lambda \, dx \otimes \rho$. The largest claim is at most $y$ when no pair lies in $[0, t] \times (y, \infty)$. This set has the mass $\lambda t(1 - F(y))$, and a $\operatorname{Poisson}(a)$ variable is $0$ with the probability $e^{-a}$. (With no claim the largest claim counts as $0$.)

For $\lambda = 1$, $t = 12$ and $1 - F(y) = e^{-y}$, the median solves $12 e^{-y} = \ln 2$. So $y = \ln(12/\ln 2) = 2.85$. A claim larger than $5$ comes in a year with the probability $1 - \exp(-12e^{-5}) = 0.078$.
:::

::: solution exr:ppp-gamma
1. By @eq:ppp-campbell-chf, $\varphi_t(u) = e^{t\psi(u)}$ with $\psi(u) = \int_0^\infty (e^{iuy} - 1) y^{-1} e^{-y} \, dy$. The derivative of the integrand in $u$ is $i e^{iuy} e^{-y}$, with the absolute value $e^{-y}$, which is integrable. So we may differentiate under the integral, and
$$ \psi'(u) = \int_0^\infty i e^{-(1 - iu)y} \, dy = \frac{i}{1 - iu} . $$
Hence $\varphi_t' = t\psi'\varphi_t = \frac{it}{1 - iu} \varphi_t$, and $\varphi_t(0) = 1$.
2. Let $\chi(u) = \frac{1}{\Gamma(t)} \int_0^\infty e^{iux} x^{t-1} e^{-x} \, dx$. Again we may differentiate under the integral. Integration by parts gives
$$ \chi'(u) = \frac{i}{\Gamma(t)} \int_0^\infty x^t e^{-(1 - iu)x} \, dx = \frac{i}{\Gamma(t)} \cdot \frac{t}{1 - iu} \int_0^\infty x^{t-1} e^{-(1 - iu)x} \, dx = \frac{it}{1 - iu} \chi(u) , $$
since $x^t e^{-(1 - iu)x}$ is $0$ at $0$ and tends to $0$ at $\infty$. Also $\chi(0) = 1$. The function $\varphi_t = e^{t\psi}$ has no zero, and
$$ \Big(\frac{\chi}{\varphi_t}\Big)' = \frac{\chi'\varphi_t - \chi\varphi_t'}{\varphi_t^2} = 0 . $$
So $\chi = \varphi_t$, and $X_t \sim \operatorname{Gamma}(t, 1)$ by @thm:chf-uniqueness. For $t = 1$ this is $\operatorname{Exp}(1)$.
:::

::: solution exr:ppp-coal-year
Count the disasters before each year $y$, and compute $\ell(y)$ from @eq:ppp-profile with $a = 1851$ and $b = 1963$. The log-likelihood of the constant rate has the same term $-n$, so the gain is $\ell(y) - 191 \ln(191/112) + 191$. The best year is $1892$, with $127$ disasters before it and $64$ from it on. The rates are $127/41 = 3.098$ and $64/71 = 0.901$ a year, and the gain is $34.99$. The fit with a free change time is a little better, with the change in March $1890$ and the gain $36.56$. The free time can use the end of a run of close disasters.

The gain is within $2$ of the best for each of the years from $1887$ to $1894$. So the data place the change to within a few years only. This agrees with the standard deviation of $2.0$ years in @ex:ppp-coal.
:::

::: solution exr:ppp-existence
Let $B_1, B_2, \ldots$ be disjoint Borel sets with the union $\mathbb{R}$ and the masses $m_j = \Lambda(B_j) < \infty$. Leave out those with $m_j = 0$, and put $M_0 = 0$ and $M_j = m_1 + \cdots + m_j$. The intervals $[M_{j-1}, M_j)$ cut $[0, \Lambda(\mathbb{R}))$ into pieces. Let $F_j$ be the distribution function of the probability $\mu_j = \Lambda(\cdot \cap B_j)/m_j$, with the quantile function $F_j^{-1}$ on $(0, 1)$. Put
$$ g(x) = F_j^{-1}\Big(\frac{x - M_{j-1}}{m_j}\Big) , \qquad M_{j-1} < x < M_j , $$
and $g = 0$ at the points $M_{j-1}$. The function is measurable. If $x$ is uniform on $(M_{j-1}, M_j)$, then $(x - M_{j-1})/m_j$ is uniform on $(0, 1)$, and $g(x)$ has the law $\mu_j$ by the quantile transform. So the image of Lebesgue measure on $(M_{j-1}, M_j)$ is $m_j \mu_j = \Lambda(\cdot \cap B_j)$. The points $M_{j-1}$ have Lebesgue measure $0$. Sum over $j$: the image of Lebesgue measure on $[0, \Lambda(\mathbb{R}))$ under $g$ is $\Lambda$.

Let $N$ be a homogeneous Poisson process of rate $1$ on $[0, \infty)$, which P3 builds from exponential gaps (@ex:ppp-line). Its restriction to $[0, \Lambda(\mathbb{R}))$ is Poisson by @prop:ppp-restriction. Since $\Lambda$ is σ-finite, @thm:ppp-mapping says that the points $g(T_i)$ form a Poisson point process on $\mathbb{R}$ with the intensity $\Lambda$.
:::

::: solution exr:ppp-lines
1. The distance of $\ell(p, \theta)$ from the origin is $\lvert p \rvert$. The line meets the closed disc when $\lvert p \rvert \le r$. This set of pairs has the mass $\lambda \cdot 2r \cdot \pi$, so the number has the law $\operatorname{Poisson}(2\pi\lambda r)$.
2. Let $e_\theta = (\cos\theta, \sin\theta)$. The translation by $w \in \mathbb{R}^2$ sends $\{x \cdot e_\theta = p\}$ to $\{x \cdot e_\theta = p + w \cdot e_\theta\}$. So on the pairs it is the map $(p, \theta) \mapsto (p + w \cdot e_\theta, \theta)$. For fixed $\theta$ this shifts $p$, which keeps Lebesgue measure. By Tonelli's theorem the map keeps $\lambda \, dp \, d\theta$. So by @thm:ppp-mapping the new lines form a Poisson point process with the same intensity, and by part 2 of @thm:ppp-existence they have the same law.
3. By part 2 let the segment have the ends $0$ and $L e_\alpha$. The line $\ell(p, \theta)$ meets it when $p$ lies between $0$ and $L \cos(\theta - \alpha)$. The mass of these pairs is
$$ \lambda \int_0^\pi L \, \lvert \cos(\theta - \alpha) \rvert \, d\theta = 2 \lambda L , $$
since $\lvert \cos \rvert$ has the period $\pi$ and the integral $2$ over a period. So the number is $\operatorname{Poisson}(2\lambda L)$.
:::

::: solution exr:ppp-size-bias
1. Both sides are linear in $g$ and respect increasing limits. The rectangles $A \times \{n\}$ form a π-system with $\emptyset$, so by the monotone class argument it is enough to take $g(x, k) = \mathbf{1}_A(x) \mathbf{1}\{k = n\}$. Cut $A$ into $A \setminus B$ and $A \cap B$.

   Let $A \cap B = \emptyset$. Then $N(A)$ and $N(B)$ are independent, so $\mathbb{E}[N(A) \mathbf{1}\{N(B) = n\}] = \Lambda(A) \, \mathbb{P}(N(B) = n)$. This is the right side, since $\mathbf{1}_B(x) = 0$ on $A$.

   Let $A \subseteq B$. For $\Lambda(B) = 0$ both sides are $0$. Otherwise, given $N(B) = n$, $N(A)$ has the mean $n \Lambda(A)/\Lambda(B)$ by @prop:ppp-conditional. For $n \ge 1$ the left side is
$$ n \, \frac{\Lambda(A)}{\Lambda(B)} \, e^{-\Lambda(B)} \frac{\Lambda(B)^n}{n!} = \Lambda(A) \, e^{-\Lambda(B)} \frac{\Lambda(B)^{n-1}}{(n-1)!} = \Lambda(A) \, \mathbb{P}(N(B) + 1 = n) , $$
   which is the right side. For $n = 0$ both sides are $0$.
2. Take $S = B$ and $g(x, n) = n$. Part 1 gives $\mathbb{E}[N(B)^2] = \Lambda(B)(\Lambda(B) + 1)$. With $\Lambda(B) = \lambda$, the ratio $\mathbb{E}[N(B)^2]/\mathbb{E}[N(B)]$ is $1 + \lambda = 1.932$. The point itself adds $1$ to the count of its square.

   In the table the classes $1$ to $4$ have $211 + 186 + 105 + 28 = 530$ hits, so the last square has $537 - 530 = 7$. The mean of the count over the hits is $(211 + 4 \cdot 93 + 9 \cdot 35 + 16 \cdot 7 + 49)/537 = 1059/537 = 1.972$, close to $1.932$. The mean over the squares is $0.932$.
:::

::: solution exr:ppp-lundberg
1. Let $h(r) = \lambda(\mathbb{E}[e^{r\xi_1}] - 1) - cr$ on the interval of the $r \ge 0$ where it is finite. Since $\xi_1 > 0$, $r \mapsto e^{r\xi_1}$ is strictly convex, and so is $h$. We have $h(0) = 0$. The quotients $(e^{r\xi_1} - 1)/r$ decrease to $\xi_1$ as $r \downarrow 0$, so by dominated convergence $h(r)/r \to \lambda\mu - c < 0$, and $h < 0$ near $0$. A strictly convex function with $h(0) = 0$ has at most one other zero.
2. As in @prop:ppp-ruin let $S_n = \sum_{i \le n} (\xi_i - cG_i)$. Then
$$ \mathbb{E}\big[e^{R(\xi_1 - cG_1)}\big] = \mathbb{E}[e^{R\xi_1}] \, \frac{\lambda}{\lambda + cR} = 1 , $$
by the equation for $R$. So $e^{RS_n}$ is a martingale with the mean $1$. Let $\tau$ be the first $n$ with $S_n > u$. By @prop:mart-stopped,
$$ 1 = \mathbb{E}[e^{RS_{\tau \wedge n}}] \ge \mathbb{E}[e^{RS_\tau} \mathbf{1}\{\tau \le n\}] \ge e^{Ru} \, \mathbb{P}(\tau \le n) . $$
Let $n \to \infty$: $\mathbb{P}(\tau < \infty) \le e^{-Ru}$.
3. The equation is $e^R - 1 = 1.25R$, with the solution $R = 0.4308$. For $u = 5$ the bound is $e^{-2.154} = 0.116$. For exponential claims with the same mean the ruin probability is $0.294$. So with the same mean, the claims that vary in size carry the larger risk here.
:::

::: solution exr:ppp-kingman
1. Step 1 needs independent variables with given laws. Products of probability spaces give them on every measurable space, for countably many factors, so no topology is needed. Its computation uses only the counts. Step 2 uses @lem:ppp-poisson-sum and countable sums, and it holds too. For Step 3, "law" must mean the joint laws of the counts, and then the step from 2 to 1 in @prop:ppp-law is enough. Step 4 uses balls and separability, and it does not carry over.
2. Two points in different pieces $B_j$ differ. In one piece the points are independent with the law $\mu$, and $\mu(\{x\}) = 0$. The diagonal $D$ is in the product σ-algebra, so by Tonelli's theorem, for $i \ne k$,
$$ \mathbb{P}(X_i = X_k) = (\mu \otimes \mu)(D) = \int \mu(\{x\}) \, \mu(dx) = 0 . $$
There are countably many pairs, so the points are distinct almost surely.
3. Suppose that $D \in \mathcal{S} \otimes \mathcal{S}$. A set of a generated σ-algebra lies in the σ-algebra generated by countably many of the generators. So $D$ belongs to the σ-algebra generated by the rectangles $A_i \times A_k$ for countably many sets $A_1, A_2, \ldots \in \mathcal{S}$. For each $i$, one of the sets $A_i$ and $A_i^c$ is countable. The union of these countable sets is countable, so there are two points $x \ne y$ outside it. Then for each $i$ the points $x$ and $y$ are both in $A_i$ or both in $A_i^c$. The sets $C$ with $(x, x) \in C \iff (x, y) \in C$ form a σ-algebra that contains all these rectangles. So it contains $D$. But $(x, x) \in D$ and $(x, y) \notin D$, a contradiction.
:::

::: solution exr:ppp-horse-kicks
1. The total is $65 + 44 + 9 + 4 = 122$ deaths, so the mean is $0.61$. The expected numbers $200 \, e^{-0.61} \, 0.61^k/k!$ for $k = 0, \ldots, 3$ are $108.67$, $66.29$, $20.22$ and $4.11$, and $0.71$ for $4$ or more. They are close to the data, but the mean was fitted to the same data.
2. Let $J$ be the random corps, and let $Z$ be the count, with the law $\operatorname{Poisson}(r_J)$ given $J$. Then $\mathbb{E}[Z^2 \mid J] = r_J + r_J^2$. So
$$ \operatorname{Var}(Z) = \mathbb{E}[r_J] + \mathbb{E}[r_J^2] - \mathbb{E}[r_J]^2 = \mathbb{E}[Z] + \operatorname{Var}(r_J) . $$
3. The sum of the squares is $65 + 88 + 27 + 16 = 196$, so the sample variance is $(196 - 200 \cdot 0.61^2)/199 = 0.611$. The estimate of $\operatorname{Var}(r_J)$ is $0.611 - 0.61 = 0.001$. This does not show that the rates are equal. For $n$ independent $\operatorname{Poisson}(m)$ counts the difference of the sample variance and the sample mean has a standard error of about $m\sqrt{2/n}$, here $0.061$. So the data do not exclude a variance of the rates of $0.12$, which is a standard deviation of $0.35$ a year, more than half of the mean rate.
4. By @prop:ppp-restriction or @lem:ppp-poisson-sum the total of the corps $j$ in $20$ years has the law $\operatorname{Poisson}(20 r_j)$, if its years are independent. The totals keep the differences between the corps, which the pooled table mixes. If all rates are equal, then given the grand total the totals of the corps are multinomial with equal probabilities, by @prop:ppp-conditional. So a large spread of these numbers is evidence for unequal rates. The mean of a total is about $12$, so the relative error of one total is about $1/\sqrt{12} \approx 0.29$, smaller than that of a single year.
:::

::: solution exr:ppp-lean-sum
For independent variables the law of the sum is the convolution of the laws, which is `ProbabilityTheory.IndepFun.map_add_eq_map_conv_map₀`. Then rewrite the two laws, and use the result for the convolution.

```lean
open MeasureTheory ProbabilityTheory

example {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω} [IsProbabilityMeasure P]
    {X Y : Ω → ℕ} (a b : NNReal) (hX : Measurable X) (hY : Measurable Y)
    (hXY : IndepFun X Y P) (ha : P.map X = poissonMeasure a)
    (hb : P.map Y = poissonMeasure b) :
    P.map (X + Y) = poissonMeasure (a + b) := by
  rw [hXY.map_add_eq_map_conv_map₀ hX.aemeasurable hY.aemeasurable, ha, hb,
    poissonMeasure_conv_poissonMeasure]
```

Mathlib also has the statement with `HasLaw`, as `ProbabilityTheory.IndepFun.hasLaw_add_poissonMeasure`.
:::
