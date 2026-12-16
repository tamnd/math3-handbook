---
title: Solutions
---

## Check yourself

::: answer chk:hyt-logic
1. $P_0(T \ge 3) = \frac{17}{70} = 0.243$. Only the region $\{4\}$, of size $\frac{1}{70} = 0.014$, is below 0.05.
2. $\sqrt{25} \cdot \frac12 = 2.5$, so the power is $\Phi(2.5 - 1.645) = \Phi(0.855) = 0.804$.
3. $n \ge \bigl(\frac{2.326 + 1.282}{0.5}\bigr)^2 = 52.1$, so 53 observations.
:::

::: answer chk:hyt-p-values
1. $p = \sum_{k=9}^{30} \binom{30}{k} (\frac16)^k (\frac56)^{30-k} = 0.0506$. It uses the upper tail.
2. $p(2.1) = 1 - \Phi(2.1) = 0.0179$. With $z_u = \Phi^{-1}(1 - u)$, $P(p(T) \le u) = P(T \ge z_u) = 1 - \Phi(z_u - 1) = \Phi(1 - z_u)$ for $0 < u < 1$.
3. The p-values are independent and uniform, so the chance is $1 - 0.95^{10} = 0.401$.
:::

::: answer chk:hyt-neyman-pearson
1. $L(x) = 2x$ increases, so the best test rejects when $x > 0.95$, with the power $1 - 0.95^2 = 0.0975$.
2. The size is $P_{1/2}(X \ge 9) = 0.0107$, and the power is $P_{0.8}(X \ge 9) = 0.3758$.
3. The last step bounds $k\,(\alpha - E_0 \phi)$ below by 0. It uses $\alpha - E_0 \phi \ge 0$, and it needs $k \ge 0$.
:::

::: answer chk:hyt-ump
1. For $\lambda < \lambda'$ the ratio is $(\frac{\lambda'}{\lambda})^n e^{(\lambda' - \lambda) T}$, increasing in $T$. The UMP test rejects when $\sum_i x_i < \frac12 \chi^2_{2n, 1 - \alpha}$, since $2\sum_i X_i \sim \chi^2_{2n}$ under $\lambda = 1$.
2. No. The ratio $\frac{1 + x^2}{1 + (x - 1)^2}$ is $\frac12$ at $x = 0$, 2 at $x = 1$, and tends to 1 as $x \to \infty$.
3. $P_{0.8}(T \ge 15) = 0.0173$, which rejects at 5 percent.
:::

::: answer chk:hyt-t-tests
1. $t = \frac{\sqrt 9 (996 - 1000)}{6} = -2$, and $|t| < 2.306$. The test does not reject $\mu = 1000$.
2. The paired test has $10 - 1 = 9$, the pooled test $10 + 10 - 2 = 18$.
3. The power at $d$ is $P(|Z + \delta| > c\sqrt{V/k})$, and $|Z - \delta| = |-Z + \delta|$ has the same law, since $-Z$ has the law of $Z$.
:::

::: answer chk:hyt-likelihood-ratio
1. $-2 \log \Lambda = 2\Bigl(x \log \frac{x}{n p_0} + (n - x) \log \frac{n - x}{n (1 - p_0)}\Bigr)$, with $0 \log 0 = 0$.
2. The null imposes three restrictions, so $r = 3$.
3. $\Lambda_n^{1/5} = \bigl(1 + \frac{2.262^2}{9}\bigr)^{-1} = 0.638$, so $\Lambda_n = 0.638^5 = 0.105$.
:::

::: answer chk:hyt-chi-squared
1. $6 - 1 - 2 = 3$.
2. $\sum_j E_{ij} = \frac{R_i}{n} \sum_j C_j = \frac{R_i}{n} \cdot n = R_i$.
3. By part 2, each row and each column of $O_{ij} - E_{ij}$ sums to 0, so $O_{11} - E_{11} = -(O_{12} - E_{12}) = -(O_{21} - E_{21}) = O_{22} - E_{22}$.
:::

::: answer chk:hyt-duality
1. It rejects every $\mu_0 < 2.1$ and every $\mu_0 > 3.4$.
2. The thresholds are 0.0125, 0.0167, 0.025 and 0.05. Holm rejects the first three, and the Bonferroni correction rejects one.
3. The union bound holds for any events, and it uses only the law of each p-value.
:::

## Exercises

::: solution exr:hyt-t-data
$t = \frac{\sqrt{10}\,(17.58 - 18)}{\sqrt{1.753}} = -1.003$, and $|t| < 2.262$, so the test does not reject. Since $|t| < t_{9, 0.10} = 1.383$, the two-sided p-value is above 0.2; it is 0.342. It does not show that the mean is 18 (@pit:hyt-accept).
:::

::: solution exr:hyt-binomial-p
$p = P_{1/2}(X \le 8) = \sum_{k=0}^{8} \binom{20}{k} 2^{-20} = 0.252$. The two-sided p-value is $2 \cdot 0.252 = 0.503$. The data agree with $p = \frac12$.
:::

::: solution exr:hyt-size-region
1. $P(X = 5) = \frac1{32} = 0.031$ and $P(X \ge 4) = \frac{6}{32} = 0.1875$.
2. $0.8^5 = 0.328$, and $0.8^5 + 5 \cdot 0.8^4 \cdot 0.2 = 0.737$.
3. The sizes $P(X \ge c)$ are $1, \frac{31}{32}, \frac{26}{32}, \frac{16}{32}, \frac{6}{32}, \frac{1}{32}$ and 0. No such test has the size 0.05.
:::

::: solution exr:hyt-exponential-np
1. With $s = \sum_i x_i$, $L = \frac{2^5 e^{-2s}}{e^{-s}} = 32 e^{-s}$, which decreases in $s$. The best test rejects when $s < c$. Under $\lambda = 1$, $2S \sim \chi^2_{10}$, so $P(2S < 3.940) = 0.05$ and $c = 1.970$.
2. Under $\lambda = 2$, $4S \sim \chi^2_{10}$, so the power is $P(\chi^2_{10} < 7.880) = 0.359$.
3. The test does not depend on the alternative $\lambda = 2$, and the family has a monotone likelihood ratio in $-S$. @thm:hyt-karlin-rubin applies.
:::

::: solution exr:hyt-z-power
1. $n \ge \bigl(\frac{1.645 + 0.842}{0.3}\bigr)^2 = 68.7$, so 69.
2. $n \ge \bigl(\frac{1.960 + 0.842}{0.3}\bigr)^2 = 87.2$, so 88.
3. $\beta(d) = \Phi\bigl(\sqrt n\,(d - \frac{z_\alpha}{\sqrt n})\bigr)$ is the distribution function of $\mathcal N(\frac{z_\alpha}{\sqrt n}, \frac1n)$. Its median is $\frac{z_\alpha}{\sqrt n}$, where the power is $\frac12$.
:::

::: solution exr:hyt-die
Each $E_i = 10$, so $X^2 = \frac{25 + 4 + 1 + 4 + 0 + 100}{10} = 13.4 > 11.070$. The test rejects a fair die, with the p-value 0.020. The face 6 contributes 10 of the 13.4.
:::

::: solution exr:hyt-two-by-two
1. With $E_{11} = \frac{(a + b)(a + c)}{n}$, $a - E_{11} = \frac{a(a + b + c + d) - (a + b)(a + c)}{n} = \frac{ad - bc}{n}$. By @chk:hyt-chi-squared all four differences have the absolute value $\frac{|ad - bc|}{n}$. So $X^2 = \frac{(ad - bc)^2}{n^2} \sum_{ij} \frac{1}{E_{ij}}$. The four terms $\frac{n}{R_i C_j}$ add to $\frac{n \cdot n \cdot n}{(a + b)(c + d)(a + c)(b + d)}$, since $\sum_i \frac{1}{R_i} = \frac{n}{R_1 R_2}$ and the same for the columns.
2. $a = 30$, $b = 20$, $c = 15$, $d = 35$: $ad - bc = 750$, and $X^2 = \frac{100 \cdot 750^2}{50 \cdot 50 \cdot 45 \cdot 55} = 9.09 > 6.635$. The test rejects independence at 1 percent, with $p = 0.0026$.
:::

::: solution exr:hyt-sleep-paired
1. $t = \frac{\sqrt{10}\,(1.58 - 1)}{1.230} = 1.491 < 1.833$. The test does not reject; the one-sided p-value is 0.085. The data show a gain, but not that it exceeds one hour.
2. $t_W = \frac{2.33 - 0.75}{\sqrt{(3.201 + 4.009)/10}} = 1.861$, with $\nu = 17.8$ and $p = 0.079$, against 0.0028 for the paired test. The two columns are strongly correlated, since a patient who sleeps well on one drug sleeps well on the other. Welch's test counts the variation between patients as noise, and the pairing removes it.
:::

::: solution exr:hyt-t-power-compute
1. `TPower` gives the power 0.782 at $n = 32$, 0.795 at $n = 33$ and 0.808 at $n = 34$, so $n = 34$. The z formula gives $\bigl(\frac{1.960 + 0.842}{0.5}\bigr)^2 = 31.4$, so 32: it ignores the cost of estimating $\sigma$.
2. The simulated power has the standard error $\sqrt{0.8 \cdot 0.2 / 20000} = 0.0028$, so the two numbers should agree within about 0.006.
3. For $d = 0.2$, $n = 199$; for $d = 0.8$, $n = 15$. On log scales the points lie near a line of slope $-2$: $n$ is a little above $\frac{7.85}{d^2}$, the z formula, and the gap matters most for large $d$.
:::

::: solution exr:hyt-prove-np
1. The test $\phi \equiv \alpha$ has the size $\alpha$ and the power $\alpha$. Since $\phi^*$ is best, $E_1 \phi^* \ge \alpha$.
2. If $E_1 \phi^* = \alpha$, then $\phi \equiv \alpha$ is also a best test. The argument in the proof of @prop:hyt-no-two-sided-ump shows that every best test equals 1 where $f_1 > k f_0$ and 0 where $f_1 < k f_0$, almost everywhere. Since $\phi \equiv \alpha$ takes neither value, $f_1 = k f_0$ almost everywhere. Integrating gives $k = 1$, so $f_1 = f_0$ almost everywhere.
3. On a countable sample space, $E_1 \phi^* - E_1 \phi - k(E_0 \phi^* - E_0 \phi) = \sum_x (\phi^*(x) - \phi(x))(f_1(x) - k f_0(x))$, and each term is at least 0 by the sign argument of the proof.
:::

::: solution exr:hyt-prove-p-uniform
1. Let $F$ be the distribution function of $T$ under $H_0$. Then $p = P_0(T \ge t) = 1 - F(t)$, since $P_0(T = t) = 0$. By @thm:quantile-transform, $F(T)$ is uniform on $[0, 1]$, so $1 - F(T)$ is uniform too.
2. For $U$ uniform, $P(-2 \log U > x) = P(U < e^{-x/2}) = e^{-x/2}$, the law $\chi^2_2$. A sum of $k$ independent $\chi^2_2$ variables has the law $\chi^2_{2k}$ (@prop:sdist-chi-squared-additive).
3. $-2(\log 0.08 + \log 0.11 + \log 0.06) = 15.09 > 12.592$, so the combined test rejects, with $p = 0.020$, although no study rejects by itself.
:::

::: solution exr:hyt-t-lrt
Let $N = m + n$. For fixed means, the best $\sigma^2$ is the mean of the squared deviations, and the maximum of the likelihood is a constant times $(\hat\sigma^2)^{-N/2}$. Over all of $\Theta$, $N \hat\sigma^2 = \sum_i (x_i - \bar x)^2 + \sum_j (y_j - \bar y)^2 = (N - 2) s_p^2$. Under $H_0$ the common mean is $\bar z = \frac{m \bar x + n \bar y}{N}$, and
$$ N \hat\sigma_0^2 = (N - 2) s_p^2 + m(\bar x - \bar z)^2 + n(\bar y - \bar z)^2 = (N - 2) s_p^2 + \frac{mn}{N}(\bar x - \bar y)^2 . $$
So $\Lambda^{-2/N} = \frac{\hat\sigma_0^2}{\hat\sigma^2} = 1 + \frac{mn (\bar x - \bar y)^2}{N (N - 2) s_p^2} = 1 + \frac{T^2}{N - 2}$, because $\frac{mn}{N} = (\frac1m + \frac1n)^{-1}$.
:::

::: solution exr:hyt-prove-holm
1. Holm rejects $H_{(j)}$ exactly when $p_{(i)} \le \frac{\alpha}{m - i + 1}$ for all $i \le j$, that is, when $(m - i + 1) p_{(i)} \le \alpha$ for all $i \le j$. With $\alpha < 1$, this is $\tilde p_{(j)} \le \alpha$.
2. The products $(m - i + 1) p_{(i)}$ are 0.010, 0.036, 0.048, 0.063, 0.120, 0.205, 0.48, 0.81, 0.96 and 0.81. Their running maxima are 0.010, 0.036, 0.048, 0.063, 0.120, 0.205, 0.48, 0.81, 0.96 and 0.96. Three are at most 0.05.
3. Let $j$ be the place of the smallest true-null p-value. If some true null is rejected, then $H_{(j)}$ is rejected, so $(m - j + 1) p_{(j)} \le \alpha$. Since $m - j + 1 \ge m_0$, this gives $p_{(j)} \le \frac{\alpha}{m_0}$, an event of probability at most $\alpha$ by the union bound.
:::

::: solution exr:hyt-uniform-ump
1. Let $c = (1 - \alpha)^{1/n}$. For $\theta \ge c$, $\beta(\theta) = P_\theta(\max_i X_i > c) = 1 - (\frac{c}{\theta})^n$, and $\beta(\theta) = 0$ for $\theta < c$. It increases, so the size is $\beta(1) = 1 - c^n = \alpha$.
2. Fix $\theta_1 > 1$, and let $\psi$ have the level $\alpha$. On $\{\max_i x_i \le 1\}$ the density under $\theta_1$ is $\theta_1^{-n}$, and under $\theta = 1$ it is 1. So $E_{\theta_1}[\psi \mathbf 1\{\max \le 1\}] = \theta_1^{-n} E_1 \psi \le \theta_1^{-n} \alpha$. On $\{\max_i x_i > 1\}$, $\psi \le 1$, and that set has the probability $1 - \theta_1^{-n}$. So $E_{\theta_1} \psi \le 1 - \theta_1^{-n}(1 - \alpha) = \beta(\theta_1)$.
3. $c = 0.95^{0.1} = 0.99488$, and $\beta(1.2) = 1 - \frac{0.95}{1.2^{10}} = 0.847$.
:::

::: hint exr:hyt-neyman-pearson-1933
The errors appear early in the paper, as errors of the first and of the second kind, and the main result chooses the region by the ratio of the two likelihoods. Compare their condition with part 2 of @thm:hyt-neyman-pearson.
:::

::: hint exr:hyt-pearson-1900
Pearson's statistic is the $X^2$ of @def:sim-chi-squared. For each example, count the cells and the parameters fitted from the data, and compare $k - 1$ with $k - 1 - d$.
:::

::: hint exr:hyt-holm-1979
Holm's proof rests on the Boole inequality, like the proof of @prop:hyt-holm. For the weighted form, follow the same proof with the event that $p_i > \alpha w_i / W_0$ for every true null $i$, where $W_0$ is the total weight of the true nulls.
:::
