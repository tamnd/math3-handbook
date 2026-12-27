---
title: Solutions
---

## Check yourself

::: answer chk:mltp-opening
1. We need $1 - 0.95^m > 0.5$, so $m > \frac{\ln 0.5}{\ln 0.95} = 13.51$. From $14$ tests on.
2. All of them. The share is $1$ whenever there is a result.
3. Those with $p_i \le \frac{0.05}{1000} = 0.00005$.
:::

::: answer chk:mltp-closed
1. The sets that contain $1$ are given by the subsets of $\{2, 3, 4\}$. So $2^3 = 8$ tests must reject.
2. No law satisfies both hypotheses, so the test of the intersection may always reject. Then the closure rejects each $H_i$ exactly when its own test with the level $\alpha$ does. The second test costs nothing here.
3. For the claim $\min_{i \in I} p_i = p_l$ with the least index $l$ of $I$.
:::

::: answer chk:mltp-simes
1. The region where the smaller value is at most $\frac{\alpha}{2}$ has the area $1 - (1 - \frac{\alpha}{2})^2 = \alpha - \frac{\alpha^2}{4}$. The square where both values lie in $(\frac{\alpha}{2}, \alpha]$ adds $\frac{\alpha^2}{4}$. The sum is $\alpha$, as in the theorem.
2. Bonferroni's test does not: $0.012 > \frac{0.05}{6} = 0.0083$. The test of Simes does: for $k = 3$ we have $0.024 \le \frac{3 \cdot 0.05}{6} = 0.025$.
3. Then $p_{(1)} = p_{(2)} = U$, and the event says $U \le \frac{\alpha}{2}$ or $U \le \alpha$. Its chance is $\alpha$.
:::

::: answer chk:mltp-bh
1. For $k = 3$ we have $0.04 \le 0.05$, so the rule rejects all three. Holm's procedure rejects only the first, because $0.03 > 0.025$.
2. The rate is a mean over many studies. In this study more than four of the $40$ results can be false.
3. To compute the mean of $\mathbf{1}\{p_i \le \frac{q R_i}{m}\}$, given $R_i$. The number $R_i$ depends on the other p-values only.
:::

::: answer chk:mltp-dependence
1. Yes. Given $p_i = u$ all values are $u$, so $h(u)$ is $1$ if $(u, \ldots, u) \in D$ and $0$ otherwise. This is nondecreasing for an increasing $D$. The rule rejects all hypotheses if $U \le q$, and otherwise none. So the rate is $q$.
2. Here $s_3 = \frac{11}{6}$, and the numbers are $\frac{0.05 k}{3 s_3}$, so $0.0091$, $0.0182$ and $0.0273$.
3. The p-value $p_i$ is not a monotone function of $X_i$. If $p_i$ is given, $X_i$ is one of two values $\pm x$. Also, an increasing set of p-values is not a monotone set of values of $X$.
:::

::: answer chk:mltp-storey
1. Here $\hat\pi = \frac{1 + m}{m (1 - \lambda)}$, so the level is $\frac{q \, m (1 - \lambda)}{m + 1}$. This is less than $q$.
2. It is $0.05 \cdot (1 - \frac12) = 0.025$.
3. For $\lambda$ near $0$ almost all p-values are above $\lambda$, also those of false hypotheses. The estimate is near $\frac{m + 1}{m}$, and nothing is gained. For $\lambda$ near $1$ few p-values are above $\lambda$, so the estimate has a large scatter, and the added term $\frac{1}{m (1 - \lambda)}$ is large.
:::

::: answer chk:mltp-two-groups
1. By Bayes' rule $Q(z) = \frac{\pi_0 (1 - F_0(z))}{P(T_i \ge z)}$, and the denominator is at most $1$.
2. It is $\frac{0.95 \, f_0(3)}{0.95 \, f_0(3) + 0.05 \, f_1(3)} = 0.174$.
3. $E V = E \sum_i \delta_i \, \ell(T_i) \le 0.2 \, E \sum_i \delta_i = 0.2 \, E R$. It is not the best rule for $q = 0.2$: by @thm:mltp-local-fdr that rule has a cut $c > 0.2$ of the local rate.
:::

::: answer chk:mltp-sparse
1. $a = \sqrt{2 \ln 10^6} = 5.257$. The mean number is $10^6 (1 - \Phi(5.257)) = 0.073$.
2. $\rho(0.6) = 0.1$ and $(1 - \sqrt{0.4})^2 = 0.135$. So $0.1 < r < 0.135$.
3. The term is $\frac{11 - 12.5}{\sqrt{250 \cdot 0.05 \cdot 0.95}} = -0.435$. There are fewer small p-values than expected, so this cut gives no sign of an effect.
:::

::: answer chk:mltp-intervals
1. Here $R = m$, so the level is $1 - q$.
2. Yes. $R = k$ always.
3. For $\theta = 3$ the interval is wrong if $X < 1.04$ or $X > 4.96$. The values $X < 1.04$ are almost never reported. So about half of the errors are lost by the choice, but only $15$ percent of all intervals.
:::

::: answer chk:mltp-computing
1. The products are $3 \cdot 0.01 = 0.03$, $\frac32 \cdot 0.03 = 0.045$ and $0.04$. The minimum from the right gives $0.03$, $0.04$, $0.04$.
2. The products are $\frac{15}{6} \cdot 0.0278 = 0.0695$ and $\frac{15}{7} \cdot 0.0298 = 0.0639$. The adjusted value for $k = 6$ is the minimum over all $k \ge 6$, so it is $0.0639$ too.
3. The theorem bounds the mean of $\frac{V}{\max(R, 1)}$, not $P(V \ge 1)$. The two are equal only if the proportion is always $0$ or $1$, for example if all hypotheses are true.
:::

## Exercises

::: solution exr:mltp-by-hand
- Bonferroni: the cut is $\frac{0.05}{6} = 0.0083$. One hypothesis, with $0.002$.
- Holm: $0.002 \le 0.0083$, but $0.011 > \frac{0.05}{5} = 0.01$. One.
- Hochberg: the numbers are $0.0083$, $0.01$, $0.0125$, $0.0167$, $0.025$, $0.05$. From the top: $0.6 > 0.05$, $0.030 > 0.025$, $0.021 > 0.0167$, and $0.012 \le 0.0125$. Three.
- Benjamini-Hochberg: the numbers are $0.0083 k$. Since $0.6 > 0.05$ and $0.030 \le 0.0417$, it rejects five.
- Benjamini-Yekutieli: $s_6 = 2.45$, and the numbers are $0.0034 k$, so $0.0034$, $0.0068$, $0.0102$, $0.0136$, $0.0170$, $0.0204$. Only $0.002$ is at most its number, since $0.011$, $0.012$, $0.021$, $0.030$ and $0.6$ are above theirs. One.
:::

::: solution exr:mltp-many-true
1. $1 - 0.95^m > 0.9$ holds for $m > \frac{\ln 0.1}{\ln 0.95} = 44.89$. So from $45$ tests on.
2. We need $(1 - \alpha')^{100} = 0.95$, so $\alpha' = 1 - 0.95^{1/100} = 0.000513$. Bonferroni's number $0.0005$ is a little smaller, and it needs no independence.
:::

::: solution exr:mltp-all-true
Every rejected hypothesis is true, so $V = R$. The proportion $\frac{V}{\max(R, 1)}$ is $1$ for $R \ge 1$ and $0$ for $R = 0$. So it is equal to $\mathbf{1}\{V \ge 1\}$, and its mean is $P(V \ge 1)$.
:::

::: solution exr:mltp-coin
If the rule rejects, then $R = m$ and $V = m_0$. So the false discovery rate is $\frac{q \, m_0}{m}$, the same as in @thm:mltp-bh. The family-wise error rate is $q$ if $m_0 \ge 1$, and $0$ otherwise. So a useless rule can control both rates. An error rate limits the errors, but it does not say that a rule finds anything.
:::

::: solution exr:mltp-closure-simes
The tests reject under these conditions:

- $\{i\}$: $p_i \le \alpha$;
- $\{1, 2\}$: $p_1 \le \frac{\alpha}{2}$ or $p_2 \le \alpha$;
- $\{i, 3\}$ for $i = 1, 2$: $p_i \le \frac{\alpha}{2}$ or $p_3 \le \alpha$;
- $\{1, 2, 3\}$: $p_1 \le \frac{\alpha}{3}$ or $p_2 \le \frac{2 \alpha}{3}$ or $p_3 \le \alpha$.

If $p_3 \le \alpha$, all tests reject, and the closure rejects all three hypotheses. Let $p_3 > \alpha$. Then $H_3$ is not rejected. For $H_2$ the set $\{2, 3\}$ needs $p_2 \le \frac{\alpha}{2}$, and then the other three tests reject too. So $H_2$ is rejected exactly for $p_2 \le \frac{\alpha}{2}$. For $H_1$ the set $\{1, 3\}$ needs $p_1 \le \frac{\alpha}{2}$, and then $\{1\}$ and $\{1, 2\}$ reject. So $H_1$ is rejected exactly if $p_1 \le \frac{\alpha}{2}$, and $p_1 \le \frac{\alpha}{3}$ or $p_2 \le \frac{2 \alpha}{3}$.

Hochberg's procedure rejects all three for $p_3 \le \alpha$, otherwise $H_1$ and $H_2$ for $p_2 \le \frac{\alpha}{2}$, otherwise $H_1$ for $p_1 \le \frac{\alpha}{3}$. So the closure rejects everything that Hochberg's procedure rejects. It rejects more, namely $H_1$, exactly if
$$ \frac{\alpha}{3} < p_1 \le \frac{\alpha}{2} < p_2 \le \frac{2 \alpha}{3} \quad \text{and} \quad p_3 > \alpha . $$
:::

::: solution exr:mltp-opposite
Both hypotheses are true, so by @exr:mltp-all-true the rate is the chance of a rejection. The rule rejects if the smaller value is at most $\frac{q}{2}$ or the larger one is at most $q$.

The smaller value is at most $\frac{q}{2}$ for $p_1 \le \frac{q}{2}$ and for $p_1 \ge 1 - \frac{q}{2}$, with the chance $q$. The larger value is at most $q$ for $1 - q \le p_1 \le q$. This is possible for $q \ge \frac12$, with the chance $2 q - 1$. The two events have no common value of $p_1$ as long as $1 - q > \frac{q}{2}$, so for $q < \frac23$. For $q \ge \frac23$ they cover $[0, 1]$. So the rate is
$$ \begin{cases} q & \text{for } q \le \frac12 , \\ 3 q - 1 & \text{for } \frac12 \le q \le \frac23 , \\ 1 & \text{for } q \ge \frac23 . \end{cases} $$

The quotient of the rate and $q$ is $1$, then $3 - \frac1q$, then $\frac1q$. It is largest at $q = \frac23$, with the value $\frac32$. This is $s_2$, so the bound $\alpha s_2$ of @prop:mltp-simes-worst is attained for $\alpha = \frac23$.
:::

::: solution exr:mltp-two-tests
For $\mu = 0$ both hypotheses are true and $p_1 = p_2$ is uniform. The rule rejects both for $p_1 \le q$, and otherwise none. So the proportion is $1$ with the chance $q$ and $0$ otherwise, and the rate is $q$.

For $\mu > 0$ only $H_1$ is true, and $p_2 < p_1$. If $p_1 \le q$, both are rejected, and the proportion is $\frac12$. If $p_1 > q$, then at most $H_2$ is rejected, and the proportion is $0$. So it is $\frac12$ with the chance $q$ and $0$ otherwise, and the rate is $\frac{q}{2} = \frac{q m_0}{m}$. The law is the same for every $\mu > 0$, and it does not go to the law for $\mu = 0$ when $\mu \downarrow 0$.
:::

::: solution exr:mltp-storey-bias
For a valid p-value $P(p_i > \lambda) \ge 1 - \lambda$. So the mean number of p-values above $\lambda$ is at least $m_0 (1 - \lambda)$, and
$$ E \hat\pi \ge \frac{1 + m_0 (1 - \lambda)}{m (1 - \lambda)} = \frac{m_0}{m} + \frac{1}{m (1 - \lambda)} > \frac{m_0}{m} . $$
In the second case the mean number is exactly $m_0 (1 - \lambda) + (m - m_0) \, \varepsilon$. The difference is
$$ E \hat\pi - \frac{m_0}{m} = \frac{1 + (m - m_0) \, \varepsilon}{m (1 - \lambda)} . $$
It comes from the added $1$ and from the false hypotheses with large p-values.
:::

::: solution exr:mltp-largest
The interval contains $0$ exactly if the largest estimate lies in $[-1.96, 1.96]$. Its chance is $0.975^{20} - 0.025^{20} = 0.603$, far below $0.95$.

The rule chooses one parameter always, so it is simple and $R = 1$. The interval has the level $1 - \frac{0.05}{20} = 0.9975$, and its half width is $z_{0.00125} = 3.023$. It contains $0$ with the chance $0.99875^{20} - 0.00125^{20} = 0.975$. So the false coverage rate is $0.025$, below $q = 0.05$. The errors at the lower end almost never happen for the largest estimate.
:::

::: solution exr:mltp-window
The mean number of true hypotheses in the window is at most $10{,}000 \cdot P(2.9 \le Z \le 3.1) = 8.98$. So the estimate is $\frac{8.98}{48} = 0.187$. It is cautious, because it counts all $10{,}000$ hypotheses as true, so it uses $\pi_0 \le 1$.

In the model $\ell(3) = 0.174$. The factor $0.95$ alone turns $0.187$ into $0.178$. The rest of the difference comes from the number $48$, where the model has the mean $48.4$, and from the width of the window.
:::

::: solution exr:mltp-normal-simes
*Control.* Let $m_0 \ge 1$. The vector $(X_i)_{i \in I_0}$ is normal, with variances $1$ and nonnegative covariances. We look at these $m_0$ hypotheses only; all are true. Their p-values are valid, because $\mu_i \le 0$ gives
$$ P(p_i \le t) = P(X_i \ge z_t) = 1 - \Phi(z_t - \mu_i) \le t . $$
By @prop:mltp-gaussian-prds they have positive regression dependence. By @thm:mltp-prds, for $m_0$ hypotheses and the level $q = \alpha$, the rate of @alg:mltp-bh is at most $\alpha$. All hypotheses are true, so this rate is the chance that the algorithm rejects something (@exr:mltp-all-true). This happens exactly if $p^0_{(j)} \le \frac{j \alpha}{m_0}$ for some $j$. So @eq:mltp-simes-true holds, and @prop:mltp-hochberg gives the control.

*Failure.* Let $m = 2$, $\mu = 0$ and $\Sigma_{12} = -1$, so $X_2 = -X_1$ and $p_2 = 1 - p_1$. For $m = 2$ Hochberg's critical numbers $\frac{\alpha}{2}$ and $\alpha$ are those of @alg:mltp-bh with $q = \alpha$. By @exr:mltp-opposite the family-wise error rate is $3 \alpha - 1$ for $\frac12 < \alpha < \frac23$, and this is larger than $\alpha$.

It can also fail at a usual level. In general the chance of a rejection for $\mu = 0$ is
$$ \alpha - P \big( p_1, p_2 \le \tfrac{\alpha}{2} \big) + P \big( \tfrac{\alpha}{2} < p_1, p_2 \le \alpha \big) . $$
For $\Sigma_{12} = -0.5$ and $\alpha = 0.05$ the two chances are $0.0000046$ and $0.0000302$ by numerical integration. So the rate is above $0.05$, but only by $0.00003$.
:::

::: solution exr:mltp-best-cut
*Part 1.* The p-values are independent with the distribution function
$$ G(t) = \pi_0 t + (1 - \pi_0) \, G_1(t) , \qquad G_1(t) = 1 - \Phi(z_t - \mu) . $$
For $0 < t < 1$ the derivative of $G_1$ is $\exp(\mu z_t - \frac{\mu^2}{2})$. It decreases strictly from $\infty$ to $0$. So $G$ is strictly concave with $G(0) = 0$. Hence $\frac{G(t)}{t}$ is continuous and strictly decreasing, from $\infty$ at $0$ to $G(1) = 1$. Since $\frac1q > 1$, there is exactly one $t^* \in (0, 1)$ with $\frac{t^*}{G(t^*)} = q$. Moreover $t < q G(t)$ for $0 < t < t^*$ and $t > q G(t)$ for $t > t^*$.

Let $N(t)$ be the number of p-values that are at most $t$, and $G_m(t) = \frac1m \max(N(t), 1)$. Let $T_m = \frac{q}{m} \max(R, 1)$ be the cut. We claim that $T_m$ is the largest $t \in [0, 1]$ with $t \le q G_m(t)$.

- At $t = T_m$ this holds, since $N(T_m) \ge R$.
- Let $t \le q G_m(t)$ and $n = N(t)$. If $n = 0$, then $t \le \frac{q}{m} \le T_m$. If $n \ge 1$, then $p_{(n)} \le t \le \frac{q n}{m}$. So $n \le R$ and $t \le \frac{q R}{m} \le T_m$.

By @thm:desc-glivenko-cantelli, and since $0 \le G_m - \frac{N}{m} \le \frac1m$, almost surely $\sup_t \lvert G_m(t) - G(t) \rvert \to 0$. Let $0 < \delta < \min(t^*, 1 - t^*)$. The continuous function $t - q G(t)$ is positive on $[t^* + \delta, 1]$, so it has a positive minimum there. Hence for large $m$ no $t \ge t^* + \delta$ has $t \le q G_m(t)$, and $T_m < t^* + \delta$. At $t = t^* - \delta$ we have $t < q G(t)$, so $t < q G_m(t)$ for large $m$, and $T_m \ge t^* - \delta$. Since $\delta$ is arbitrary, $T_m \to t^*$ almost surely.

*Part 2.* The rule "reject if $p_i \le t$" has $E V = m \pi_0 t$ and $E R = m G(t)$. For $t = t^*$ the marginal rate is $\pi_0 \cdot \frac{t^*}{G(t^*)} = \pi_0 q$.

The local rate is
$$ \ell(x) = \Big( 1 + \frac{1 - \pi_0}{\pi_0} \, e^{\mu x - \mu^2 / 2} \Big)^{-1} . $$
It is continuous and strictly decreasing in $x$, from $1$ to $0$. So $P(\ell(T_1) < \pi_0 q) > 0$, and @thm:mltp-local-fdr holds with $\pi_0 q$ in place of $q$, because $0 < \pi_0 q < \pi_0$. The best rule there rejects for $\ell(T_i) < c$. The event $\ell(T_i) = c$ has the chance $0$. If $c < 1$, the rule rejects for $p_i < t$ with some $t \in (0, 1)$. If $c = 1$, it rejects everything, which is the case $t = 1$. Its marginal rate is $\pi_0 \frac{t}{G(t)} = \pi_0 q$. But $\frac{t}{G(t)}$ is strictly increasing, so $t = t^*$. Up to an event of the chance $0$ the best rule is our rule.

In @ex:mltp-two-groups with $q = 0.05$ the cut $t^* = 0.0013$ belongs to $T_i \ge 3.011$. Of $10{,}000$ hypotheses it rejects on average $260$, and $12.4$ of them are true. This is the share $0.0475 = 0.95 \cdot 0.05$.
:::

::: solution exr:mltp-dense
*Part 1.* Write $a = a_m$ and $c = c_m$, so $\Phi(c_m)^m = 1 - \alpha$. (The number $c$ of the exercise appears only in $a_m \to 0$ here.) Then $\Phi(c_m) \to 1$, so $c_m \to \infty$. From $m \ln \Phi(c_m) = \ln(1 - \alpha)$ and $\frac{\ln(1 - x)}{-x} \to 1$ for $x \to 0$ we get
$$ m \, (1 - \Phi(c_m)) \to - \ln(1 - \alpha) . $$
As in the proof of @prop:mltp-max-test, $c_m \le \sqrt{2 \ln m}$ for large $m$. So $a_m c_m \to 0$.

The power is $1 - \Phi(c_m - a_m)^m$. We show that $\frac{1 - \Phi(c_m - a_m)}{1 - \Phi(c_m)} \to 1$. The quotient is at least $1$. For the upper bound let $\varphi_0$ be the density of $N(0, 1)$. The density of $N(a, 1)$ is $\varphi_0(y) \, e^{a y - a^2/2}$, so
$$ \begin{aligned} 1 - \Phi(c - a) &= \int_c^{2c} \varphi_0(y) \, e^{a y - a^2 / 2} \, dy + 1 - \Phi(2 c - a) \\ &\le e^{2 a c} \, (1 - \Phi(c)) + 1 - \Phi(2 c - a) . \end{aligned} $$
For $h \ge 0$ and $y \ge c$ we have $\varphi_0(y + h) \le e^{-c h} \varphi_0(y)$, so $1 - \Phi(c + h) \le e^{-c h} (1 - \Phi(c))$. For large $m$ we have $c - a \ge \frac{c}{2}$, so with $h = \frac{c}{2}$ the last term is at most $e^{-c^2 / 2} (1 - \Phi(c))$. Hence the quotient is at most $e^{2 a c} + e^{-c^2/2} \to 1$.

So $m (1 - \Phi(c_m - a_m)) \to - \ln (1 - \alpha)$. Therefore $\Phi(c_m - a_m)^m \to 1 - \alpha$, and the power goes to $\alpha$.

*Part 2.* Write $X_i = Z_i + a_m$ with independent standard normal $Z_i$. Under $H_1$ we have $m a_m^2 = c \sqrt m$, so
$$ \frac{\sum X_i^2 - m}{\sqrt{2 m}} = \frac{\sum (Z_i^2 - 1)}{\sqrt{2 m}} + \frac{2 a_m \sum Z_i}{\sqrt{2 m}} + \frac{c}{\sqrt 2} . $$
The $Z_i^2$ have the mean $1$ and the variance $2$. By @thm:chf-clt the first term goes to $N(0, 1)$ in law. The second term has the mean $0$ and the variance $2 a_m^2 \to 0$, so it goes to $0$ in probability (@thm:chebyshev-inequality). By @thm:wconv-slutsky the left side goes in law to $Z + \frac{c}{\sqrt 2}$ with $Z \sim N(0, 1)$. The test rejects if it is above $z_\alpha$. So the power goes to
$$ P \Big( Z > z_\alpha - \frac{c}{\sqrt 2} \Big) = \Phi \Big( \frac{c}{\sqrt 2} - z_\alpha \Big) . $$
Under $H_0$ the last two terms are absent, and the size goes to $P(Z > z_\alpha) = \alpha$.

For $\alpha = 0.05$ and $c = 3$ the limit is $0.683$. Each effect is too small for the maximum, but together they are visible.
:::

::: solution exr:mltp-criticism
Let $L = \ln m$. The maximum over no index is $0$. The null case is about all cuts at once, the other case about one good cut.

*Under $H_0$.* The p-values are independent and uniform. For $0 \le t \le \frac12$ let
$$ Y(t) = \frac{N(t) - m t}{1 - t} = m - \frac{m - N(t)}{1 - t} , $$
and let $\mathcal{F}_t$ be the σ-algebra of all $\min(p_i, t)$ and all events $\{p_i \le t\}$. Given $\mathcal{F}_t$, each p-value above $t$ is uniform on $(t, 1)$. For $t < t'$ the mean number above $t'$ is therefore $(m - N(t)) \frac{1 - t'}{1 - t}$. So $Y$ is a martingale. Its second moment is
$$ E \, Y(t)^2 = \frac{m t (1 - t)}{(1 - t)^2} = \frac{m t}{1 - t} . $$

Let $i$ be an index in @eq:mltp-criticism and $t = p_{(i)}$. Then $i \le N(t)$, and the term of $i$ is at most
$$ \frac{N(t) - m t}{\sqrt{m t (1 - t)}} = \frac{\sqrt{1 - t} \; Y(t)}{\sqrt{m t}} \le \frac{\lvert Y(t) \rvert}{\sqrt{m t}} . $$
With a chance of at most $m \cdot \frac{1}{m L} = \frac1L$ some p-value is below $\frac{1}{m L}$. Otherwise all cuts $t$ in question lie in $[\frac{1}{m L}, \frac12]$. We cover this interval by the blocks $[s, 2s]$ with $2 s = 2^{-k}$, $k = 1, \ldots, K$, where $K$ is the least number with $2^{-K - 1} \le \frac{1}{m L}$. Then $K \le 1 + \log_2(m L)$, and this is at most $3 L$ for large $m$.

Take one block. If the bound above is larger than $L$ for some $t \in [s, 2 s]$, then $\lvert Y(t) \rvert > L \sqrt{m s}$ for this $t$. The process $Y^2$ is a submartingale. By @thm:mart-doob-maximal on finite grids in $[s, 2s]$ that contain $2 s$, and by the continuity of $Y$ from the right, the chance of this is at most
$$ \frac{E \, Y(2 s)^2}{L^2 m s} = \frac{2}{(1 - 2 s) L^2} \le \frac{4}{L^2} . $$
Together $P_0(\mathrm{HC}^* > L) \le \frac1L + 3 L \cdot \frac{4}{L^2} = \frac{13}{L} \to 0$.

*Under $H_1$: one cut.* Let $s = \min(4 r, 1)$, $v = \sqrt{2 s L}$ and $t = 1 - \Phi(v) < \frac12$. So $N(t)$ is the number of the $X_i \ge v$. Suppose $N(t) > m t$, and put $i = N(t) \ge 1$. Then $0 < p_{(i)} \le t$. For $b > t$ the function $x \mapsto \frac{b - x}{\sqrt{x (1 - x)}}$ is decreasing on $(0, t]$. With $b = \frac{i}{m}$ we get
$$ \mathrm{HC}^* \ge \frac{N(t) - m t}{\sqrt{m t (1 - t)}} \ge \frac{N(t) - m t}{\sqrt{m t}} . $$

*Sizes.* For fixed $u > 0$ and $x = \sqrt{2 u L}$ we have $1 - \Phi(x) \le \frac{\varphi_0(x)}{x}$ by @prop:brown-gaussian-tail, and $1 - \Phi(x) \ge \varphi_0(x + 1)$ from the interval $[x, x + 1]$. Here $\varphi_0(x) = \frac{m^{-u}}{\sqrt{2 \pi}}$, and $\varphi_0(x + 1) = \varphi_0(x) \, e^{-x - 1/2}$ with $\frac{x}{L} \to 0$. So
$$ 1 - \Phi(\sqrt{2 u L}) = m^{-u + o(1)} . $$
In particular $t = m^{-s + o(1)}$. Let $d = \max(\sqrt s - \sqrt r, 0)$ and
$$ D = E_1 N(t) - m t = m^{1 - \beta} \big( \Phi(a - v) - t \big) , \qquad a - v = (\sqrt r - \sqrt s) \sqrt{2 L} . $$
We claim $\Phi(a - v) - t = m^{-d^2 + o(1)}$.

- For $r < 1$ we have $d > 0$, so $\Phi(a - v) = m^{-d^2 + o(1)}$. Also $d < \sqrt s$, so $t$ is of a smaller order.
- For $r \ge 1$ we have $s = 1$ and $d = 0$. Then $\Phi(a - v) \ge \frac12$ and $t \to 0$.

So $D = m^{A + o(1)}$ and $\frac{D}{\sqrt{m t}} = m^{B + o(1)}$ with
$$ A = 1 - \beta - d^2 , \qquad 2 B = 1 - 2 \beta + s - 2 d^2 . $$

*Both exponents are positive.* The function $\rho$ is increasing with $\rho(\frac34) = \frac14$.

- Let $r < \frac14$. Then $s = 4 r$ and $d^2 = r$. From $\rho(\beta) < r < \frac14$ we get $\beta < \frac34$, so $\rho(\beta) = \beta - \frac12$. Hence $2 B = 1 - 2 \beta + 2 r > 0$, and $A = 1 - \beta - r > \frac14 - r > 0$.
- Let $r \ge \frac14$. Then $s = 1$ and $B = A = 1 - \beta - d^2$ with $d = \max(1 - \sqrt r, 0)$. This is positive exactly if $\sqrt r > 1 - \sqrt{1 - \beta}$. For $\beta > \frac34$ this is the hypothesis $r > \rho(\beta)$. For $\beta < \frac34$ the right side is less than $\frac12 \le \sqrt r$. For $\beta = \frac34$ it is $\frac12$, and the hypothesis is $r > \frac14$.

*End.* $N(t)$ is a sum of independent indicators, so its variance is at most its mean $m t + D$. By @thm:chebyshev-inequality
$$ P_1 \Big( N(t) - m t \le \frac D2 \Big) \le \frac{4 (m t + D)}{D^2} = \frac{4 m t}{D^2} + \frac4D \to 0 , $$
because $A > 0$ and $B > 0$. Otherwise $\mathrm{HC}^* \ge \frac{D}{2 \sqrt{m t}} = m^{B + o(1)}$, and this is larger than $L = \ln m$ for large $m$. So the test rejects with a chance that goes to $1$.
:::

::: solution exr:mltp-factor
In the limit $m \to \infty$ the share of the p-values up to a cut is a function of $Z$ only. For each value $Z = z$ the program finds the largest cut $t$ at which $t$ is $q$ times this share, takes the share of true hypotheses among the results, and integrates over $z$. The groups are

```go
groups := []Group{
    {0.96, 0, 0.3, true},
    {0.01, 2.4, -0.3, false},
    {0.03, 4.4, -0.72, false},
}
```

Then `LimitRate(groups, 0.01, 20)` gives $0.0116$, and the result with half as many steps in the integral agrees in all these digits. So for large $m$ the rate is above $0.01$, as in Section 9.5.

For $m = 1000$ the groups have $960$, $10$ and $30$ tests. `SimulateFactor` with $20{,}000$ studies and the seed $1$ gives the rate $0.0100$ with the standard error $0.0003$. So no excess is visible for $m = 1000$. The simulation does not contradict the theorem, which is about large $m$.
:::

::: solution exr:mltp-lean
If `I₀` is empty, the event is empty. Otherwise the event is contained in `φ I₀`, because the condition holds for `I = I₀`.

```lean
example {Ω ι : Type*} [MeasurableSpace Ω] (P : MeasureTheory.Measure Ω)
    (α : ENNReal) (I₀ : Finset ι) (φ : Finset ι → Set Ω)
    (h : I₀.Nonempty → P (φ I₀) ≤ α) :
    P {ω | ∃ i ∈ I₀, ∀ I : Finset ι, i ∈ I → ω ∈ φ I} ≤ α := by
  rcases I₀.eq_empty_or_nonempty with h₀ | h₀
  · simp [h₀]
  · refine (MeasureTheory.measure_mono ?_).trans (h h₀)
    rintro ω ⟨i, hi, hφ⟩
    exact hφ I₀ hi
```
:::
