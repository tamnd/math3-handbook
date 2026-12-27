---
title: Solutions
---

## Check yourself

::: answer chk:umpt-opening
1. It is the difference $0.0551 - 0.0251 = 0.0300$.
2. In equal conditions the second mean is twice the first one, so $p = \frac{\lambda}{\lambda + 2 \lambda} = \frac13$.
3. The value $0.0251$ from one tail. The question must be chosen before you see the data. Otherwise the smaller tail is always the one that you report.
:::

::: answer chk:umpt-generalized
1. The term $k_2 \big( c_2 - \int \phi f_2 \, d\mu \big)$ in @eq:umpt-gnp-identity must be at least $0$. For $k_2 < 0$ this holds if $\int \phi f_2 \, d\mu \ge c_2$. For $f_1$ the inequality is $\int \phi f_1 \, d\mu \le c_1$.
2. The test with $\phi = 1$ where $f > 0$ and $\phi = 0$ where $f < 0$. This is the case $m = 0$ of the theorem.
3. Here $q/p_\Pi = e^{x - 1/2}$ is increasing, so the test that rejects for $x > z_\alpha$ has the form of the theorem with $k = e^{z_\alpha - 1/2}$. Its size under $p_\Pi$ is $\alpha$. For $\theta \le 0$ its chance of a rejection is $1 - \Phi(z_\alpha - \theta) \le \alpha$. So $\Pi$ is least favorable.
:::

::: answer chk:umpt-one-sided
1. The blocks of $0, 1, 2$ are $(0, 0.2)$, $(0.2, 0.7)$ and $(0.7, 1)$. For $a = 0$ the window is $(0, 0.4)$, so $\psi_a(0) = 1$, $\psi_a(1) = \frac{0.2}{0.5} = 0.4$ and $\psi_a(2) = 0$. For $a = 0.3$ it is $(0.3, 0.7)$, so $\psi_a(0) = 0$, $\psi_a(1) = 0.8$ and $\psi_a(2) = 0$.
2. If $\bar X$ has the law for $\theta = 0.2$, then $-\bar X$ has the law for $\theta = -0.2$. The interval $(-c, c)$ is symmetric, so both chances are equal.
3. No. Even for two equal tablets the test rejects only with the chance $0.329$. So no rejection is the usual result, whether they differ or not.
:::

::: answer chk:umpt-unbiased
1. It has the level $\alpha$, and its power is $\alpha$ everywhere. A UMP test has at least this power at each point of the alternative.
2. For $\sigma_0 = 1$ we have $E \, S \phi = \int s \, \phi(s) f_r(s) \, ds = r \int \phi(s) f_{r + 2}(s) \, ds$ and $E \, S = r$. So the condition $E \, S \phi = \alpha E \, S$ says that $\phi$ has the mean $\alpha$ under $\chi^2_{r + 2}$, and the interval between the cuts has the chance $1 - \alpha$.
3. The law is symmetric about $16$, so a symmetric test satisfies the second condition. Each side gets $0.025$. The test rejects for $X \le 9$ and $X \ge 23$, and for $10$ and $22$ with the chance $\frac{0.025 - 0.0100}{0.0150}$. This is $1.00$ from the rounded numbers, and $0.997$ from the exact ones.
:::

::: answer chk:umpt-nuisance
1. The test rejects for small $u$, and $P(X = 0 \mid t) = 2^{-t}$. It rejects without a draw at $u = 0$ only if $2^{-t} \le 0.05$, so for $t \ge 5$. For $t \le 4$ it never rejects without a draw.
2. In Step 1, each boundary point is a limit of points of the hypothesis and of the alternative, and in problem (d) the slope at $\theta_0$ exists and is $0$. In Step 2, the set of $\zeta$ on the boundary is open, so $T$ is complete there.
3. No. Its chance of a rejection at $(0, \sigma)$ is $1 - \Phi(1.645/\sigma)$, and this depends on $\sigma$.
:::

::: answer chk:umpt-conditional
1. For $n = 1$ the number $s^2$ is not defined. Also $W = U/\sqrt T$ is $\pm 1$, so given $T$ only two values of $U$ are possible.
2. $\gamma = \frac{0.05 - 0.0268}{0.0734} = 0.316$. The exact chances give $0.3165$.
3. $p = \frac{\lambda_1}{\lambda_1 + \lambda_2} = \frac{2}{3}$.
:::

::: answer chk:umpt-invariance
1. The length $M(x) = \lvert x \rvert$, because two vectors with the same length differ by a rotation. A map $s$ is $s(r) = r e_1$ with a fixed unit vector $e_1$ for $r \ge 0$.
2. Let $n \ge 2$. Here $Z_1 = \bar Y \mathbf{1}$ and $Z_2 = 0$, so $\lvert Z_1 \rvert^2 = n \bar Y^2$ and $\lvert Z_3 \rvert^2 = (n - 1) s^2$. So $F = \frac{n \bar Y^2}{s^2}$, the square of the $t$ statistic for $m_0 = 0$.
3. The maps $y \mapsto c y$ are in $G$, and they change $\lvert Z_1 \rvert$ to $c \lvert Z_1 \rvert$. For $Z_1 \ne 0$ this is above every cut for large $c$ and below it for small $c$.
:::

::: answer chk:umpt-confidence
1. It is $P(\lvert \bar X - \gamma' \rvert \le 1.96/\sqrt n)$. Near $m$ it is close to $0.95$, and far from $m$ it is close to $0$. The integral is the length $2 \cdot 1.96/\sqrt n$, which is not random here.
2. For $\lvert m - m_0 \rvert > 1$ it covers the true value with the chance $0$, not $1 - \alpha$.
3. For $\theta_0 > 0$ the tests are the same. For $\theta_0 = 0$ the test never rejects.
:::

::: answer chk:umpt-hellinger
1. For $P = Q$ they are $1$, $0$ and $0$. For laws on disjoint sets $pq = 0$, so they are $0$, $\sqrt 2$ and $1$.
2. Now $\rho = 1$, $d_{TV} = 0$ and $D = 0$. In part 2 the first inequality says $\frac12 \le 1$ and is strict, and the other two are equalities, $1 = 1$. The inequality $\rho^2 \ge e^{-D}$ is an equality too.
3. The factor $P^n(B_n) - \alpha$ is then at most $0$, and the lower bound says nothing. In fact the test that always rejects gives $\beta_n(1) = 0$.
:::

::: answer chk:umpt-computing
1. By symmetry the window is $(0.025, 0.975)$. It covers the share $\frac{0.475}{0.5} = 0.95$ of each block. So $\phi(0) = \phi(1) = 0.05$, the test that ignores the data.
2. The share of block $u$ is $\frac{1 - \alpha}{p_u}$. So $\phi(u) = 1 - \frac{1 - \alpha}{p_u}$, and $\phi = 1$ at all other values.
3. The lower tail, because $3$ is below the mean. It is $P(X \le 3) = 0.0321$, and twice this number is $0.0642$.
:::

## Exercises

::: solution exr:umpt-four-points
The ratio of the chances under $Q$ and $P$ is $6$, $2$, $1$ and $0.2$ at the four points. The best test rejects where the ratio is large (@thm:hyt-neyman-pearson). It rejects at $1$, which uses $0.05$ of the size. The point $2$ has the chance $0.15$, so it rejects there with the chance $\frac{0.1 - 0.05}{0.15} = \frac13$. The power is $0.3 + \frac13 \cdot 0.3 = 0.4$.
:::

::: solution exr:umpt-double-time
Let the rates be $\lambda_1$ and $\lambda_2$. The means are $\lambda_1$ and $2 \lambda_2$, and given the sum $15$ the count $X$ is binomial with $p = \frac{\lambda_1}{\lambda_1 + 2 \lambda_2}$. The hypothesis $\lambda_1 \ge \lambda_2$ is $p \ge \frac13$. By @lem:umpt-monotone the chance of $X \le 3$ is largest at $p = \frac13$. It is
$$ \sum_{j = 0}^{3} \binom{15}{j} \Big( \frac13 \Big)^j \Big( \frac23 \Big)^{15 - j} = 0.209 . $$
So the data do not show that the first machine has the smaller rate. The first machine has a quarter as many failures as the second one, but the second one ran twice as long.
:::

::: solution exr:umpt-uniform-errors
Both densities are $1$ on $(h, 1)$, and elsewhere at least one of them is $0$. By @prop:umpt-error-sum the least sum is $\int \min(p, q) \, dx = 1 - h$. For $n$ observations the densities are $1$ on the cubes $(0, 1)^n$ and $(h, 1 + h)^n$. The common part is the cube $(h, 1)^n$, so the least sum is $(1 - h)^n$. A best test rejects $P$ if some value is larger than $1$, and it accepts $P$ if some value is smaller than $h$. On the common part it may decide in any way.
:::

::: solution exr:umpt-normal-affinity
We have $\frac{x^2 + (x - h)^2}{4} = \frac12 \big( x - \frac h2 \big)^2 + \frac{h^2}{8}$. So
$$ \sqrt{\varphi_0(x) \, \varphi_0(x - h)} = \frac{1}{\sqrt{2 \pi}} \, e^{- (x^2 + (x - h)^2)/4} = e^{-h^2/8} \, \varphi_0 \big( x - \tfrac h2 \big) , $$
and the integral of the last density is $1$. The numbers $H^2 = 2 - 2 e^{-h^2/8}$ are $0.0615$ for $h = 0.5$, $0.2350$ for $h = 1$ and $0.7869$ for $h = 2$.
:::

::: solution exr:umpt-ignore
For $\phi = \alpha$ we have $E_\theta \phi = \alpha$ for every $\theta$. So both conditions of @def:umpt-unbiased hold with equality.

For one toss let $\phi_0$ and $\phi_1$ be the chances of a rejection for tails and for heads. The power function is $\beta(p) = (1 - p) \phi_0 + p \, \phi_1$, a linear function. An unbiased test with the size $\alpha$ has $\beta(\frac12) = \alpha$ and $\beta(p) \ge \alpha$ for all $p \in (0, 1)$. A linear function with a minimum at an inner point is constant. So $\phi_0 = \phi_1 = \alpha$.
:::

::: solution exr:umpt-exponential-cuts
This is the model @eq:umpt-one-parameter with $T = X$ and $\theta = -\lambda$. The test accepts between the cuts $a < b$. For $\lambda = 1$ we have $E X = 1$, so the conditions @eq:umpt-two-sided say
$$ \begin{aligned} \int_a^b e^{-x} \, dx &= e^{-a} - e^{-b} = 1 - \alpha , \\ \int_a^b x \, e^{-x} \, dx &= (a + 1) e^{-a} - (b + 1) e^{-b} = 1 - \alpha . \end{aligned} $$
The difference of the two equations is $a e^{-a} = b e^{-b}$. For $\alpha = 0.05$ a bisection gives $a = 0.0424$ and $b = 4.765$. The left tail is $1 - e^{-a} = 0.0415$ and the right tail is $e^{-b} = 0.0085$. So the unbiased test spends most of its size on small values. (In the package, $2X$ has the law $\chi^2_2$ for $\lambda = 1$, and `VarianceCuts(2, 0.05)` returns $2a$ and $2b$.)
:::

::: solution exr:umpt-cauchy
Let $f_\theta$ be the density, and suppose that $\phi$ is UMP. For $\theta > 0$ let $\phi_\theta$ be a test of Neyman and Pearson with the size $\alpha$ for $f_0$ against $f_\theta$, with the constant $k \ge 0$. It has the largest power at $\theta$, and so has $\phi$. By @eq:umpt-gnp-identity, with $\phi_\theta$ as $\phi^*$,
$$ 0 \le \int (\phi_\theta - \phi)(f_\theta - k f_0) \, dx = 0 - k \Big( \alpha - \int \phi f_0 \, dx \Big) \le 0 . $$
So $\phi = \phi_\theta$ almost everywhere where $f_\theta \ne k f_0$. The equation $f_\theta(x) = k f_0(x)$ has at most two solutions. So $\phi$ is almost everywhere the indicator of the set
$$ R = \{x : 1 + x^2 > k \, (1 + (x - \theta)^2)\} , $$
and this holds for every $\theta > 0$, with a $k$ that depends on $\theta$. The number $k$ is not $0$, because the size is not $1$.

If $k = 1$, then $R = \{x > \frac{\theta}{2}\}$. This happens for at most one $\theta$, since the size of $R$ is $\alpha$. For all other $\theta$ the set $R$ is given by a quadratic inequality. The quadratic equation with the same sides has two different real roots $x_1$ and $x_2$, because otherwise the size of $R$ would be $0$ or $1$. The equation is $(1 - k) x^2 + 2 k \theta x + 1 - k - k \theta^2 = 0$, so
$$ x_1 + x_2 = - \frac{2 k \theta}{1 - k} \ne 0 , \qquad x_1 x_2 = 1 - \frac{k \theta^2}{1 - k} = 1 + \frac{\theta}{2} (x_1 + x_2) . $$
The roots are the ends of $R$, so they are the same for two such values $\theta \ne \theta'$. The second equation for both values gives $x_1 + x_2 = 0$, a contradiction.
:::

::: solution exr:umpt-mcnemar
The logarithm of the joint chance is, up to a term that does not depend on the parameters,
$$ X_{10} \, \theta + (X_{10} + X_{01}) \ln \frac{p_{01}}{p_{00}} + X_{11} \ln \frac{p_{11}}{p_{00}} + n \ln p_{00} , \qquad \theta = \ln \frac{p_{10}}{p_{01}} . $$
This is the model @eq:umpt-nuisance-model with $U = X_{10}$ and $T = (X_{10} + X_{01}, X_{11})$. The three parameters can be any real numbers, so $\Omega = \mathbb{R}^3$ is open. The hypothesis is $\theta = 0$. By @thm:umpt-umpu-nuisance the UMPU test is the conditional test of row (d). Given $X_{10} + X_{01} = s$ and $X_{11}$, the count $X_{10}$ is binomial with $s$ trials and the chance $\frac{p_{10}}{p_{10} + p_{01}}$, whatever $X_{11}$ is. For $\theta = 0$ this chance is $\frac12$. So the test uses only $X_{10}$ and $s$.

For $5$ and $15$ we have $s = 20$ and $P(X_{10} \le 5) = 0.0207$. The law is symmetric, and the p-value for two sides is $0.0414$. The UMPU test with the size $0.05$ rejects for $X_{10} \le 5$ and $X_{10} \ge 15$, and for $6$ and $14$ with the chance $0.116$. So it rejects the hypothesis here, without a draw.
:::

::: solution exr:umpt-rate-ratio
Let $x$ and $y$ be the counts in equal times, $n = x + y$ and $r = \lambda_1/\lambda_2$. Given $n$, $X$ is binomial with $p = \frac{r}{1 + r}$, and $r = \frac{p}{1 - p}$ is increasing in $p$. A value $p_0$ is rejected if $P_{p_0}(X \ge x) \le 0.025$ or $P_{p_0}(X \le x) \le 0.025$. Each of the two tests has at most the size $0.025$ given $n$. So the accepted values cover the true one with the chance at least $0.95$ given $n$, and also without the condition.

By @lem:umpt-monotone the two tails are strictly monotone in $p_0$ for $0 < x < n$. So the accepted values lie between $p_L$ and $p_U$ with
$$ P_{p_L}(X \ge x) = 0.025 , \qquad P_{p_U}(X \le x) = 0.025 . $$
For $x = 0$ the lower end is $0$, and for $y = 0$ the upper end for $r$ is $\infty$. For $10$ and $22$ failures a bisection gives $p_L = 0.1612$ and $p_U = 0.5001$. The interval for $r$ is $(0.192, 1.0003)$. It contains $1$, but only by a little. This agrees with the p-value $0.0501$ in the opening.
:::

::: solution exr:umpt-t-length
The length is $2 \, t_{n - 1, 0.025} \, s/\sqrt n$. The variable $V = (n - 1) s^2/\sigma^2$ has the law $\chi^2_{n - 1}$, and an integration of its density gives $E \sqrt V = \sqrt 2 \, \Gamma(\frac n2)/\Gamma(\frac{n - 1}{2})$. So the mean length is
$$ \frac{2 \, t_{n - 1, 0.025}}{\sqrt n} \, \sqrt{\frac{2}{n - 1}} \; \frac{\Gamma(\frac n2)}{\Gamma(\frac{n - 1}{2})} \, \sigma . $$
For $n = 5$ this is $2.334 \, \sigma$, and for $n = 20$ it is $0.924 \, \sigma$. For a known $\sigma$ the length is $2 \cdot 1.96 \, \sigma/\sqrt n$, which is $1.753 \, \sigma$ and $0.877 \, \sigma$. So the unknown variance costs a third of the length for five values, and $5$ percent for twenty.
:::

::: solution exr:umpt-correlation
*The model.* Let the means be $m$ and $\nu$ and the variances $\sigma^2$ and $\tau^2$. The exponent of the joint density of one pair is
$$ - \frac{1}{2 (1 - \varrho^2)} \Big( \frac{(x - m)^2}{\sigma^2} - \frac{2 \varrho (x - m)(y - \nu)}{\sigma \tau} + \frac{(y - \nu)^2}{\tau^2} \Big) . $$
Multiply out and add over the pairs. We get the model @eq:umpt-nuisance-model with
$$ U = \sum_i X_i Y_i , \quad \theta = \frac{\varrho}{\sigma \tau (1 - \varrho^2)} , \quad T = \Big( \sum_i X_i , \sum_i Y_i , \sum_i X_i^2 , \sum_i Y_i^2 \Big) . $$
The parameters of the two sums of squares are $\zeta_3 = - \frac{1}{2 \sigma^2 (1 - \varrho^2)}$ and $\zeta_4 = - \frac{1}{2 \tau^2 (1 - \varrho^2)}$. The inverse of the covariance matrix has the entries $-2 \zeta_3$ and $-2 \zeta_4$ on the diagonal and $-\theta$ outside it. It can be any positive definite matrix, so exactly the points with $\zeta_3 < 0$, $\zeta_4 < 0$ and $\theta^2 < 4 \zeta_3 \zeta_4$ occur. For each of them $(\zeta_1, \zeta_2)$ is the inverse covariance matrix times $(m, \nu)$, which can be any vector. So $\Omega$ is open. The hypothesis is $\theta = 0$.

*The law of $r$ for $\varrho = 0$.* Let $S_X = \sum_i (X_i - \bar X)^2$ and $S_Y$ in the same way. Then
$$ U = n \bar X \bar Y + r \sqrt{S_X S_Y} , $$
and $\bar X$, $\bar Y$, $S_X$, $S_Y$ are functions of $T$. The number $r$ does not change if we shift or rescale the $X_i$ or the $Y_i$ by positive factors. So for $\varrho = 0$ its law does not depend on $(m, \nu, \sigma, \tau)$. The statistic $T$ is sufficient and complete for $\varrho = 0$ by @thm:smod-full-rank-complete. By Basu's theorem (@thm:smod-basu) $r$ and $T$ are independent. If all $X_i$ are replaced by $2m - X_i$, their law stays the same and $r$ changes its sign. So the law of $r$ is symmetric about $0$. It has no atoms: $r$ is the scalar product of the two centered data vectors, divided by their lengths. The first one gives a uniform point on the unit sphere of a space with the dimension $n - 1 \ge 2$, independent of the second one. A uniform point on a sphere has no atoms in a fixed direction.

*The test.* Let $P(\lvert r \rvert > c) = \alpha$ for $\varrho = 0$, and let $\phi$ reject for $\lvert r \rvert > c$. Given $T$ this means that $U$ is outside an interval whose ends depend on $T$. By the independence $E_0(\phi \mid T) = \alpha$. By the symmetry $E_0(r \phi) = 0$ and $E_0 \, r = 0$, so
$$ E_0(U \phi \mid T) = n \bar X \bar Y \, \alpha + \sqrt{S_X S_Y} \; E_0(r \phi) = n \bar X \bar Y \, \alpha = \alpha \, E_0(U \mid T) . $$
These are the form and the conditions of row (d). By @thm:umpt-umpu-nuisance the test is UMPU.
:::

::: solution exr:umpt-two-samples
*Part 1.* Let $S_X = \sum_i (x_i - \bar x)^2 > 0$. Take
$$ M = \Big( \frac{x_i - x_1}{\sqrt{S_X}} \ (2 \le i \le m) , \ \ \frac{y_j - y_1}{\sqrt{S_X}} \ (2 \le j \le n) \Big) . $$
The shifts cancel in the differences, and $c$ cancels in the ratios. So $M$ is invariant. Let $(x, y)$ and $(x', y')$ have the same value of $M$, and let $c = \sqrt{S_{X}'/S_X}$, $a = x_1' - c x_1$ and $b = y_1' - c y_1$. Then $x_i' = x_1' + c (x_i - x_1) = c x_i + a$, and in the same way $y_j' = c y_j + b$. So the two points are on the same orbit.

*Part 2.* Remove also the null set $S_Y = 0$. The group acts on the statistic by $(\bar x, \bar y, S_X, S_Y) \mapsto (c \bar x + a, c \bar y + b, c^2 S_X, c^2 S_Y)$. The ratio $S_X/S_Y$ is invariant. If two points have the same ratio, then $c^2 = S_X'/S_X = S_Y'/S_Y$ and the shifts $a$, $b$ that fit the means give a map between them. So $S_X/S_Y$ is a maximal invariant, and so is
$$ F = \frac{S_X/(m - 1)}{S_Y/(n - 1)} . $$
The map $s(f) = \big( 0, 0, \frac{m - 1}{n - 1} f, 1 \big)$ chooses a point on each orbit. By @prop:umpt-maximal-invariant the invariant tests are the functions of $F$.

Let $\Delta = \sigma^2/\tau^2$, $a = \frac{m - 1}{2}$, $b = \frac{n - 1}{2}$ and $\kappa = \frac ab$. Then $F/\Delta$ has the law $F_{m - 1, n - 1}$, so the density of $F$ at $t > 0$ is a constant times $\Delta^{-a} \, t^{a - 1} \, (1 + \kappa t/\Delta)^{-(a + b)}$. For $\Delta < \Delta'$ the ratio of the densities is a constant times
$$ \Big( \frac{1 + \kappa t/\Delta}{1 + \kappa t/\Delta'} \Big)^{a + b} = \Big( \frac{\Delta'}{\Delta} \cdot \frac{\Delta + \kappa t}{\Delta' + \kappa t} \Big)^{a + b} , $$
which is increasing in $t$. The hypothesis is $\Delta \le 1$. By @thm:hyt-karlin-rubin the test that rejects for $F > F_{m - 1, n - 1, \alpha}$ is UMP among the invariant tests.
:::

::: solution exr:umpt-stein-slow
Let $D = D(P \Vert Q)$ and $l = \ln \frac pq$. Since $D < \infty$, $l$ is finite $P$-almost surely. For $0 \le s \le 1$ let
$$ \Lambda(s) = \ln \int p^{1 - s} q^s \, d\mu = \ln E_P \, e^{-s l} . $$
By Hölder's inequality (@thm:lsp-holder) $\Lambda \le 0$. Also $\Lambda(0) = 0$, and $\Lambda(s) \ge -s D$ by Jensen's inequality (@prop:lsp-jensen). For $s \downarrow 0$ the quotient $\frac{1 - e^{-s l}}{s}$ increases to $l$, because $s \mapsto 1 - e^{-s l}$ is concave and is $0$ at $0$. For $s = 1$ it is $1 - e^{-l}$, which is integrable under $P$. By monotone convergence $\frac1s E_P (1 - e^{-s l}) \to D$. Hence
$$ \frac{\Lambda(s)}{s} \to -D , \qquad s \downarrow 0 . $$

*If the size goes to $0$ slowly.* Let $\frac1n \ln \alpha_n \to 0$. Fix $s \in (0, 1)$, and let $L = \sum_{i \le n} l(X_i)$. By Markov's inequality for $e^{-s L}$ every $c$ has $P^n(L \le c) \le e^{s c + n \Lambda(s)}$. Choose $c = \frac1s (\ln \alpha_n - n \Lambda(s))$. Then the test that rejects $P$ for $L \le c$, and where some $p(x_i) = 0$, has at most the size $\alpha_n$. Where it accepts, the density of $Q^n$ is at most $e^{-c}$ times that of $P^n$. So $\beta_n(\alpha_n) \le e^{-c}$, and
$$ - \frac1n \ln \beta_n(\alpha_n) \ge \frac cn = \frac{1}{s} \cdot \frac{\ln \alpha_n}{n} - \frac{\Lambda(s)}{s} \to - \frac{\Lambda(s)}{s} . $$
This holds for every $s \in (0, 1)$. For $s \downarrow 0$ the lower limit of the left side is at least $D$. On the other side $\alpha_n \le \frac12$ for large $n$, so $\beta_n(\alpha_n) \ge \beta_n(\frac12)$. By @thm:umpt-stein the upper limit is at most $D$.

*If the size goes to $0$ fast.* Suppose that $\frac1n \ln \alpha_n$ does not tend to $0$. Then there are $\delta > 0$ and infinitely many $n$ with $\alpha_n \le e^{-n \delta}$. We look at these $n$ only. For $0 < s < 1$ let $R_s$ be the law with the density $r_s = p^{1 - s} q^s e^{-\Lambda(s)}$. For $0 < s < 1$ these laws are an exponential family with the statistic $-l$. So by @thm:smod-cumulants $\Lambda$ is smooth on $(0, 1)$, $\Lambda'(s)$ is the mean of $-l$ and $\Lambda''(s)$ is the variance of $l$ under $R_s$. Since $\ln \frac{r_s}{p} = - s l - \Lambda(s)$ and $\ln \frac{r_s}{q} = (1 - s) l - \Lambda(s)$, we get
$$ D(R_s \Vert P) = s \Lambda'(s) - \Lambda(s) , \qquad D(R_s \Vert Q) = -(1 - s) \Lambda'(s) - \Lambda(s) . $$

The function $\Lambda$ is convex, and its slope at $0$ is $-D$. So $\Lambda'(s) \to -D$ for $s \downarrow 0$. Hence $D(R_s \Vert P) \to 0$ and $D(R_s \Vert Q) \to D$. The derivative of $D(R_s \Vert Q)$ is $-(1 - s) \Lambda''(s)$. It is negative, because $l$ is not $P$-almost surely constant, and $R_s$ and $P$ have the same null sets. So $D(R_s \Vert Q) < D$ for every $s \in (0, 1)$. Fix $s$ with $D(R_s \Vert P) < \frac{\delta}{2}$, and choose $\eta > 0$ with $\eta < \frac{\delta}{2}$ and $D(R_s \Vert Q) + \eta < D$.

Let $B_n$ be the event that the density of $R_s^n$ is at most $e^{n (D(R_s \Vert P) + \eta)}$ times that of $P^n$ and at most $e^{n (D(R_s \Vert Q) + \eta)}$ times that of $Q^n$. By the law of large numbers $R_s^n(B_n) \to 1$. Let $\phi$ be a test with $E_{P^n} \phi \le \alpha_n$. Then
$$ E_{R_s^n} [\phi \, ; \, B_n] \le e^{n (D(R_s \Vert P) + \eta)} \, e^{-n \delta} \to 0 , $$
because the exponent is negative. So $E_{R_s^n} [1 - \phi \, ; \, B_n] \ge \frac12$ for all large $n$, and
$$ E_{Q^n} (1 - \phi) \ge e^{-n (D(R_s \Vert Q) + \eta)} \, E_{R_s^n} [1 - \phi \, ; \, B_n] \ge \tfrac12 \, e^{-n (D(R_s \Vert Q) + \eta)} . $$
Along these $n$ the upper limit of $- \frac1n \ln \beta_n(\alpha_n)$ is at most $D(R_s \Vert Q) + \eta < D$. So the sequence does not tend to $D$.

*The condition on $l$.* It is needed. Let $P$ and $Q$ be the uniform laws on $(0, 1)$ and $(0, 2)$. Then $l = \ln 2$ is constant and $D = \ln 2$. The test that accepts on a part of $(0, 1)^n$ with the volume $1 - \alpha_n$ is best, so $\beta_n(\alpha_n) = (1 - \alpha_n) 2^{-n}$. Here $- \frac1n \ln \beta_n(\alpha_n) \to D$ for every sequence $\alpha_n \to 0$, also for $\alpha_n = e^{-n}$.
:::

::: solution exr:umpt-hunt-stein
*Part 1.* By @thm:fub-tonelli $\phi_N$ is measurable, and $0 \le \phi_N \le 1$. By @thm:lsp-dense the step functions are dense in $L^1(\mathbb{R}^n)$. So the step functions with rational corners and rational values are dense too, and there are countably many, $f_1, f_2, \ldots$. For each $k$ the numbers $\int \phi_N f_k \, dx$ are bounded by $\int \lvert f_k \rvert \, dx$. A diagonal choice gives one subsequence for which they converge for every $k$. For $f \in L^1$ we have $\lvert \int \phi_N f \, dx - \int \phi_N f_k \, dx \rvert \le \int \lvert f - f_k \rvert \, dx$, so $\int \phi_N f \, dx$ converges along the subsequence too. The limit $\Lambda(f)$ is linear with $\lvert \Lambda(f) \rvert \le \int \lvert f \rvert \, dx$. By @thm:refl-l1-dual there is a bounded measurable $\phi'$ with $\Lambda(f) = \int \phi' f \, dx$ for all $f \in L^1$. For $f \ge 0$ we have $0 \le \Lambda(f) \le \int f \, dx$, so $0 \le \phi' \le 1$ almost everywhere. Change $\phi'$ on a null set, so that this holds everywhere.

*Part 2.* For $h \in \mathbb{R}$ the averages for $x + h \mathbf{1}$ and $x$ differ only near the two ends:
$$ \phi_N(x + h \mathbf{1}) - \phi_N(x) = \frac{1}{2N} \Big( \int_N^{N + h} \phi(x + s \mathbf{1}) \, ds - \int_{-N}^{-N + h} \phi(x + s \mathbf{1}) \, ds \Big) , $$
so the difference is at most $\frac{\lvert h \rvert}{N}$ in absolute value. For $f \in L^1$ a shift of the variable gives, along the subsequence,
$$ \begin{aligned} \int \phi'(x + h \mathbf{1}) f(x) \, dx &= \int \phi'(x) f(x - h \mathbf{1}) \, dx = \lim \int \phi_N(x + h \mathbf{1}) f(x) \, dx \\ &= \lim \int \phi_N(x) f(x) \, dx = \int \phi' f \, dx . \end{aligned} $$
So for each $h$ we have $\phi'(x + h \mathbf{1}) = \phi'(x)$ for almost every $x$. The null set may depend on $h$.

Use the coordinates $u = x_1$ and $v = (x_2 - x_1, \ldots, x_n - x_1)$. This linear map has the determinant $1$, and the shift changes $u$ to $u + h$ and keeps $v$. Write $\phi'(x) = g(u, v)$. By Tonelli's theorem
$$ \int \int \int \lvert g(u + h, v) - g(u, v) \rvert \, du \, dv \, dh = 0 . $$
So for almost every $v$ there is a $u$ with $g(u + h, v) = g(u, v)$ for almost every $h$. This says that $g(\cdot, v)$ is almost everywhere constant. The constant is $\bar g(v) = \int_0^1 g(u, v) \, du$, which is measurable in $v$ and in $[0, 1]$. Let $\phi''(x) = \bar g(x_2 - x_1, \ldots, x_n - x_1)$. By Tonelli's theorem $\phi'' = \phi'$ almost everywhere, and $\phi''(x + h \mathbf{1}) = \phi''(x)$ for all $x$ and $h$. Replace $\phi'$ by $\phi''$.

*Part 3.* Let $\theta \in \Theta_i$. For each $s$ the law of $X + s \mathbf{1}$ under $P_\theta$ is a law $P_{\theta'}$ with $\theta' \in \Theta_i$. So $E_\theta \, \phi(X + s \mathbf{1})$ lies between the infimum and the supremum of $E_{\theta'} \phi$ over $\theta' \in \Theta_i$. The same holds for the mean over $s$, which is $E_\theta \phi_N$ by @thm:fub-tonelli. The density $p_\theta$ is in $L^1$, so $E_\theta \phi' = \lim \int \phi_N p_\theta \, dx$ lies between the same two numbers. On $\Theta_0$ this gives $E_\theta \phi' \le \sup_{\Theta_0} E_{\theta'} \phi$. On $\Theta_1$ it gives $E_\theta \phi' \ge \inf_{\Theta_1} E_{\theta'} \phi$.
:::

::: solution exr:umpt-fisher-size
The function `Upper` gives the test with the draw for each sum $t$, and `Whole` removes the draw. So `TablePower(20, 20, p, p, test)`, where `test` returns `Whole(Upper(law, 0.05))`, is the chance of a rejection. It is $0.0010$ for $p = 0.05$, $0.0084$ for $p = 0.1$ and $0.0213$ for $p = 0.5$. On a grid with the step $0.01$ the largest value is $0.0266$, at $p = 0.32$ and $p = 0.68$. So Fisher's test without the draw uses only about half of the size $0.05$ here.
:::

::: solution exr:umpt-lean
The sum `key` is the first line of @eq:umpt-gnp-identity, and `zero` says that the conditions cancel the second part.

```lean
example {X ι : Type*} [Fintype X] [Fintype ι] (f₀ : X → ℝ) (f : ι → X → ℝ) (k : ι → ℝ)
    (φ ψ : X → ℝ) (hψ : ∀ x, 0 ≤ ψ x ∧ ψ x ≤ 1)
    (h1 : ∀ x, ∑ i, k i * f i x < f₀ x → φ x = 1)
    (h0 : ∀ x, f₀ x < ∑ i, k i * f i x → φ x = 0)
    (hc : ∀ i, ∑ x, φ x * f i x = ∑ x, ψ x * f i x) :
    ∑ x, ψ x * f₀ x ≤ ∑ x, φ x * f₀ x := by
  have key : 0 ≤ ∑ x, (φ x - ψ x) * (f₀ x - ∑ i, k i * f i x) := by
    refine Finset.sum_nonneg fun x _ => ?_
    rcases lt_trichotomy (∑ i, k i * f i x) (f₀ x) with h | h | h
    · rw [h1 x h]; nlinarith [(hψ x).2]
    · rw [h]; simp
    · rw [h0 x h]; nlinarith [(hψ x).1]
  have zero : ∑ x, (φ x - ψ x) * ∑ i, k i * f i x = 0 := by
    have e : ∀ x, (φ x - ψ x) * ∑ i, k i * f i x
        = ∑ i, k i * (φ x * f i x - ψ x * f i x) := by
      intro x; rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun i _ => by ring
    simp only [e]
    rw [Finset.sum_comm]
    refine Finset.sum_eq_zero fun i _ => ?_
    rw [← Finset.mul_sum, Finset.sum_sub_distrib, hc i, sub_self, mul_zero]
  simp only [mul_sub, sub_mul, Finset.sum_sub_distrib] at key zero
  linarith
```
:::
