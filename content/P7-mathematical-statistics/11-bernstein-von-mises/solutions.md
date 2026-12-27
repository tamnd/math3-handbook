---
title: Solutions
---

## Check yourself

::: answer chk:brvm-opening
1. By at most $0.0074$, the distance for $n = 1000$.
2. About $100{,}000$, since $0.1071/\sqrt{10} = 0.0339$.
3. For Ann. She gives chances to values of $\theta$, and for her the chance of this interval is near $0.95$. For Bob $\theta$ is a fixed number. The $0.95$ is a property of the method that made the interval.
:::

::: answer chk:brvm-posterior
1. The relative entropy can be infinite as near to $\theta_0$ as we like. For the uniform laws on $(\theta, \theta + 1)$ it is infinite for each $\theta \ne \theta_0$. Then $K_\varepsilon = \{ \theta_0 \}$, and each prior with a density gives it the mass $0$.
2. No. The posterior law gives the mass $1$ to $(0, \frac12)$ for all data, and there $\lvert \theta - 0.6 \rvert \ge 0.1$.
3. In the denominator, for the strong law and for the product form of $L_n$. The numerator needs only the tests and the joint density of the data.
:::

::: answer chk:brvm-tests
1. @eq:brvm-cut-score holds only as $\theta \to \theta_0$. Far away the mean of the cut score can be near $0$ again.
2. The error is at most $e^{-cn/4}$, if $0.5 \ge M_n/\sqrt n$ and $n$ is large.
3. For $\theta$ near $1$ the angle is near the angle $0$, so $P_\theta$ is near $P_{\theta_0}$, but $\lvert \theta - \theta_0 \rvert$ is near $1$. For each $n$ and each test $E_\theta (1 - \psi_n)$ goes to $1 - E_{\theta_0} \psi_n$ as $\theta \to 1$. So the two errors cannot both go to $0$.
:::

::: answer chk:brvm-theorem
1. The weights $w_n$ contain $\pi(\theta)/\pi(\theta_0)$, and so does the bound of the denominator in step 3. For the density $\frac32 \theta^2$ the density of $h$ is nearly proportional to $h^2 \exp(h \Delta_n - \frac12 I h^2)$. It is $0$ at $h = 0$ and has two peaks. This is not a normal law.
2. The laws $P_{\theta_0 + h/\sqrt n}$ can give mass to data with $p_{\theta_0} = 0$. The mean under $P_{\theta_0}$ does not see this mass.
3. Yes. Near $0.3$ the prior has the constant density $\frac12$, and the tests for the coin exist. The point $0.9$ is far from $\theta_0$, and the prior can be any law there.
:::

::: answer chk:brvm-consequences
1. Yes. Let $\beta < \frac\alpha2 < \beta'$. With a chance that goes to $1$ the quantile $q_n(\beta_n)$ lies between $q_n(\beta)$ and $q_n(\beta')$. So @eq:brvm-quantile holds for $\beta_n$ with $\frac\alpha2$ on the right, and in the same way for the upper end.
2. Part 2. The total variation distance sees only the mass far away and not the distance. A posterior law with a very small mass far away can have an infinite mean.
3. To $1$. By @eq:brvm-consistent the mass gathers near the true $\theta < \theta_0$.
:::

::: answer chk:brvm-misspecified
1. Now $\bar X$ has the standard deviation $\frac{1}{2 \sqrt n}$. The coverage is $2 \Phi(2 \cdot 1.96) - 1 = 0.9999$.
2. For $\eta = 1$ the coverages are $0.95$ and $0.673$, and for $\eta = \frac14$ they are $0.9999$ and $0.95$. No $\eta$ is right for both.
:::

::: answer chk:brvm-laplace
1. The peak has the width $n^{-1/2}$ in each of the $k$ directions. Only this small box counts for the integral.
2. $\ln B_{10}$ becomes smaller by $\ln 10 = 2.30$. The criterion has no prior in it and does not change.
3. No. It is bounded in probability, but it does not go to $0$. It contains the prior density and the determinant.
:::

::: answer chk:brvm-failures
1. Differentiability in quadratic mean. For $h > 0$ the law $P_{\theta_0 + h}$ gives the chance $\frac{h}{\theta_0 + h}$ to $\{ p_{\theta_0} = 0 \}$, and by @eq:cgla-new-mass this should be $o(h^2)$.
2. $0.9^{20} = 0.1216$.
3. No. Here $k^2 = n$.
:::

::: answer chk:brvm-computing
1. The walk uses only the difference $f(y) - f(x)$, and the logarithm of the evidence is a constant in $f$.
2. The chance is $0.95^{20} = 0.358$. Then the interval of Bob is the point $0$ and does not contain $0.05$. So the coverage is at most $0.642$.
3. About $7^2 = 49$ times, since the standard error falls like one over the square root of the number of steps.
:::

## Exercises

::: solution exr:brvm-poisson
The likelihood is a multiple of $\theta^{30} e^{-10 \theta}$. So the posterior density is a multiple of $\theta^{31} e^{-11 \theta}$. This is the gamma law with the shape $32$ and the rate $11$. Its mean is $\frac{32}{11} = 2.909$ and its standard deviation $\frac{\sqrt{32}}{11} = 0.514$. The maximum likelihood estimate is $3$, and the information is $I(\theta) = \frac1\theta$. With $\hat I_n = \frac13$ the normal law is $N(3, 0.3)$ with the standard deviation $0.548$. The program of Section 11.9 gives the distance $0.101$ of the two laws.
:::

::: solution exr:brvm-three-of-twenty
The center is $0.15$ and the standard error $\sqrt{0.15 \cdot 0.85/20} = 0.0798$. So the interval is $0.15 \pm 1.96 \cdot 0.0798 = (-0.007, 0.306)$. It contains negative numbers, which are no chances. The posterior law $\operatorname{Beta}(4, 18)$ is skew and has more mass to the right. For so few data we report the exact interval $(0.054, 0.363)$ with its prior.
:::

::: solution exr:brvm-shrink
By @thm:conj-normal-normal the posterior law has the precision $n + 1$ and the mean $\frac{n \bar X}{n + 1}$. For $n = 4$ it is $N(0.8, 0.2)$. The theorem puts $N(1, 0.25)$ in its place. The centers differ by $\frac{\bar X}{n + 1}$, and the standard deviation is $(n + 1)^{-1/2}$. For $\bar X = 1$ the quotient is $(n + 1)^{-1/2}$, and it is less than $\frac{1}{10}$ if $n \ge 100$.
:::

::: solution exr:brvm-stirling
With $x = nu$ and $f(u) = \ln u - u + 1$ we get $n! = n^{n + 1} e^{-n} \int_0^\infty e^{n f(u)} \, du$. We have $f(1) = f'(1) = 0$ and $f''(1) = -1$. With $u = 1 + s/\sqrt n$
$$ \sqrt n \int_0^\infty e^{n f(u)} \, du = \int_{-\sqrt n}^\infty e^{n f(1 + s/\sqrt n)} \, ds . $$
For fixed $s$ the exponent goes to $-\frac{s^2}{2}$. For $0 < u \le 2$ we have $f''(u) = -u^{-2} \le -\frac14$, so $f(u) \le -\frac18 (u - 1)^2$. For $u \ge 2$ the function is concave with $f(1) = 0$, so $f(u) \le (u - 1) f(2) \le -\frac18 (u - 1)$, since $f(2) = -0.307$. Hence the exponent is at most $-\frac18 \min(s^2, \lvert s \rvert)$ for all $n \ge 1$. By dominated convergence the integral goes to $\int e^{-s^2/2} \, ds = \sqrt{2\pi}$. So $n! = n^{n + 1} e^{-n} \sqrt{2 \pi/n} \, (1 + o(1))$, and this is the claim.
:::

::: solution exr:brvm-two-normals
The map $x \mapsto \Sigma^{-1/2} x$ and a rotation do not change the distance. So we can take $\Sigma = \mathbf{1}_k$, $b = 0$ and $a = \delta e_1$ with $\delta = \lvert \Sigma^{-1/2} (a - b) \rvert$. The quotient of the two densities is $\exp(\delta x_1 - \frac{\delta^2}{2})$. It is larger than $1$ for $x_1 > \frac\delta2$. So the distance is the difference of the chances of this set,
$$ \Phi \big( \tfrac\delta2 \big) - \Phi \big( {-\tfrac\delta2} \big) = 2 \Phi \big( \tfrac\delta2 \big) - 1 . $$
For $\delta = 0.1$ it is $0.0399$. Let $t_n = \sqrt n \, (T_n - \theta_0) - I^{-1} \Delta_n$. With $\hat I_n = I$ the normal laws in the two parts of @thm:brvm-main have the distance $2 \Phi(\frac12 \lvert I^{1/2} t_n \rvert) - 1$. It goes to $0$ in probability only if $t_n$ does. So the condition on $T_n$ is also necessary.
:::

::: solution exr:brvm-no-mean
*Part 1.* We have $\frac14 < g(\theta) < \frac34$, so $L_n(\theta) \ge 4^{-n}$ for all data. Hence $\int \lvert \theta \rvert L_n \, d\pi \ge 4^{-n} \int \lvert \theta \rvert \, d\pi = \infty$.

*Part 2.* The function $g$ has the continuous derivative $g'(\theta) = \frac{1}{4 (1 + \lvert \theta \rvert)^2} > 0$. The sample space has two points. The functions $\sqrt g$ and $\sqrt{1 - g}$ are differentiable, so the integral in @eq:cgla-dqm is a sum of two terms $o(h^2)$. The information $I = \frac{g'^2}{g (1 - g)}$ is positive. Let $\varepsilon > 0$, and let $2d$ be the smaller one of $g(\theta_0 + \varepsilon) - g(\theta_0)$ and $g(\theta_0) - g(\theta_0 - \varepsilon)$. Since $g$ increases, $\lvert \theta - \theta_0 \rvert \ge \varepsilon$ gives $\lvert g(\theta) - g(\theta_0) \rvert \ge 2d$. The test that rejects if the share of heads differs from $g(\theta_0)$ by at least $d$ has errors of at most $2 e^{-2nd^2}$ by @thm:hoeffding. So $\theta_0$ is separated. The Cauchy density is continuous and positive. By @thm:brvm-bayes-estimators the posterior median has the normal limit law.

*Part 3.* The likelihood is a multiple of $e^{-n (\theta - \bar X)^2/2}$, and $\frac{\lvert \theta \rvert}{1 + \theta^2} \le 1$. So the integral of $\lvert \theta \rvert L_n$ over the prior is finite.
:::

::: solution exr:brvm-point
*Part 1.* The likelihood divided by its value at $0$ is $\exp(n \bar X \theta - \frac n2 \theta^2)$. Its integral over $N(0, 1)$ is
$$ \int \frac{1}{\sqrt{2\pi}} \, e^{n \bar X \theta - (n + 1) \theta^2/2} \, d\theta = \frac{1}{\sqrt{n + 1}} \exp \Big( \frac{n^2 \bar X^2}{2 (n + 1)} \Big) , $$
and $n^2 \bar X^2 = n Z^2$. This is $1/B_{01}$. With prior chances $\frac12$ the posterior chance of $M_0$ is $\frac{B_{01}}{1 + B_{01}}$. For $Z = 1.96$ it is $0.367$ for $n = 10$, $0.823$ for $n = 1000$ and $0.993$ for $n = 10^6$. The p-value is $0.05$ each time.

*Part 2.* Now $Z \sim N(h, 1)$ for each $n$. So $Z^2$ is bounded in probability, and $B_{01} \ge \sqrt{1 + n} \, e^{-Z^2/2} \to \infty$ in probability. The test that rejects for $\lvert Z \rvert \ge 1.96$ has under $h = 5$ the power $0.999$ for each $n$, but the Bayes factor will prefer $M_0$. It sees only effects for which $Z^2$ is at least about $\ln n$.
:::

::: solution exr:brvm-price-one
Here $\hat\ell_1 - \hat\ell_0 = \frac n2 \bar X^2$. Under $M_0$ the variable $n \bar X^2$ has the $\chi^2_1$ law for each $n$. For $c_n = 1$ the rule takes $M_1$ if $n \bar X^2 > 2$, and this has the chance $2 \Phi(-\sqrt 2) = 0.1573$.

In general the rule takes $M_1$ if $n \bar X^2 > 2 c_n$. Under $M_0$ this has a chance that goes to $0$ if and only if $c_n \to \infty$. Let $\theta \ne 0$. Then $\bar X^2 \to \theta^2$ in probability. If $\frac{c_n}{n} \to 0$, the rule takes $M_1$ with a chance that goes to $1$. If $\frac{c_n}{n}$ does not go to $0$, it is above some $c > 0$ for infinitely many $n$. For $0 < \theta^2 < 2c$ and these $n$ the chance of $M_1$ goes to $0$. So the rule finds the right model under every law if and only if $c_n \to \infty$ and $\frac{c_n}{n} \to 0$. The price $c_n = \frac12 \ln n$ satisfies both.
:::

::: solution exr:brvm-finite
Let $S_j = \sum_{i \le n} \ln \frac{p_{\theta_j}(X_i)}{p_{\theta_0}(X_i)}$ and $D_j = D(P_{\theta_0} \Vert P_{\theta_j})$. Then $D_j > 0$ for $j \ge 1$, and
$$ \Pi_n \{ \theta_j \} = \frac{\pi_j e^{S_j}}{\pi_0 + \sum_{i=1}^m \pi_i e^{S_i}} . $$
If $D_j$ is finite, then $\frac1n S_j \to -D_j$ with the chance $1$ (@prop:slaw-iid-truncation). If $D_j = \infty$, take the variables $\max(Y_i, -K)$ in place of $Y_i = \ln \frac{p_{\theta_j}}{p_{\theta_0}}(X_i)$. Their mean is finite, because $E e^{Y_i} \le 1$, and it goes to $-\infty$ as $K \to \infty$. So $\frac1n S_j \to -\infty$ with the chance $1$. In both cases $S_j \to -\infty$ for $j \ge 1$, so the denominator goes to $\pi_0 > 0$. Hence $\frac1n \ln \Pi_n \{ \theta_j \}$ has the same limit as $\frac1n S_j$. This is $-D_j$, also if $D_j = \infty$.
:::

::: solution exr:brvm-jeffreys
*Part 1.* We have $\pi(\hat\theta_n)/\sqrt{\det I} = \frac1C \sqrt{\det I(\hat\theta_n)/\det I(\theta_0)}$, and this goes to $\frac1C$. So the evidence is
$$ \frac1C \Big( \frac{2\pi}{n} \Big)^{k/2} L_n(\hat\theta_n) \, (1 + o_P(1)) . $$
The information has gone. The constant in the evidence is the same at each $\theta_0$.

*Part 2.* For a coin $C = \int_0^1 (\theta (1 - \theta))^{-1/2} \, d\theta = \pi$, the number. The logarithm of the largest likelihood divided by $2^{-100}$ is $36 \ln 0.72 + 64 \ln 1.28 = 3.9729$. So $\ln B_{10}$ is near $3.9729 + \frac12 \ln \frac{2\pi}{100} - \ln \pi = 1.4445$. The exact value with the prior $\operatorname{Beta}(\frac12, \frac12)$ is $1.4419$.

*Part 3.* No. The density is continuous and positive at $\theta_0$, and the limit law does not depend on such a prior. In another parameter $\eta = g(\theta)$ with $g' \ne 0$ the prior of Jeffreys is the prior of Jeffreys again (@prop:conj-jeffreys-invariant).
:::

::: solution exr:brvm-start
*Part 1.* The likelihood is a multiple of $e^{n \theta}$ for $\theta < m_n$ and $0$ for $\theta > m_n$. We have $P(m_n > \theta_0 + \varepsilon) = e^{-n \varepsilon}$, so $m_n \to \theta_0$ with the chance $1$. Fix such data, and let $\pi \le 2 \pi(\theta_0)$ on the ball with the radius $\varrho$ around $\theta_0$. With $t = n (m_n - \theta)$ the density for $0 < t < n \varrho$ is, for large $n$, proportional to
$$ w_n(t) = \frac{\pi(m_n - t/n)}{\pi(\theta_0)} \, e^{-t} \le 2 e^{-t} , $$
and $w_n(t) \to e^{-t}$. By dominated convergence and @eq:brvm-weights the law of $t$, restricted to $t < n \varrho$, goes to the exponential law. The rest of the integral, in the same units, is at most $\frac{n}{\pi(\theta_0)} e^{-n \varrho} \to 0$. As in the proof of @prop:brvm-uniform the restriction changes nothing in the limit.

*Part 2.* The variable $n (m_n - \theta_0)$ has exactly the exponential law with the mean $1$. The interval contains $\theta_0$ if this variable is at most $c$, with the chance $1 - e^{-c}$. So $c = \ln \frac1\alpha$. By part 1 the posterior mass goes to $1 - \alpha$ too.

*Part 3.* Now the posterior law of $t$ is exactly the exponential law. The posterior mean is $m_n - \frac1n$ and the median $m_n - \frac{\ln 2}{n}$. For $E = n (m_n - \theta_0)$ the estimator $m_n - \frac cn$ has the mean squared error $\frac{1}{n^2} E (E - c)^2 = \frac{1 + (1 - c)^2}{n^2}$. For $c = 0$, $1$ and $\ln 2$ this is $2$, $1$ and $1.094$ times $\frac{1}{n^2}$.
:::

::: solution exr:brvm-boundary
*Part 1.* We make $\varrho$ so small that $\pi \le 2 \pi(0)$ on $[0, \varrho]$. Let $z = \sqrt n \, \bar X$ be a fixed number. For $h = \sqrt n \, \theta$ the likelihood divided by its value at $0$ is $v(h) = e^{zh - h^2/2}$. On $0 \le h \le \varrho \sqrt n$ the density of $h$ is proportional to $w_n(h) = \frac{\pi(h/\sqrt n)}{\pi(0)} v(h) \le 2 v(h)$, and $w_n \to v$ at each $h$. So $\int \lvert w_n - v \rvert \, dh \to 0$ with $w_n = 0$ for larger $h$. From $\sqrt n \, \theta z \le z^2 + \frac14 n \theta^2$ the rest is at most
$$ \frac{\sqrt n}{\pi(0)} \int_{\{\theta > \varrho\}} e^{\sqrt n \theta z - n \theta^2/2} \, \pi(d\theta) \le \frac{\sqrt n}{\pi(0)} \, e^{z^2 - n \varrho^2/4} \to 0 . $$
By @eq:brvm-weights and @eq:brvm-condition the distance $F_n(z)$ goes to $0$ for each $z$. Under $P_{\theta_0}$ the variable $Z$ has the law $N(0, 1)$ for each $n$. So $P(F_n(Z) > \varepsilon) \to 0$ by dominated convergence.

*Part 2.* The prior has no mass at the point $0$, so the posterior law has none. The $\beta$-quantile $q$ with $\beta > 0$ satisfies $\Pi_n [0, q] \ge \beta > 0$. So $q > 0$, and the lower end of the interval is positive.

*Part 3.* The law of $\sqrt n \, \theta$ is exactly $Q_Z$. Its density falls with the distance from $Z$. So the interval is $[Z - r, Z + r] \cap [0, \infty)$ in these units. For $Z \le 0$ it begins at $0$. For $Z > 0$ it contains $0$ if and only if $r \ge Z$, that is, if the mass of $[0, 2Z]$ is at most $1 - \alpha$. This mass is
$$ \frac{\Phi(Z) - \Phi(-Z)}{\Phi(Z)} = 2 - \frac{1}{\Phi(Z)} . $$
So the condition is $\Phi(Z) \le \frac{1}{1 + \alpha}$, and it holds for $Z \le 0$ too. Since $\Phi(Z)$ has the uniform law, the chance is $\frac{1}{1 + \alpha}$. For $\alpha = 0.05$ this is $0.952$.
:::

::: solution exr:brvm-regression
Let $\hat\theta = \sum_i x_i Y_i / \sum_i x_i^2$. The likelihood is a multiple of $\exp(-\frac12 \sum_i x_i^2 (\theta - \hat\theta)^2)$, so the posterior law is $N(\hat\theta, 1/\sum_i x_i^2)$. In truth
$$ \sqrt n \, (\hat\theta - \theta_0) = \frac{n^{-1/2} \sum_i x_i \sigma(x_i) e_i}{\frac1n \sum_i x_i^2} \Rightarrow N \Big( 0, \frac{S}{V^2} \Big) $$
with $V = E x^2 = 0.9 + 0.9 = 1.8$ and $S = E x^2 \sigma(x)^2 = 0.9 + 0.1 \cdot 9 \cdot 4 = 4.5$. The interval is $\hat\theta \pm 1.96/\sqrt{\sum_i x_i^2}$, and $\frac1n \sum_i x_i^2 \to V$. So the limit coverage is
$$ 2 \Phi \Big( 1.96 \sqrt{V/S} \Big) - 1 = 2 \Phi(1.2396) - 1 = 0.785 . $$
The power $\eta$ of the likelihood gives the posterior variance $1/(\eta \sum_i x_i^2)$, near $\frac{1}{n \eta V}$. It has to be $\frac{S}{n V^2}$. So $\eta = \frac VS = 0.4$.
:::

::: solution exr:brvm-sequence
Let $v_i = \frac{1}{n + i^{2a + 1}}$, $c_i = n v_i$ and $N = n^{1/(2a + 1)}$.

*Part 1.* The pairs $(\theta_i, X_i)$ are independent. By @thm:conj-normal-normal the posterior law makes the $\theta_i$ independent with the laws $N(c_i X_i, v_i)$. For $i \le N$ we have $v_i \le \frac1n$, and for $i > N$ we have $v_i \le i^{-2a - 1}$. So
$$ \sum_i v_i \le \frac Nn + N^{-2a - 1} + \int_N^\infty x^{-2a - 1} \, dx \le \Big( 2 + \frac{1}{2a} \Big) \, n^{-2a/(2a + 1)} , $$
because $\frac Nn = N^{-2a}$ and $N^{-2a - 1} \le N^{-2a}$. Under the posterior law $\sum_i (\theta_i - \hat\theta_i)^2$ has the mean $\sum_i v_i$. By Markov's inequality it is above $20 \sum_i v_i$ with a chance of at most $0.05$. Hence $r_n^2 \le 20 \sum_i v_i$.

*Part 2.* The bias of $\hat\theta_i$ is $-(1 - c_i) \theta_{0, i}$. For $i \ge N$ we have $1 - c_i \ge \frac12$. So the squared bias is at least
$$ \frac14 \sum_{i \ge N} i^{-2b - 1} \ge \frac14 \int_{N + 1}^\infty x^{-2b - 1} \, dx \ge \frac{(2N)^{-2b}}{8b} = c \, n^{-2b/(2a + 1)} . $$

*Part 3.* We have $\hat\theta - \theta_0 = B + R$ with the bias $B$ and the random part $R_i = c_i n^{-1/2} e_i$. Since $E R_i^2 = \frac{c_i^2}{n} \le v_i$, part 1 gives $E \lvert R \rvert^2 \le C n^{-2a/(2a + 1)}$. If the ball contains the truth, then $\lvert B \rvert \le r_n + \lvert R \rvert$. Because $b < a$, both $r_n/\lvert B \rvert$ and $\lvert R \rvert/\lvert B \rvert$ go to $0$ in probability. So the chance of this event goes to $0$.
:::

::: solution exr:brvm-rare
For each count $j = 0, \ldots, 50$ we compute the interval, and we add the binomial chances of those $j$ whose interval contains $\theta$.

| $\theta$ | $\operatorname{Beta}(1, 1)$ | $\operatorname{Beta}(\frac12, \frac12)$ | $\operatorname{Beta}(1, 19)$ | Bob |
| --- | --- | --- | --- | --- |
| $0.005$ | $0.974$ | $0.974$ | $0.974$ | $0.222$ |
| $0.01$ | $0.911$ | $0.986$ | $0.986$ | $0.395$ |
| $0.02$ | $0.922$ | $0.982$ | $0.982$ | $0.635$ |
| $0.03$ | $0.937$ | $0.983$ | $0.983$ | $0.781$ |
| $0.05$ | $0.962$ | $0.885$ | $0.988$ | $0.920$ |

There are only $51$ intervals. If $\theta$ passes an end of one of them, the chance of this count enters the sum or leaves it at once. Between two such points the coverage is a polynomial in $\theta$. The interval of Bob is the point $0$ if there are no heads, and for small $\theta$ this happens often.
:::

::: solution exr:brvm-lean
We bound each term by $w_t \lvert \frac1W - \frac1V \rvert + \frac1V \lvert w_t - v_t \rvert$, as in the text. The first part has the sum $\frac1V \lvert V - W \rvert$.

```lean
example {Θ : Type*} [Fintype Θ] (w v : Θ → ℝ) (hw : ∀ t, 0 ≤ w t)
    (hW : 0 < ∑ t, w t) (hV : 0 < ∑ t, v t) :
    (∑ t, |w t / (∑ s, w s) - v t / (∑ s, v s)|) / 2 ≤
      (∑ t, |w t - v t|) / ∑ s, v s := by
  set W := ∑ s, w s with hWdef
  set V := ∑ s, v s with hVdef
  -- one point: the bound by two parts
  have h1 : ∀ t, |w t / W - v t / V| ≤ w t * |1 / W - 1 / V| + |w t - v t| / V := by
    intro t
    have e : w t / W - v t / V = w t * (1 / W - 1 / V) + (w t - v t) / V := by ring
    rw [e]
    refine (abs_add_le _ _).trans ?_
    rw [abs_mul, abs_of_nonneg (hw t), abs_div, abs_of_pos hV]
  -- the first part has the sum |V - W| / V
  have h2 : W * |1 / W - 1 / V| = |V - W| / V := by
    have e : 1 / W - 1 / V = (V - W) / (W * V) := by field_simp
    rw [e, abs_div, abs_of_pos (mul_pos hW hV)]
    field_simp
  have h3 : |V - W| ≤ ∑ t, |w t - v t| := by
    rw [abs_sub_comm, hWdef, hVdef, ← Finset.sum_sub_distrib]
    exact Finset.abs_sum_le_sum_abs _ _
  have h4 : ∑ t, |w t / W - v t / V| ≤ |V - W| / V + (∑ t, |w t - v t|) / V := by
    refine (Finset.sum_le_sum fun t _ => h1 t).trans (le_of_eq ?_)
    rw [Finset.sum_add_distrib, ← Finset.sum_mul, ← Finset.sum_div, ← hWdef, h2]
  have h5 : |V - W| / V ≤ (∑ t, |w t - v t|) / V :=
    div_le_div_of_nonneg_right h3 hV.le
  linarith
```
:::
