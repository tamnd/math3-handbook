---
title: Solutions
---

## Check yourself

::: answer chk:lind-arrays
1. The generating function is $x(x + 1)(x + 2)/6 = (2x + 3x^2 + x^3)/6$, so $\mathbb{P}(K_3 = 1) = \frac13$, $\mathbb{P}(K_3 = 2) = \frac12$ and $\mathbb{P}(K_3 = 3) = \frac16$. Of the $6$ permutations, the two $3$-cycles have one cycle, the three transpositions have two, and the identity has three.
2. $X_{3,k} = (I_k - 1/k)/s_3$ for $k = 1, 2, 3$, with $s_3^2 = 0 + \frac14 + \frac29 = \frac{17}{36}$. The term $X_{3,1}$ is $0$, since $I_1 = 1$ always.
3. $\operatorname{Var} Y_k = \mathbb{E} Y_k^2 = k^2 \cdot \frac{1}{k^2} = 1$. By the union bound, the probability is at most $\sum_{k > m} 1/k^2 \le \int_m^\infty x^{-2} \, dx = 1/m$.
:::

::: answer chk:lind-condition
1. $L_n(\varepsilon) = \mathbb{E}[Z^2 \mathbf{1}\{\lvert Z \rvert > \varepsilon\}] > 0$ for every $n$, so Lindeberg's condition fails. But $S_n = Z$ is normal for each $n$, so $S_n \Rightarrow Z$. Feller's condition fails too, since the one share is $1$.
2. $\lvert X_{n,k} \rvert = \lvert I_k - 1/k \rvert / s_n \le 1/s_n \le \frac12$ when $s_n \ge 2$, and the sum counts only values above $0.5$. The smallest $n$ with $s_n \ge 2$ is $158$. In fact $\lvert I_k - 1/k \rvert \le 1 - 1/k$ for $k \ge 2$, so $L_n(0.5) = 0$ already from $n = 150$.
3. Since $\lvert X_{n,k} \rvert \le 1/s_n$, $\sum_k \mathbb{E} X_{n,k}^4 \le s_n^{-2} \sum_k \mathbb{E} X_{n,k}^2 = 1/s_n^2 \to 0$.
:::

::: answer chk:lind-theorem
1. Lindeberg's condition makes the term $t^2 L_n(\varepsilon)$ of @eq:lind-sum-bound tend to $0$. Feller's condition $m_n \to 0$ puts the $x_k$ in $[0, 1]$ and makes $\sum_k x_k^2 / 2 \to 0$. It is not an extra hypothesis, since part 2 of @prop:lind-lyapunov-implies derives it from Lindeberg's condition.
2. With $m = 1$ and $\sigma_1 = 1$, the bound is $\lVert f''' \rVert (\varepsilon/6 + 0.27) + \lVert f'' \rVert \, \mathbb{E}[Z^2 \mathbf{1}\{\lvert Z \rvert > \varepsilon\}]$, which is positive. The left side is $0$. The bound is useful only when all the $\sigma_k$ are small.
3. The function $g$ is constant outside $[0, 1]$, so $g'$, $g''$ and $g'''$ must vanish at $0$ and at $1$ for $g'''$ to exist and be continuous. With $g' = -140 v^3 (1 - v)^3$, the factor $v^3$ makes $g'$, $g''$ and $g'''$ vanish at $0$, and the factor $(1 - v)^3$ does the same at $1$. With the power $1$, $g' = -6v(1 - v)$ and $g''(0) = -6$ from the right, but $g'' = 0$ on the left, so $g''$ jumps at $0$.
:::

::: answer chk:lind-examples
1. Here $a_k^2 = 1/k$, so $s_n^2 = H_n \to \infty$ and $\max_k a_k^2 / s_n^2 = 1/H_n \to 0$. This is the case $b = -\frac12$ of @ex:lind-weighted-signs, so $S_n / s_n \Rightarrow Z$.
2. The mixture is symmetric, so $\mathbb{P}(S > 0) = \frac12$, the same as for $Z$. Every symmetric law gives $\frac12$ here, so this probability cannot tell the mixture from the normal law.
3. $\prod_{k \ge 2} (1 - 1/k^2) = \prod_{k \ge 2} \frac{(k - 1)(k + 1)}{k^2} = \lim_n \frac{1}{2} \cdot \frac{n + 1}{n} = \frac12$.
:::

::: answer chk:lind-multivariate
1. By part 2 of @prop:lind-gaussian-linear with $B = (1, -1)$, $X_1 - X_2 \sim N(0, 1 - 1.6 + 1) = N(0, 0.4)$. The pair $(X_1, X_2 - cX_1)$ is a Gaussian vector with the covariance $\operatorname{Cov}(X_1, X_2 - cX_1) = 0.8 - c$. For $c = 0.8$ it is $0$, and @prop:lind-uncorrelated-independent gives independence.
2. $q = (1, \ldots, 1)/\sqrt{6}$ and $P = I - \frac16 J$, where $J$ has all entries $1$. Then $Pq = q - q \langle q, q \rangle = 0$.
3. Yes. If the $X_j \sim N(\mu_j, \sigma_j^2)$ are independent, then $\varphi_X(t) = \prod_j e^{i t_j \mu_j - \sigma_j^2 t_j^2/2}$, which is @eq:lind-gaussian-chf with the diagonal matrix of the $\sigma_j^2$.
:::

::: answer chk:lind-berry-esseen
1. $3/\sqrt{n} \le 0.01$ needs $n \ge 90\,000$. $0.4748/\sqrt{n} \le 0.01$ needs $n \ge 2255$.
2. Then $T = \infty$, and the inversion formula of @prop:chf-density would need $\varphi$ to be integrable. For a lattice law it is not, and the law has no density at all. The smoothing gives $X + Y$ a characteristic function that vanishes outside $[-T, T]$.
3. The bound of @thm:lind-berry-esseen is $3 \cdot 2.7333 / 10 = 0.820$, ten times the true value. The bound of @prop:berry-esseen is $0.4748 \cdot 0.27333 = 0.1298$, about $1.6$ times the true value.
:::

::: answer chk:lind-stable
1. By @thm:lind-stable and @exr:lind-cauchy-limit, $S_n / n$ tends to the law with the characteristic function $e^{-\pi \lvert t \rvert / 2}$, the Cauchy law with the scale $\pi/2$. It does not converge almost surely. For each $k$, $\limsup_n S_n / n$ does not depend on $X_1, \ldots, X_k$, so it is almost surely constant by @thm:indep-kolmogorov-01. An almost sure limit would then be a constant $c$, and $S_n / n \Rightarrow \delta_c$, which is not a Cauchy law.
2. By @prop:chf-sum the sum has the characteristic function $e^{-c_1 \lvert t \rvert^\alpha} e^{-c_2 \lvert t \rvert^\alpha} = e^{-(c_1 + c_2) \lvert t \rvert^\alpha}$, and @prop:chf-vector-uniqueness in dimension $1$ identifies the law.
3. Yes. $1/(1 - it) = \big( (1 - it)^{-1/n} \big)^n$, and $(1 - it)^{-1/n}$ is the characteristic function of the gamma law with the shape $1/n$ and the rate $1$. The computation of @exr:chf-gamma works for each real shape $a > 0$: differentiation under the integral gives $\varphi'(t) = ia \varphi(t)/(1 - it)$, so $\varphi(t) = (1 - it)^{-a}$.
:::

## Exercises

::: solution exr:lind-growing-uniform
1. $\operatorname{Var} Y_k = \frac{1}{2k} \int_{-k}^{k} y^2 \, dy = k^2/3$, and $\sum_{k \le n} k^2 / 3 = n(n + 1)(2n + 1)/18$.
2. $s_n^2 \ge 2n^3/18 = n^3/9$, so $\lvert Y_k \rvert / s_n \le n / s_n \le 3/\sqrt{n} \to 0$ for all $k \le n$. By part 4 of @prop:lind-lyapunov-implies, Lindeberg's condition holds, and @thm:lind-lindeberg-feller gives $S_n / s_n \Rightarrow Z$.
3. No. Then $\operatorname{Var} Y_k = 4^k/3$, and the last term has the share $4^n / \sum_{k \le n} 4^k \to \frac34$, so Feller's condition fails. As in @exr:lind-binary-signs, $S_n / 2^n$ has the law of $\sum_{j=0}^{n-1} 2^{-j} V_j$ with $V_j$ uniform on $[-1, 1]$, and this tends to the law of $W = \sum_{j \ge 0} 2^{-j} V_j$. Since $\lvert W \rvert \le 2$, the limit of $S_n / s_n$ is bounded, and it is not normal.
:::

::: solution exr:lind-cycle-moments
1. $\mathbb{E} I_k = 1/k$ and $\operatorname{Var} I_k = 1/k - 1/k^2$, and the variances add by independence. For $n = 10$, $H_{10} = 7381/2520 = 2.9290$ and $\sum_{k \le 10} 1/k^2 = 1.5498$, so the variance is $1.3792$.
2. For $k \le x \le k + 1$, $1/x \le 1/k$, so $H_n \ge \int_1^{n+1} dx/x = \log(n + 1)$. For $k - 1 \le x \le k$, $1/x \ge 1/k$, so $H_n - 1 \le \int_1^n dx/x = \log n$. Since $H_n - \operatorname{Var} K_n = \sum_{k \le n} 1/k^2 < 2$, $\operatorname{Var} K_n / \log n \to 1$.
:::

::: solution exr:lind-gaussian-linear
1. $(U, V) = BX$ with $B = \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$. Then $B \Sigma B^{\mathsf T} = \begin{pmatrix} 3.6 & 0 \\ 0 & 0.4 \end{pmatrix}$, so $(U, V) \sim N(0, B \Sigma B^{\mathsf T})$.
2. The matrix is diagonal, so $U$ and $V$ are independent by @prop:lind-uncorrelated-independent. Each is symmetric about $0$, so $\mathbb{P}(U > 0, V > 0) = \frac12 \cdot \frac12 = \frac14$.
:::

::: solution exr:lind-records
1. By @ex:clt-records, $R_n$ is a sum of independent indicators with $\mathbb{P}(I_k = 1) = 1/k$, so $\mathbb{E} R_n = H_n$ and $\operatorname{Var} R_n = s_n^2 \le H_n$. For $\varepsilon > 0$, Chebyshev's inequality (@thm:chebyshev-inequality) gives $\mathbb{P}(\lvert R_n - H_n \rvert > \varepsilon \log n) \le H_n / (\varepsilon^2 (\log n)^2) \to 0$, since $H_n \le 1 + \log n$. So $(R_n - H_n)/\log n \to 0$ in probability, and $H_n / \log n \to 1$.
2. With $H_{1000} = 7.4855$ and $s_{1000} = 2.4169$: $1 - \Phi((11.5 - H_n)/s_n) = 0.0484$, and $1 - \Phi((12 - H_n)/s_n) = 0.0309$. With $\log 1000 = 6.9078$: $1 - \Phi((12 - 6.9078)/2.6283) = 0.0263$.
3. The first one is the best, and it is still $14\%$ too small. The law of $R_n$ is close to a Poisson law, with a longer right tail than the normal law. The exact value is $\sum_{k \ge 12} \mathbb{P}(K_{1000} = k)$, from the law that @alg:lind-cycles builds by convolution of the $1000$ Bernoulli laws.
:::

::: solution exr:lind-cycles-lyapunov
1. $\lvert I_k - 1/k \rvert \le 1$, so $\mathbb{E} \lvert I_k - 1/k \rvert^3 \le \mathbb{E}(I_k - 1/k)^2 = v_k$, and $\rho_n \le s_n^2 / s_n^3 = 1/s_n \to 0$.
2. With $p = 1/k$ and $q = 1 - p$, $\mathbb{E} \lvert I_k - p \rvert^3 = p q^3 + q p^3 = pq(1 - 2pq) = v_k - 2 v_k^2$. So $\rho_n s_n = 1 - 2 \sum_k v_k^2 / s_n^2 \to 1$, since $\sum_k v_k^2 \le \sum_k 1/k^2 < 2$. For $n = 10$, $1/s_n = 0.8515$ against $\rho_n = 0.5592$, and for $n = 10^5$, $1/s_n = 0.3094$ against $\rho_n = 0.2903$. The products $\rho_n s_n$ are $0.657$ and $0.938$.
:::

::: solution exr:lind-binary-signs
1. $s_n^2 = (4^{n+1} - 4)/3$, so the last share is $4^n / s_n^2 = 3 \cdot 4^n / (4^{n+1} - 4) \to \frac34$.
2. With $j = n - k$, $S_n / 2^n = \sum_{j=0}^{n-1} 2^{-j} \varepsilon_{n-j}$, and the signs $\varepsilon_{n-j}$ are independent fair signs. The characteristic function is $\prod_{j=0}^{n-1} \cos(t/2^j)$. Applying $\sin 2u = 2 \sin u \cos u$ $n$ times gives $\sin 2t = 2^n \sin(t/2^{n-1}) \prod_{j=0}^{n-1} \cos(t/2^j)$. As $n \to \infty$, $2^n \sin(t/2^{n-1}) \to 2t$, so the product tends to $\sin(2t)/(2t)$, the characteristic function of the uniform law on $[-2, 2]$ (@prop:chf-table and @prop:chf-basic). By @thm:chf-levy-continuity, $S_n / 2^n$ tends in law to this law.
3. $s_n / 2^n \to \sqrt{4/3} = 2/\sqrt{3}$. By @prop:clt-affine, $S_n / s_n$ tends to the law of $(\sqrt{3}/2) U$ with $U$ uniform on $[-2, 2]$, which is uniform on $[-\sqrt{3}, \sqrt{3}]$. Its variance is $1$, as it must be.
:::

::: solution exr:lind-chi-squared
1. $\mathbb{E} e^{s Z_1^2} = \frac{1}{\sqrt{2\pi}} \int e^{-(1 - 2s) z^2/2} \, dz = (1 - 2s)^{-1/2}$, by the substitution $y = \sqrt{1 - 2s} \, z$.
2. By @thm:mgf-sum-independent, $\lvert Z \rvert^2$ has the moment generating function $(1 - 2s)^{-k/2}$ for $s < \frac12$. The law $\operatorname{Gamma}(\frac{k}{2}, \frac12)$ has $\int_0^\infty e^{sx} f(x) \, dx = (\frac12)^{k/2} / (\frac12 - s)^{k/2} = (1 - 2s)^{-k/2}$, by the substitution $y = (\frac12 - s) x$ in the gamma integral. Both are finite near $0$, so @thm:mgf-uniqueness gives $\lvert Z \rvert^2 \sim \chi^2(k)$.
3. $\lvert QZ \rvert^2 = \langle Z, Q^{\mathsf T} Q Z \rangle = \lvert Z \rvert^2$. Also $QZ \sim N(0, Q Q^{\mathsf T}) = N(0, I)$ by @prop:lind-gaussian-linear, so $QZ$ has the law of $Z$, and $\lvert QZ \rvert^2$ has the law of $\lvert Z \rvert^2$.
:::

::: solution exr:lind-sqrt-array
1. $\operatorname{Var} Y_k = k \cdot \frac1k = 1$, so $s_n^2 = n$ and every share is $1/n$. The term $Y_k / \sqrt{n}$ exceeds $\varepsilon$ in modulus exactly when it is not $0$ and $k > \varepsilon^2 n$, and then it contributes its whole variance $1/n$. So $L_n(\varepsilon) = \#\{k \le n : k > \varepsilon^2 n\}/n \to 1 - \varepsilon^2$.
2. Feller's condition holds and Lindeberg's condition fails, so by part 2 of @thm:lind-lindeberg-feller, $S_n / \sqrt{n}$ does not tend to $N(0, 1)$.
3. Let $z_k = -\frac1k (1 - \cos(t\sqrt{k/n}))$, so that $\varphi_{Y_k/\sqrt{n}}(t) = 1 + z_k$. Since $1 - \cos x \le x^2/2$, $\lvert z_k \rvert \le t^2/(2n)$. As in part 2 of the proof of @thm:lind-lindeberg-feller, $\lvert \prod_k (1 + z_k) - e^{\sum_k z_k} \rvert \le \sum_k \lvert z_k \rvert^2 \le t^4/(4n) \to 0$. The sum $-\sum_k z_k = \frac1n \sum_k \frac{n}{k} (1 - \cos(t \sqrt{k/n}))$ is a Riemann sum of the bounded continuous function $(1 - \cos t\sqrt{u})/u$ on $(0, 1]$, so it tends to the integral. With $u = v^2/t^2$, the integral is $2 \int_0^t (1 - \cos v)/v \, dv$. Numerically the limit is $e^{-0.4796} = 0.6190$ at $t = 1$ and $e^{-1.6948} = 0.1836$ at $t = 2$, against $0.6065$ and $0.1353$ for the normal law.
:::

::: solution exr:lind-vector-lindeberg
1. Let $v_n = \sum_k \langle a, C_{n,k} a \rangle$, the variance of $\langle a, \sum_k X_{n,k} \rangle$. Then $v_n \to v = \langle a, \Sigma a \rangle > 0$. Since $\lvert \langle a, x \rangle \rvert \le \lvert a \rvert \lvert x \rvert$,
$$ \frac{1}{v_n} \sum_k \mathbb{E}\big[ \langle a, X_{n,k} \rangle^2 \mathbf{1}\{\lvert \langle a, X_{n,k} \rangle \rvert > \varepsilon \sqrt{v_n}\} \big] \le \frac{\lvert a \rvert^2}{v_n} \sum_k \mathbb{E}\big[ \lvert X_{n,k} \rvert^2 \mathbf{1}\{\lvert X_{n,k} \rvert > \varepsilon \sqrt{v_n} / \lvert a \rvert\} \big] , $$
which tends to $0$, since $\varepsilon \sqrt{v_n}/\lvert a \rvert$ stays above a fixed positive number for large $n$.
2. By part 1 and @thm:lind-lindeberg-feller, $\langle a, S_n \rangle / \sqrt{v_n} \Rightarrow Z$, and by @prop:clt-affine, $\langle a, S_n \rangle \Rightarrow N(0, v)$. If $v = 0$, then $\mathbb{E} \langle a, S_n \rangle^2 = v_n \to 0$, and Chebyshev's inequality gives $\langle a, S_n \rangle \to 0$ in probability, so in law. In both cases $\langle a, S_n \rangle \Rightarrow \langle a, W \rangle$ with $W \sim N(0, \Sigma)$, and @thm:chf-cramer-wold gives $S_n \Rightarrow W$.
:::

::: solution exr:lind-gaussian-density
1. $Z$ has the density $(2\pi)^{-d/2} e^{-\lvert z \rvert^2/2}$. The map $z \mapsto \mu + Az$ is invertible with the Jacobian $\lvert \det A \rvert = \sqrt{\det \Sigma}$. By @thm:linear-change-volume, $X$ has the density $(2\pi)^{-d/2} e^{-\lvert A^{-1}(x - \mu) \rvert^2 / 2} / \sqrt{\det \Sigma}$, and $\lvert A^{-1} y \rvert^2 = \langle y, (A A^{\mathsf T})^{-1} y \rangle = \langle y, \Sigma^{-1} y \rangle$.
2. For $\Sigma = \begin{pmatrix} \sigma_1^2 & \rho \sigma_1 \sigma_2 \\ \rho \sigma_1 \sigma_2 & \sigma_2^2 \end{pmatrix}$, $\det \Sigma = \sigma_1^2 \sigma_2^2 (1 - \rho^2)$, and $\langle y, \Sigma^{-1} y \rangle = \frac{1}{1 - \rho^2} \big( \frac{y_1^2}{\sigma_1^2} - \frac{2\rho y_1 y_2}{\sigma_1 \sigma_2} + \frac{y_2^2}{\sigma_2^2} \big)$, which gives the density of @def:bivariate-normal.
3. With $\Sigma = Q \Lambda Q^{\mathsf T}$ and $w = Q^{\mathsf T} y$, $\langle y, \Sigma^{-1} y \rangle = \sum_j w_j^2 / \lambda_j$, so the level sets are ellipses with the axes along the eigenvectors and the half-axes $\sqrt{c \lambda_j}$. For the example, the eigenvectors are $(1, 1)/\sqrt{2}$ and $(1, -1)/\sqrt{2}$, with the eigenvalues $1.8$ and $0.2$. The long axis is $3$ times the short one.
:::

::: solution exr:lind-sample-mean
1. The vector $(X_1, \ldots, X_n) \sim N(\mu \mathbf{1}, \sigma^2 I)$ by the answer to @chk:lind-multivariate, and the vector of the question is its image under a linear map. Part 2 of @prop:lind-gaussian-linear applies.
2. $\operatorname{Cov}(\bar X, X_i) = \sigma^2/n$ and $\operatorname{Var} \bar X = \sigma^2/n$, so $\operatorname{Cov}(\bar X, X_i - \bar X) = 0$. By the two-group form of @prop:lind-uncorrelated-independent, $\bar X$ is independent of the vector $(X_i - \bar X)_i$, and so of the sample variance, which is a function of it.
3. Let $Z_i = (X_i - \mu)/\sigma$, so $Z \sim N(0, I)$, and let $q = (1, \ldots, 1)/\sqrt{n}$. Then $(X_i - \bar X)/\sigma$ are the coordinates of $PZ$ with $P = I - q q^{\mathsf T}$, and $\sum_i (X_i - \bar X)^2 / \sigma^2 = \lvert PZ \rvert^2 \sim \chi^2(n - 1)$, by the last paragraph of the proof of @prop:lind-pearson.
:::

::: solution exr:lind-berry-esseen-bounded
1. $\rho = \mathbb{E} \lvert X - \mu \rvert^3 \le M \, \mathbb{E}(X - \mu)^2 = M \sigma^2$, so $\rho/\sigma^3 \le M/\sigma$.
2. Here $\rho/\sigma^3 = 0.82/0.3 = 2.7333$, so $3\rho/\sigma^3 = 8.2$. The bound $8.2/\sqrt{n} \le 0.01$ needs $n \ge 820^2 = 672\,400$. The bound $0.4748 \cdot 2.7333/\sqrt{n} = 1.2978/\sqrt{n} \le 0.01$ needs $n \ge 16\,843$.
3. $0.842/\sqrt{n} \le 0.01$ for $n \ge 84.2^2$, so about $n = 7100$.
:::

::: solution exr:lind-one-sided-pareto
1. Let $m = \mathbb{E} X$ and $s = t/n^{1/\alpha}$. Then $\psi(s) - 1 = e^{-ism} \big( \mathbb{E} e^{isX} - 1 - ism \big) + \big( e^{-ism}(1 + ism) - 1 \big)$. The last bracket is at most $C s^2$ in modulus, and $n s^2 = t^2 n^{1 - 2/\alpha} \to 0$. For the first, $\mathbb{E} e^{isX} - 1 - ism = \int_1^\infty (e^{isx} - 1 - isx) \alpha x^{-\alpha - 1} \, dx$, and the substitution $x = n^{1/\alpha} y$ gives $n(\mathbb{E} e^{isX} - 1 - ism) = \int_{n^{-1/\alpha}}^\infty (e^{ity} - 1 - ity) \alpha y^{-\alpha - 1} \, dy$. This tends to the integral over $(0, \infty)$, which converges: near $0$ the integrand is at most $\alpha t^2 y^{1 - \alpha}/2$, and near $\infty$ at most $\alpha (2 + \lvert t \rvert y) y^{-\alpha - 1}$, with $1 < \alpha < 2$. Also $e^{-ism} \to 1$.
2. $\Gamma(-\frac32) = \frac{4}{3}\sqrt{\pi}$, so $\alpha \Gamma(-\alpha) = 2\sqrt{\pi}$. With $\cos(3\pi/4) = -\sqrt{2}/2$ and $\sin(3\pi/4) = \sqrt{2}/2$, the integral is $2\sqrt{\pi} \cdot \frac{\sqrt{2}}{2} \lvert t \rvert^{3/2} (-1 - i \operatorname{sgn} t) = -\sqrt{2\pi} \lvert t \rvert^{3/2} (1 + i \operatorname{sgn} t)$.
3. Let $z = \psi(s) - 1$ and $L$ the limit of $nz$. Then $\operatorname{Re} z \le 0$, so $\lvert e^z \rvert \le 1$, and $\lvert e^z - 1 - z \rvert \le \lvert z \rvert^2$ for small $\lvert z \rvert$. By @lem:chf-power-gap, $\lvert \psi(s)^n - e^{nz} \rvert \le n \lvert z \rvert^2 = (n \lvert z \rvert)^2 / n \to 0$, and $e^{nz} \to e^L$. The limit $e^L$ is continuous at $0$, so @thm:chf-levy-continuity gives the convergence in law. The real part of $L$ is $\alpha \Gamma(-\alpha) \cos(\pi\alpha/2) \lvert t \rvert^\alpha = -\Gamma(1 - \alpha) \cos(\pi\alpha/2) \lvert t \rvert^\alpha = -c_\alpha \lvert t \rvert^\alpha$, since $\Gamma(1 - \alpha) = -\alpha \Gamma(-\alpha)$. For $\alpha = 3/2$ this is $-\sqrt{2\pi} \lvert t \rvert^{3/2}$, as in part 2.
:::

::: solution exr:lind-cauchy-limit
1. On $[\delta, T]$, integration by parts gives $\int_\delta^T \frac{1 - \cos u}{u^2} \, du = \Big[ -\frac{1 - \cos u}{u} \Big]_\delta^T + \int_\delta^T \frac{\sin u}{u} \, du$. The bracket tends to $0$ as $\delta \to 0$ and $T \to \infty$, and the last integral tends to $\pi/2$ by @lem:chf-sine-integral.
2. By @thm:lind-stable, $S_n / n$ tends to the law with the characteristic function $e^{-\pi \lvert t \rvert / 2}$. By @prop:chf-table and part 4 of @prop:chf-basic, this is the law of $\frac{\pi}{2} C$ with $C$ standard Cauchy. The quartiles of $C$ are $\pm 1$, since $\mathbb{P}(C \le 1) = \frac12 + \frac{1}{\pi} \arctan 1 = \frac34$. So the quartiles of the limit are $\pm \pi/2 = \pm 1.5708$.
3. The limit value is $e^{-\pi/2} = 0.2079$. The simulated $0.2058$ differs by $0.002$, less than the error of the simulation.
:::

::: solution exr:lind-lindeberg-1922
Lindeberg compares the distribution function of the sum with the normal one through a smooth function, as in @cor:lind-replacement-clt, and he replaces the terms by normal variables one at a time. His bound for one replacement is of the third order in the size of the term, as in the proof of @thm:lind-replacement. Three derivatives are needed because the replaced term and the normal term have the same first two moments. The Taylor expansion must go to the third order before the remainder is small compared with the variance of the term, and the truncation at $\varepsilon$ turns the third moment into $\varepsilon$ times the variance.
:::

::: solution exr:lind-feller-1936
Feller asks that each term be small in probability, uniformly in the row, together with the normal limit, and he proves that Lindeberg's condition then holds. The proof of @thm:lind-lindeberg-feller does the same with characteristic functions. The normal limit gives $\sum_k \mathbb{E}[1 - \cos tX_{n,k}] \to t^2/2$. On the values of $X_{n,k}$ at most $\varepsilon$, $1 - \cos y \le y^2/2$, and the values above $\varepsilon$ contribute at most $2/\varepsilon^2$ in all, by Chebyshev's inequality. This forces $\limsup_n L_n(\varepsilon) \le 4/(t^2 \varepsilon^2)$. A large $t$ finishes the proof. The real parts are used because $1 - \cos$ is at least $0$, and so no cancellation can hide a large term.
:::

::: solution exr:lind-cycle-distance
1. The program of @ex:lind-cycles-clt gives $d_n = 0.18195$, $0.13141$, $0.10574$ and $0.08946$ for $n = 10, 10^2, 10^3, 10^4$.
2. $d_n \sqrt{n}$ is $0.575$, $1.314$, $3.344$ and $8.946$, and it grows without bound. $d_n s_n$ is $0.2137$, $0.2477$, $0.2556$ and $0.2553$, and it stays near $0.26$. So $d_n$ falls like $1/s_n$, which is like $1/\sqrt{\log n}$. The rate is set by the spread $s_n$ of the sum, not by the number $n$ of terms.
3. $d_n / \rho_n$ is $0.3254$, $0.3007$, $0.2873$ and $0.2773$, far below $3$. With different laws the theorem needs a larger constant, but the ratio is close to the value $0.31$ for the binomial law.
:::

::: solution exr:lind-lean
The second moment is $1$ because $X_0^2 = 1$ at every point:

```lean
open MeasureTheory ProbabilityTheory Filter
open scoped Real Topology

example {Ω Ω' : Type*} {mΩ : MeasurableSpace Ω} {mΩ' : MeasurableSpace Ω'}
    {P : Measure Ω} [IsProbabilityMeasure P] {P' : Measure Ω'} [IsProbabilityMeasure P']
    {X : ℕ → Ω → ℝ} {Y : Ω' → ℝ} (hY : HasLaw Y (gaussianReal 0 1) P')
    (hsign : ∀ i ω, X i ω = 1 ∨ X i ω = -1) (h0 : P[X 0] = 0)
    (hindep : iIndepFun X P) (hident : ∀ i, IdentDistrib (X i) (X 0) P P) :
    TendstoInDistribution (fun (n : ℕ) ω ↦ (√n)⁻¹ * ∑ k ∈ Finset.range n, X k ω) atTop Y
      (fun _ ↦ P) P' := by
  have h1 : P[X 0 ^ 2] = 1 := by
    have h : X 0 ^ 2 = fun _ ↦ (1 : ℝ) := by
      funext ω
      rcases hsign 0 ω with h | h <;> simp [h]
    rw [h]
    simp
  exact tendstoInDistribution_inv_sqrt_mul_sum hY h0 h1 hindep hident
```
:::
