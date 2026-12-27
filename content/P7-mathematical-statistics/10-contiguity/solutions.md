---
title: Solutions
---

## Check yourself

::: answer chk:cgla-opening
1. $\Phi(1 - 1.6449) = \Phi(-0.6449) = 0.2595$.
2. For $2h = z_{0.05}$, so $h = 0.8224$.
3. In the first case $h = n^{1/4} \to \infty$, and the power goes to $1$. In the second case $h = 1/\sqrt n \to 0$, and the power goes to the size $0.05$.
:::

::: answer chk:cgla-experiments
1. The laws themselves do not change with $n$ and have the same null sets, so they are mutually contiguous. For the samples the affinity is $\rho^n$ with a fixed $\rho < 1$. So $d_{TV}(P_n^n, Q_n^n) \to 1$. Then there are sets $A_n$ with $P_n^n(A_n) \to 0$ and $Q_n^n(A_n) \to 1$, and no direction is contiguous.
2. We have $\frac{dQ}{dP} = \frac12$ on $(0, 1)$, so $E_P \frac{dQ}{dP} = \frac12$. The other ratio is $\frac{dP}{dQ} = 2$ on $(0, 1)$ and $0$ on $(1, 2)$, so $E_Q \frac{dP}{dQ} = 1$.
3. Yes. If $P_n(A_n) \to 0$, then $Q_n(A_n) \to 0$, and so $R_n(A_n) \to 0$.
:::

::: answer chk:cgla-first-lemma
1. $E V = 1$, so $Q_n$ is contiguous to $P_n$. But $P(V > 0) = \frac12$, so $P_n$ is not contiguous to $Q_n$.
2. $E V = e^{-1 + 1/2} = 0.6065$. The lost mass is $1 - 0.6065 = 0.3935$.
3. In $P(U = 0) = 0$. It gives the uniform integrability of the $L_n$ and the limit $E_{P_n} L_n \to 1$.
:::

::: answer chk:cgla-third-lemma
1. The covariance is $\tau = \frac12 \cdot 1 \cdot 2 = 1$. The mean $-2$ is $-\frac12 \cdot 4$, so @cor:cgla-shift applies, and the limit law is $N(1, 1)$.
2. $P(N(0.3989 \, h, \frac14) > 0) = \Phi(0.7979 \, h)$.
3. Then $E V < 1$, and $R$ is not a probability law. A part of the mass of $Q_n$ lies where the $P_n$-chance goes to $0$. The limit law under $P_n$ does not know what $X_n$ does there.
:::

::: answer chk:cgla-dqm
1. $H^2 = 2 - (2 + t) e^{-t/2} = 2 - (2 + t) \big( 1 - \frac t2 + \frac{t^2}{8} \big) + O(t^3) = \frac{t^2}{4} + O(t^3)$ for $t > 0$. This is @eq:cgla-hellinger with $I = 1$.
2. No. At $\theta_0 = 0$ heads have the chance $0$, and at $h$ they have the chance $h^2$. This is not $o(h^2)$, so @eq:cgla-new-mass fails.
3. The score is $2 s_{\theta_0}$, since $2 \eta \, s_{\theta_0}$ takes the place of $h \, s_{\theta_0}$ in @eq:cgla-dqm.
:::

::: answer chk:cgla-lan
1. The logarithm of the ratio is $h \Delta_n - \frac12 h^2$ with $\Delta_n = \sqrt n \, (\bar X - \theta_0)$ and $I = 1$. For $h_n = h$ the error is $0$.
2. Then $h^{\mathsf T} \Delta_n$ has the variance $0$, and the ratio goes to $1$ in probability. Also $n H^2 \to 0$ by @eq:cgla-hellinger. So the total variation distance of the samples goes to $0$ by @prop:cgla-products.
3. In step 2. The mean of $W_{n1}$ is $-H^2$, and $H^2$ contains the mass of $q_n$ outside $\{p > 0\}$.
:::

::: answer chk:cgla-power
1. $1/(\frac12)^2 = 4$ times.
2. For the Laplace law $1.5/2 = 0.75$, and for the uniform law $1/\frac13 = 3$.
3. Condition 2 of @lem:cgla-sample-sizes speaks about parameters $\theta_n$ that change with $n$. A separate bound for each fixed $\theta$ says nothing about $R_n$ under $\theta_n$.
:::

::: answer chk:cgla-representation
1. The mean of $\frac n2$ data has the law $N(\frac{h}{\sqrt n}, \frac2n)$. So $L_h = N(h, 2)$, and a kernel is $\kappa(x, \cdot) = N(x, 1)$.
2. $\kappa(x, \cdot) = N(0, 1)$ for every $x$. In the limit $T_n$ is pure noise and says nothing about $h$.
3. In $X = I^{-1} \Delta$. If $I$ is singular, there is no law $N(h, I^{-1})$.
:::

::: answer chk:cgla-test-bounds
1. The first diagonal entry of $I^{-1}$ is $1/(1 - \rho^2)$. So the bound is $\Phi(h_1 \sqrt{1 - \rho^2} - z_\alpha)$. If $\theta_2$ is known, it is $\Phi(h_1 - z_\alpha)$. The unknown $\theta_2$ costs the factor $1/(1 - \rho^2)$ in the number of data.
2. Now only $\pi(0) \le \alpha$ is given in the proof. The Neyman-Pearson lemma for $0$ against $h$ gives $\Phi(\sqrt{h^{\mathsf T} I h} - z_\alpha) = \Phi(\sqrt{2 + 2 \rho} - z_\alpha)$.
3. The distance is $1 - (1 - \frac{h}{\sqrt n \, \theta_0})^n$, and it goes to $1$.
:::

::: answer chk:cgla-computing
1. For $X \sim N(0, 1)$ we have $E e^{tX} = e^{t^2/2}$. So the mean is $1$, and the second moment is $E e^{2hX - h^2} = e^{2h^2 - h^2} = e^{h^2}$.
2. By the factor $5^2 = 25$.
3. No. A sample under $\theta_0$ has no value above $\theta_0$. The mass of $P_\theta^n$ there is lost, and it does not appear in any weight.
:::

## Exercises

::: solution exr:cgla-bounded-shift
Let $\lvert a_n \rvert \le C$. The ratio is $e^{a_n x - a_n^2/2} \le e^{C \lvert x \rvert}$, and $G = e^{C \lvert X \rvert}$ has a finite mean for $X \sim N(0, 1)$. So $Q_n(A_n) \le M P_n(A_n) + E[G \, \mathbf{1} \{G > M\}]$ for every $M > 0$. If $P_n(A_n) \to 0$, let first $n \to \infty$ and then $M \to \infty$. This gives $Q_n(A_n) \to 0$.

Let $a_n$ be unbounded. Then $\lvert a_n \rvert \to \infty$ along a subsequence. For these $n$ let $A_n = \{ \lvert x \rvert > \frac12 \lvert a_n \rvert \}$, and let $A_n = \emptyset$ for the others. Then $P_n(A_n) \to 0$. But $Q_n(A_n) \ge \Phi(\frac12 \lvert a_n \rvert) \to 1$ along the subsequence.
:::

::: solution exr:cgla-total-variation
We have $\lvert P_n(A_n) - Q_n(A_n) \rvert \le d_{TV}(P_n, Q_n) \to 0$. So if one of the two chances goes to $0$, the other one does too.

The converse is false. The constant sequences $P_n = N(0, 1)$ and $Q_n = N(1, 1)$ have the same null sets, so they are mutually contiguous. Their distance is a positive constant.
:::

::: solution exr:cgla-mean-limit
Let $P_n = N(0, 1)$, and let $Q_n$ have the density $(1 - c) \varphi_0(x) + c \, \varphi_0(x - n)$. The ratio is $1 - c + c \, e^{nx - n^2/2}$. It goes to $1 - c$ for every $x$, so $V = 1 - c$.

Let $L_n = dQ_n/dP_n$. By @eq:cgla-split the $Q_n$-chance of $p_n > 0$ and $L_n \le K$ is $E_{P_n}[L_n \, \mathbf{1} \{L_n \le K\}]$. The function $x \, \mathbf{1} \{x \le K\}$ is bounded on $[0, \infty)$ and continuous except at $K$. So by @thm:wconv-mapping this mean goes to $E[V \, \mathbf{1} \{V \le K\}]$.
:::

::: solution exr:cgla-poisson-zeros
The score is $s(x) = \frac{x - \lambda_0}{\lambda_0}$, and the information is $\frac{1}{\lambda_0}$. The information conditions hold, so by @prop:cgla-dqm-sufficient and @thm:cgla-lan we can use @thm:cgla-slope.

*The mean.* Here $\psi(x) = x - \lambda_0$, $\tau^2 = \lambda_0$ and $E \psi s = 1$. The slope is $1/\sqrt{\lambda_0}$, the largest possible one.

*The share of zeros.* The test rejects for few zeros. So let $T_n$ be minus the share of zeros, with $\psi(x) = e^{-\lambda_0} - \mathbf{1} \{x = 0\}$. Then $\tau^2 = e^{-\lambda_0} (1 - e^{-\lambda_0})$ and $E \psi s = - P(X_1 = 0) \cdot (-1) = e^{-\lambda_0}$, since $E s = 0$ and $s(0) = -1$. The slope is
$$ \frac{e^{-\lambda_0}}{\sqrt{e^{-\lambda_0} (1 - e^{-\lambda_0})}} = \frac{1}{\sqrt{e^{\lambda_0} - 1}} . $$
The quotient of the squares is $\lambda_0/(e^{\lambda_0} - 1)$. For $\lambda_0 = 1$ it is $0.582$.
:::

::: solution exr:cgla-rare-heads
Let $S$ be the number of heads. Let first $a > 0$. With $0^0 = 1$ the ratio is
$$ \Big( \frac ba \Big)^S \Big( \frac{1 - b/n}{1 - a/n} \Big)^{n - S} . $$
Under $P_n$ the number $S$ converges in law to a Poisson variable $N_a$ with the mean $a$, and $\frac Sn \to 0$ in probability. So the ratio converges in law to $V = (\frac ba)^{N_a} e^{a - b}$. We have $E \, t^{N_a} = e^{a(t - 1)}$, so $E V = e^{a - b} e^{b - a} = 1$. Hence $Q_n$ is contiguous to $P_n$ for every $b \ge 0$. If $b > 0$, then $V > 0$ and $P_n$ is contiguous to $Q_n$. If $b = 0$, then $P(V = 0) = P(N_a \ge 1) > 0$, and it is not.

Let $a = 0$. Then $S = 0$ under $P_n$, and the ratio is $(1 - \frac bn)^n \to e^{-b}$. So $P_n$ is contiguous to $Q_n$, and $Q_n$ is contiguous to $P_n$ only for $b = 0$.

Together: $Q_n$ is contiguous to $P_n$ if and only if $a > 0$ or $b = 0$. The converse direction holds if and only if $b > 0$ or $a = 0$.
:::

::: solution exr:cgla-independent
Let $L_n = dQ_n/dP_n$. By @eq:cgla-tight and @thm:wconv-prokhorov each subsequence has a further one along which $L_n \Rightarrow V$ under $P_n$. Since $X_n$ and $L_n$ are independent, $(X_n, L_n) \Rightarrow (X, V)$ with $X$ and $V$ independent. By @thm:cgla-third-lemma the limit law of $X_n$ under $Q_n$ along this subsequence is
$$ R(B) = E [ \mathbf{1}_B(X) V ] = P(X \in B) \, E V = P(X \in B) . $$
The limit is the same for all subsequences, so $X_n \Rightarrow X$ under $Q_n$.

In @ex:cgla-normal-shift the ratio is a function of $\bar X$, and for normal data the sample variance $S^2$ is independent of $\bar X$. So $\sqrt n \, (S^2 - 1)$ has the same limit law under both sequences. In fact for every $n$ its law is the same under both sequences. A test that uses only $S^2$ has the slope $0$ for the mean.
:::

::: solution exr:cgla-location
*The function $g = \sqrt f$.* At a point where $f = 0$ and $f'$ exists we have $f' = 0$, since $f \ge 0$ has a minimum there. Let $w = f'/(2 \sqrt f)$ on $\{f > 0\}$ and $w = 0$ elsewhere. Then $\int w^2 = \frac14 I$, so $w$ is integrable on bounded intervals. For $\varepsilon > 0$ the function $\sqrt{f + \varepsilon}$ is absolutely continuous on bounded intervals, because the square root has a bounded derivative on $[\varepsilon, \infty)$. So
$$ \sqrt{f(y) + \varepsilon} - \sqrt{f(x) + \varepsilon} = \int_x^y \frac{f'}{2 \sqrt{f + \varepsilon}} \, du . $$
The integrand is at most $\lvert w \rvert$ in absolute value and goes to $w$ almost everywhere for $\varepsilon \to 0$. By dominated convergence $g(y) - g(x) = \int_x^y w$.

*The derivative in $L^2$.* For $t \ne 0$ we have $g(x - t) - g(x) = - t \int_0^1 w(x - ut) \, du$. By Minkowski's inequality for integrals
$$ \lVert g(\cdot - t) - g + t w \rVert \le \lvert t \rvert \int_0^1 \lVert w(\cdot - ut) - w \rVert \, du \le \lvert t \rvert \sup_{\lvert u \rvert \le \lvert t \rvert} \lVert w(\cdot - u) - w \rVert . $$
Translations are continuous in $L^2(\mathbb{R})$, so the last factor goes to $0$. This is @eq:cgla-dqm at $\theta = 0$ with $\frac12 s \sqrt f = - w$, that is, $s = - f'/f$. At another $\theta$ all functions are shifted by $\theta$.
:::

::: solution exr:cgla-triangle
*Part 1.* Suppose that the model is differentiable in quadratic mean at $0$ with the score $s$. Then $(\sqrt{f(x - t)} - \sqrt{f(x)})/t \to \frac12 s(x) \sqrt{f(x)}$ in $L^2$ for $t \to 0$, and almost everywhere along a subsequence. For $0 < \lvert x \rvert < 1$ the limit is $- f'(x)/(2 \sqrt{f(x)})$. So $s = - f'/f$ almost everywhere on $(-1, 1)$, and
$$ E s^2 = \int_{-1}^1 \frac{f'(x)^2}{f(x)} \, dx = 2 \int_0^1 \frac{dx}{1 - x} = \infty . $$
This contradicts @prop:cgla-dqm-score.

*Part 2.* For $t < x < 1$ let $u = 1 - x$. Then $f(x) = u$ and $f(x - t) = u + t$, with $0 < u < 1 - t$. The difference of the roots is $t/(\sqrt{u + t} + \sqrt u) \ge t/(2 \sqrt{u + t})$. Hence
$$ H^2(P_t, P_0) \ge \int_0^{1 - t} \frac{t^2}{4 (u + t)} \, du = \frac{t^2}{4} \ln \frac1t . $$
For $t = h/\sqrt n$ with $h > 0$ this gives $n H^2 \ge \frac{h^2}{4} \ln \frac{\sqrt n}{h} \to \infty$. By @prop:cgla-products the distance of the samples goes to $1$. So here the data separate parameters whose distance is a little smaller than $1/\sqrt n$.
:::

::: solution exr:cgla-logistic-median
Let $T_n$ be the sample median. The law of $T_n - \theta$ does not depend on $\theta$, so $\mu(\theta) = \theta$. By @prop:sdist-quantile-asymptotic $\tau = 1/(2 f(0))$. For the logistic law $f(0) = \frac14$, so $\tau = 2$ and $\mu'(0)/\tau(0) = \frac12$. This is the slope of the sign test. Condition 1 of the lemma holds as in the proof of @thm:cgla-wilcoxon.

Wilcoxon's signed-rank test has the slope $1/\sqrt3$ by @ex:cgla-logistic. By @eq:cgla-efficiency the median needs $\frac{1/3}{1/4} = \frac43$ times as many data.
:::

::: solution exr:cgla-four-cells
Let $\theta$ be the first three chances, with $\theta_0 = (\frac14, \frac14, \frac14)$ and the local parameter $(d_1, d_2, d_3)$. The information conditions hold near $\theta_0$. For an observation in the cell $x$ we have $h^{\mathsf T} s(x) = 4 d_x$.

Let $N_i$ be the counts, and let $Y_n$ have the entries $(N_i - \frac n4)/\sqrt{n/4}$. So $Y_n = n^{-1/2} \sum_j \psi(X_j)$ with $\psi_i(x) = 2 (\mathbf{1} \{x = i\} - \frac14)$, and Pearson's statistic is $\lvert Y_n \rvert^2$. The covariance matrix of $\psi$ is $\Pi = \mathbf{1}_4 - u u^{\mathsf T}$ with $u = \frac12 (1, 1, 1, 1)$. This is the projection on the vectors with the sum $0$. The mean of $\psi_i \cdot h^{\mathsf T} s$ is $\frac14 \sum_x \psi_i(x) \, 4 d_x = 2 d_i$, since $\sum_x d_x = 0$. By @cor:cgla-linear $Y_n \Rightarrow N(2d, \Pi)$ under the alternatives.

The vector $2d$ lies in the image of $\Pi$, which has the dimension $3$. So $\lvert Y_n \rvert^2$ converges to $\chi^2(3, \lambda)$ with $\lambda = 4 \lvert d \rvert^2$. The power goes to the chance that this variable is larger than $7.815$, the $0.95$ quantile of $\chi^2_3$. For $d = \frac12 (1, 1, -1, -1)$ we have $\lambda = 4$. As a mixture of $\chi^2_{3 + 2j}$ laws with Poisson weights of the mean $\frac\lambda2 = 2$ the chance is $0.359$.
:::

::: solution exr:cgla-regression
All chances are under $P_n$. Let $t_i = h x_i/\sqrt n$. Then $\sum_i t_i^2 \to h^2 v$ and $m_n = \max_i \lvert t_i \rvert \to 0$. The errors $e_i$ have the density $f$, and the ratio is $\prod_i f(e_i - t_i)/f(e_i)$. Let $W_i = 2 \big( \sqrt{f(e_i - t_i)/f(e_i)} - 1 \big)$ and $s_i = s(e_i)$. The numbers $x_i$ take the part of the constants in the proof of @thm:cgla-lan.

*The first order.* By @eq:cgla-dqm there is a function $\omega$ with $\omega(t) \to 0$ for $t \to 0$ and $E(W_i - t_i s_i)^2 \le t_i^2 \, \omega(t_i)$. So
$$ e_n = \sum_i E (W_i - t_i s_i)^2 \le \sup_{\lvert t \rvert \le m_n} \omega(t) \, \sum_i t_i^2 \to 0 . $$
By @eq:cgla-hellinger $E W_i = - H^2 = - t_i^2 (\frac14 I + o(1))$ uniformly in $i$, so $\sum_i E W_i \to - \frac14 h^2 v I$. The variance of $\sum_i (W_i - t_i s_i)$ is at most $e_n$. Hence $\sum_i W_i = \sum_i t_i s_i - \frac14 h^2 v I + o_P(1)$.

*The squares.* By the Cauchy-Schwarz inequality $\sum_i E \lvert W_i^2 - t_i^2 s_i^2 \rvert \to 0$. We show that $\sum_i t_i^2 s_i^2 \to h^2 v I$ in probability. For $K > 0$ split $s_i^2$ into $s_i^2 \, \mathbf{1} \{s_i^2 \le K\}$ and the rest. The sum with the first part has a variance of at most $K^2 \sum_i t_i^4 \le K^2 m_n^2 \sum_i t_i^2 \to 0$. The mean of the sum with the rest is $\sum_i t_i^2 \, E [ s_1^2 \, \mathbf{1} \{s_1^2 > K\} ]$. For large $K$ this is small for all $n$. So $\sum_i t_i^2 (s_i^2 - I) \to 0$ in probability.

*The largest term.* For $\varepsilon > 0$
$$ P \big( \max_i \lvert W_i \rvert > \varepsilon \big) \le \frac{4}{\varepsilon^2} \Big( \sum_i t_i^2 \, E \big[ s_1^2 \, \mathbf{1} \{ m_n \lvert s_1 \rvert > \tfrac \varepsilon2 \} \big] + e_n \Big) \to 0 . $$

*The logarithm.* Step 4 in the proof of @thm:cgla-lan holds without change. It gives
$$ \ln \frac{dQ_n}{dP_n} = \sum_i W_i - \tfrac14 \sum_i W_i^2 + o_P(1) = h \Delta_n - \tfrac12 h^2 v I + o_P(1) . $$

*The limit law.* The terms $n^{-1/2} x_i s_i$ are independent with the mean $0$, and the sum of their variances goes to $v I$. If $I = 0$, then $\Delta_n = 0$ almost surely. If $I > 0$, Lindeberg's condition holds, since with $c_n = \max_i \lvert x_i \rvert/\sqrt n \to 0$
$$ \sum_i \frac{x_i^2}{n} \, E \big[ s_1^2 \, \mathbf{1} \{ c_n \lvert s_1 \rvert > \varepsilon \} \big] \to 0 . $$
So @thm:lind-lindeberg-feller gives $\Delta_n \Rightarrow N(0, v I)$.
:::

::: solution exr:cgla-jump
*Reduction.* If we subtract $h_0/n$ from all data, the law for $h$ becomes the law for $h - h_0$. The same is true for the observation $h + Z$. So it is enough to take $h_0 = 0$ and all real $h_1, \ldots, h_J$.

*The exponent.* Under $P_0^n$ all $X_i$ are positive. Let $Z_n = n \min_i X_i$. With chance $1$ the ratio for $h$ is
$$ \mathbf{1} \{ Z_n > h \} \, \exp \Big( \sum_{i=1}^n \big( g(X_i - \tfrac hn) - g(X_i) \big) \Big) . $$
On $\{Z_n > h\}$ the exponent is $- \frac hn \sum_i g'(X_i) + r_n$ by the mean value theorem. Here $\lvert r_n \rvert \le \frac{\lvert h \rvert}{n} \sum_i \omega_n(X_i)$, where $\omega_n(x)$ is the largest $\lvert g'(y) - g'(x) \rvert$ for $y \ge 0$ and $\lvert y - x \rvert \le \lvert h \rvert/n$. The functions $\omega_n$ are bounded and go to $0$ at each point. So $E \omega_n(X_1) \to 0$ and $r_n = o_P(1)$.

The derivative $f' = g' f$ is integrable, so $f(x)$ has a limit for $x \to \infty$. It is $0$, because $f$ is integrable. By the law of large numbers $\frac1n \sum_i g'(X_i)$ goes to $\int_0^\infty g' f \, dx = \int_0^\infty f' \, dx = -a$. So the exponent goes to $a h$ in probability.

*The smallest value.* For $x \ge 0$ we have $P(Z_n > x) = \big( 1 - \int_0^{x/n} f \big)^n \to e^{-ax}$. So $Z_n \Rightarrow Z$. By @thm:wconv-slutsky and @thm:wconv-mapping the ratios converge in law, jointly for $h_1, \ldots, h_J$, to $e^{a h_j} \, \mathbf{1} \{ Z > h_j \}$. The function $\mathbf{1} \{z > h_j\}$ is continuous except at one point, which has the chance $0$ if $h_j > 0$ and plays no part if $h_j \le 0$.

*The limit.* The variable $h + Z$ has the density $a e^{-a(x - h)}$ for $x > h$. Its ratio to the density of $Z$, at $Z$, is $e^{ah} \, \mathbf{1} \{Z > h\}$. These are the limits.
:::

::: solution exr:cgla-best-scores
Let $F$ be the distribution function of $f$, and $\varphi_f(u) = - \frac{f'}{f} (F^{-1}(u))$. For $h = 0$ all $F(X_i)$ and $F(Y_j)$ are uniform. The score of the location model is $s(y) = \varphi_f(F(y))$, so $\int_0^1 \varphi_f = 0$ and $\int_0^1 \varphi_f^2 = I$.

*The ratio.* Only the $n$ data $Y_j$ change, and $\frac{h}{\sqrt N} = \frac{h_n}{\sqrt n}$ with $h_n \to h \sqrt{1 - \nu}$. By @exr:cgla-location and @thm:cgla-lan the logarithm of the ratio is
$$ \frac{h}{\sqrt N} \sum_{j=1}^n \varphi_f(F(Y_j)) - \tfrac12 h^2 (1 - \nu) I + o_P(1) . $$

*The statistic.* Let $T_N$ be the sum of the scores. In @thm:dlth-rank the constants $c$ are $1$ for the second sample and $0$ for the first one, and $C_N^2 = \frac{mn}{N}$. The theorem gives for $h = 0$
$$ \frac{T_N - E T_N}{C_N} = \frac{1}{C_N} \Big( \frac mN \sum_{j=1}^n \varphi(F(Y_j)) - \frac nN \sum_{i=1}^m \varphi(F(X_i)) \Big) + o_P(1) . $$
By @thm:lind-multivariate for each sample the two expressions have a joint normal limit law. Its covariance comes from the $Y_j$ only:
$$ \tau = \lim \frac{1}{C_N} \cdot \frac mN \cdot \frac{h}{\sqrt N} \cdot n \int_0^1 \varphi \varphi_f \, du = h \sqrt{\nu (1 - \nu)} \int_0^1 \varphi \varphi_f \, du . $$

*The power.* By @cor:cgla-shift $(T_N - E T_N)/C_N \Rightarrow N(\tau, \sigma_\varphi^2)$ under the alternatives. The critical values divided in the same way go to $\sigma_\varphi z_\alpha$. So the power goes to
$$ \Phi \Big( h \sqrt{\nu (1 - \nu)} \; \frac{1}{\sigma_\varphi} \int_0^1 \varphi \varphi_f \, du - z_\alpha \Big) . $$
Since $\int \varphi_f = 0$, we can replace $\varphi$ by $\varphi - \bar\varphi$. By the Cauchy-Schwarz inequality the quotient is at most $\sqrt I$, with equality if and only if $\varphi = c_0 + c_1 \varphi_f$ almost everywhere with $c_1 > 0$. So $\varphi_f$ gives the largest limit power for $h > 0$ among these tests.

*Three laws.* For the normal law $-f'/f = x$ and $\varphi_f(u) = \Phi^{-1}(u)$. For the logistic law $-f'/f = 2F - 1$ and $\varphi_f(u) = 2u - 1$: this is Wilcoxon's test. For the Laplace law $\varphi_f(u) = \operatorname{sgn}(u - \frac12)$. With the scores $\varphi_f \big( \frac{i}{N + 1} \big)$ this test counts how many of the $Y_j$ lie above the median of all data. The limit is the same (@thm:dlth-rank). For odd $N$ a $Y_j$ that is the median counts one half.
:::

::: solution exr:cgla-exponential-kernel
*Part 1.* Under $\theta_0$ the statistics $T_n$ and $Z_n$ converge in law, so the pairs are tight. Along a subsequence $(T_n, Z_n) \Rightarrow (S, Z)$ under $\theta_0$ by @thm:wconv-prokhorov. For $h \ge 0$ the ratio in @eq:cgla-uniform-ratio is a function of $Z_n$ that converges to $e^{h/\theta_0} \, \mathbf{1} \{Z > h\}$, jointly with $T_n$. By @prop:cgla-uniform the laws for $h$ are contiguous to those for $0$. So @thm:cgla-third-lemma gives
$$ L_h(B) = E \big[ \mathbf{1}_B(S) \, e^{h/\theta_0} \, \mathbf{1} \{ Z > h \} \big] . $$
Let $\kappa$ be a regular conditional law of $S$ given $Z$ (@lem:smod-regular-vector). Then
$$ L_h(B) = \int_h^\infty \kappa(z, B) \, \frac{1}{\theta_0} e^{-(z - h)/\theta_0} \, dz = E \kappa(h + Z, B) . $$ {#eq:cgla-exponential-kernel}
The subsequence and $\kappa$ do not depend on $h$.

*Part 2, a new base.* Let $b \in \{0, 1, 2, \ldots\}$ and $\theta'_n = \theta_0 + \frac bn$. Under $\theta'_n$ we have $n (\theta'_n - M_n) \Rightarrow Z$, by the computation in part 1 of @prop:cgla-uniform. For $h \ge -b$ and $u = h + b \ge 0$ we have $\theta_0 - \frac hn = \theta'_n - \frac un$. The ratio of these laws is $(1 - \frac{u}{n \theta'_n})^{-n} \, \mathbf{1} \{ n(\theta'_n - M_n) > u \}$, and it converges to $e^{u/\theta_0} \, \mathbf{1} \{Z > u\}$. This limit has the mean $1$, so the laws are contiguous to those for $\theta'_n$. As in part 1 there is a kernel $\kappa'_b$ with $L_h(B) = E \kappa'_b(h + b + Z, B)$ for all $h \ge -b$. Let $\kappa_b(x, B) = \kappa'_b(x + b, B)$ for $x > -b$. Then for all $h \ge -b$
$$ \int_h^\infty \kappa_b(x, B) \, e^{-x/\theta_0} \, dx = \theta_0 \, e^{-h/\theta_0} L_h(B) . $$

*The kernels agree.* The right side does not depend on $b$. Let $b < c$. The integrals of $\kappa_b(x, B) e^{-x/\theta_0}$ and $\kappa_c(x, B) e^{-x/\theta_0}$ over every interval in $(-b, \infty)$ are equal. So $\kappa_b(x, B) = \kappa_c(x, B)$ for almost all $x > -b$. We use this for all $b < c$ and for the countably many sets $B = (-\infty, q]$ with a rational $q$. They determine a law on $\mathbb{R}$. So there is one null set $\mathcal{N}$ such that for $x \notin \mathcal{N}$ all laws $\kappa_b(x, \cdot)$ with $b > -x$ are equal.

For $x \notin \mathcal{N}$ let $\kappa(x, \cdot)$ be this law, and for $x \in \mathcal{N}$ let it be the mass $1$ at $0$. This is a probability kernel. For each $h$ choose an integer $b \ge 0$ with $h \ge -b$. Then $L_h(B) = E \kappa_b(h + Z, B) = E \kappa(h + Z, B)$, since $h + Z$ has a density.
:::

::: solution exr:cgla-weights
The exact law of the statistic under the hypothesis comes from $\prod_{i=1}^n \frac12 (1 + x^i)$. The weight of a sample is $e^{h Z_n - h^2/2}$ with $Z_n = \sqrt n \, \bar X$. The functions `SignedRankCritical` and `Weighted` in `examples/P7/local/` give, with a fixed seed, the following values. The number after $\pm$ is one estimated standard error.

| $n$ | rejects from | size | power for $h = 1$ | power for $h = 2$ |
| --- | --- | --- | --- | --- |
| $10$ | $45$ | $0.0420$ | $0.206 \pm 0.004$ | $0.545 \pm 0.028$ |
| $20$ | $150$ | $0.0487$ | $0.238 \pm 0.004$ | $0.593 \pm 0.018$ |
| $40$ | $534$ | $0.0486$ | $0.243 \pm 0.004$ | $0.593 \pm 0.020$ |
| limit | | $0.05$ | $0.2522$ | $0.6216$ |

The limit is $\Phi(h \sqrt{3/\pi} - z_{0.05})$. For $n = 10$ the smaller size explains a part of the difference to the limit. For $h = 2$ the likelihood ratio has the variance $e^4 - 1 = 53.6$. The mean of the squares of weight times test is $e^{h^2}$ times the power at $2h$. This gives true standard errors of about $0.023$ for $h = 2$. They are about $6$ times larger than for $h = 1$, and the estimates of them vary much. There a simulation under the alternative itself is better.
:::

::: solution exr:cgla-lean
From left to right we use the sets where $\lvert T_n \rvert > \varepsilon$. From right to left we use the indicators of the sets $A_n$.

```lean
open MeasureTheory Filter Topology

example {Ω : ℕ → Type*} [∀ n, MeasurableSpace (Ω n)] (P Q : ∀ n, Measure (Ω n)) :
    (∀ A : ∀ n, Set (Ω n), (∀ n, MeasurableSet (A n)) →
      Tendsto (fun n => P n (A n)) atTop (𝓝 0) →
      Tendsto (fun n => Q n (A n)) atTop (𝓝 0)) ↔
    (∀ T : ∀ n, Ω n → ℝ, (∀ n, Measurable (T n)) →
      (∀ ε > 0, Tendsto (fun n => P n {ω | ε < |T n ω|}) atTop (𝓝 0)) →
      ∀ ε > 0, Tendsto (fun n => Q n {ω | ε < |T n ω|}) atTop (𝓝 0)) := by
  constructor
  · intro hc T hT h ε hε
    exact hc _ (fun n => measurableSet_lt measurable_const (hT n).abs) (h ε hε)
  · intro hT A hA h
    -- the indicator of `A n` is larger than 1/2 on `A n` and nowhere else
    have key : ∀ n, {ω | (1 / 2 : ℝ) < |(A n).indicator (fun _ => (1 : ℝ)) ω|} = A n := by
      intro n
      ext ω
      by_cases hω : ω ∈ A n <;> norm_num [hω]
    have := hT (fun n => (A n).indicator fun _ => 1)
      (fun n => measurable_const.indicator (hA n)) ?_ (1 / 2) (by norm_num)
    · simpa only [key] using this
    · intro ε hε
      refine tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds h
        (fun _ => zero_le) (fun n => measure_mono fun ω hω => ?_)
      by_contra hn
      simp [hn, hε.not_gt] at hω
```
:::
