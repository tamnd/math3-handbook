---
title: Bounds for tests
---

In the limit a test of a large sample is a test for one normal observation. There the Neyman-Pearson lemma gives the best power.

Let $\psi$ be a real function on $\Theta$ with a derivative at $\theta_0$, the row vector $\dot\psi \ne 0$, and let $\psi(\theta_0) = 0$. We test $\psi(\theta) \le 0$ against $\psi(\theta) > 0$. For example $\psi(\theta) = \theta_1$, and the other parameters are unknown.

::: theorem thm:cgla-power-bound (Bound for the asymptotic power) {lean="none: rests on thm:cgla-third-lemma"}
Let the model have local asymptotic normality at $\theta_0$, an inner point of $\Theta \subseteq \mathbb{R}^k$, with an invertible $I$. Let $0 < \alpha < 1$, and let $\phi_n$ be tests with values in $[0, 1]$ such that
$$ \limsup_n E_{\theta_0 + h/\sqrt n} \, \phi_n \le \alpha \quad \text{for every } h \text{ with } \dot\psi h < 0 . $$ {#eq:cgla-level}
Then for every $h$ with $\dot\psi h > 0$
$$ \limsup_n E_{\theta_0 + h/\sqrt n} \, \phi_n \le \Phi \Big( \frac{\dot\psi h}{\sqrt{\dot\psi I^{-1} \dot\psi^{\mathsf T}}} - z_\alpha \Big) . $$ {#eq:cgla-bound}
:::

If $\dot\psi h < 0$, then $\psi(\theta_0 + h/\sqrt n) < 0$ for all large $n$. So @eq:cgla-level holds for all tests of the level $\alpha$ for the hypothesis $\psi(\theta) \le 0$.

::: proof
*A limit test.* Fix $h$ with $\dot\psi h > 0$, and take a subsequence along which the power at $\theta_0 + h/\sqrt n$ goes to its upper limit $\bar\beta$. As in the proof of @thm:cgla-representation, there is a further subsequence along which $(\phi_n, \Delta_n) \Rightarrow (S, \Delta)$ under $\theta_0$. The values of $\phi_n$ and $S$ lie in $[0, 1]$. Let $X = I^{-1} \Delta$, and let $\phi(x) \in [0, 1]$ be the mean of the regular conditional law of $S$ given $X = x$. By @thm:cgla-third-lemma, for every $u \in \mathbb{R}^k$ the power at $\theta_0 + u/\sqrt n$ goes along this subsequence to
$$ \pi(u) = E \big[ S \, e^{u^{\mathsf T} I X - \frac12 u^{\mathsf T} I u} \big] = \int \phi \, dN(u, I^{-1}) . $$ {#eq:cgla-limit-test}
So $\pi(h) = \bar\beta$, and $\pi(u) \le \alpha$ if $\dot\psi u < 0$. The laws $N(u, I^{-1})$ are continuous in $u$ in total variation. Hence $\pi$ is continuous, and $\pi(u) \le \alpha$ also if $\dot\psi u = 0$.

*The comparison point.* Let $v = \dot\psi I^{-1} \dot\psi^{\mathsf T} > 0$ and $h_0 = h - \frac{\dot\psi h}{v} \, I^{-1} \dot\psi^{\mathsf T}$. Then $\dot\psi h_0 = 0$, so $\pi(h_0) \le \alpha$. By @eq:cgla-gauss-ratio the logarithm of the ratio of $N(h, I^{-1})$ to $N(h_0, I^{-1})$ at $x$ is $(h - h_0)^{\mathsf T} I x = \frac{\dot\psi h}{v} \, \dot\psi x$ plus a constant. So the most powerful test of $h_0$ against $h$ rejects for large values of $\dot\psi X$ (@thm:hyt-neyman-pearson). This variable has the law $N(0, v)$ under $h_0$ and $N(\dot\psi h, v)$ under $h$. The test of the size $\alpha$ rejects for $\dot\psi X > \sqrt v \, z_\alpha$, and its power is $\Phi(\dot\psi h/\sqrt v - z_\alpha)$. The test $\phi$ has a size of at most $\alpha$, so $\bar\beta = \pi(h)$ is not larger.
:::

*The bound is reached.* Let the model satisfy the assumptions of @prop:cgla-noncentral for one condition $\gamma = \psi$. By @eq:cgla-one-sided the one-sided Wald test has the limit power @eq:cgla-bound for every $h$.

For one real parameter and $\psi(\theta) = \theta - \theta_0$ the bound is $\Phi(\sqrt I \, h - z_\alpha)$. By @thm:cgla-slope a test with the slope $c$ reaches it if and only if $c = \sqrt I$.

::: example ex:cgla-logistic (Wilcoxon's test for logistic data)
Let $F(x) = 1/(1 + e^{-x})$ with $f = F (1 - F)$, and shift it by $\theta$. The score at $0$ is $-f'/f = 2F - 1$. Under $f$ the variable $F(X_1)$ is uniform on $(0, 1)$, so $I = E(2 F(X_1) - 1)^2 = \frac13$. Also $\int f^2 = \int_0^1 u (1 - u) \, du = \frac16$. The slope of Wilcoxon's signed-rank test is $\sqrt{12} \int f^2 = 1/\sqrt3 = \sqrt I$. So for logistic data Wilcoxon's test reaches the bound.
:::

For data from the $t$ law with $3$ degrees of freedom none of the three tests reaches the bound (@fig:cgla-envelope).

::: figure fig:cgla-envelope {fig=p7-cgla-envelope width=0.85}
Shifts $h/\sqrt n$ of data from the $t$ law with $3$ degrees of freedom, at the level $5$ percent. The thick curve is the bound @eq:cgla-bound with $\sqrt I = 0.816$. Below it are the asymptotic power functions of Wilcoxon's signed-rank test (dashed, slope $0.796$), of the sign test (dotted, slope $0.735$) and of the t test (thin, slope $0.577$).
:::

## A model without a normal limit

::: proposition prop:cgla-uniform (The end of a uniform law) {lean="none: rests on def:cgla-contiguous"}
Let $P_\theta$ be the uniform law on $(0, \theta)$, let $\theta_0 > 0$ and $\theta_n = \theta_0 - h/n$ with $h \ge 0$. Let $M_n$ be the largest of the $n$ data and $Z_n = n (\theta_0 - M_n)$. Let $Z$ have the exponential law with the mean $\theta_0$.

1. Under $\theta_0$ we have $Z_n \Rightarrow Z$, and under $\theta_n$ we have $Z_n \Rightarrow h + Z$.
2. Under $\theta_0$, with chance $1$ for each $n > h/\theta_0$,
$$ \frac{dP^n_{\theta_n}}{dP^n_{\theta_0}} = \Big( 1 - \frac{h}{n \theta_0} \Big)^{-n} \mathbf{1} \{ Z_n > h \} \Rightarrow e^{h/\theta_0} \, \mathbf{1} \{ Z > h \} , $$ {#eq:cgla-uniform-ratio}
jointly for finitely many $h$. The limit is the likelihood ratio of the laws of $h + Z$ and $Z$.
3. $P^n_{\theta_n}$ is contiguous to $P^n_{\theta_0}$. For $h > 0$ the converse is false.
4. For $n > h/\theta_0$ the total variation distance of the two samples is $1 - (1 - \frac{h}{n \theta_0})^n$. It goes to $1 - e^{-h/\theta_0}$.
:::

::: proof
*Part 1.* For $x > 0$ and large $n$ we have $P_{\theta_0}(Z_n > x) = P_{\theta_0}(M_n < \theta_0 - \frac xn) = (1 - \frac{x}{n \theta_0})^n \to e^{-x/\theta_0}$. Under $\theta_n$ the variable $n(\theta_n - M_n) = Z_n - h$ goes to $Z$ in the same way, since $\theta_n \to \theta_0$.

*Part 2.* The density of the sample under $\theta$ is $\theta^{-n} \mathbf{1} \{ M_n < \theta \}$, and $M_n < \theta_n$ means $Z_n > h$. So the ratio is $(\theta_0/\theta_n)^n \mathbf{1} \{Z_n > h\}$. The factor goes to $e^{h/\theta_0}$. The function $z \mapsto \mathbf{1} \{z > h\}$ is continuous except at $h$, and $P(Z = h) = 0$. So @thm:wconv-mapping gives the joint limit. The density of $h + Z$ is $\frac{1}{\theta_0} e^{-(z - h)/\theta_0}$ for $z > h$, which is $e^{h/\theta_0}$ times that of $Z$.

*Part 3.* The limit $V$ in @eq:cgla-uniform-ratio has $E V = e^{h/\theta_0} P(Z > h) = 1$, and $P(V > 0) = e^{-h/\theta_0} < 1$ for $h > 0$. Now @thm:cgla-first-lemma gives both claims.

*Part 4.* Where the density under $\theta_n$ is positive, it is not smaller than the one under $\theta_0$. So the distance is $P_{\theta_0}(M_n \ge \theta_n) = 1 - (\theta_n/\theta_0)^n$.
:::

So for $h \ge 0$ the ratios have the limits of one observation from an exponential law with an unknown starting point $h$. The rate is $n$ and not $\sqrt n$, and there is no local asymptotic normality.

For $\theta_0 = 1$, $h = 1$ and $n = 100$ the distance is $1 - 0.99^{100} = 0.6340$, and the limit is $1 - e^{-1} = 0.6321$. The first number is also the power of a test of the size $0$. It rejects the hypothesis $\theta = 0.99$ if some value is larger than $0.99$, and the truth is $\theta = 1$.

::: check chk:cgla-test-bounds
1. Let $k = 2$, let $I$ have the diagonal $1, 1$ and the other entries $\rho$, and let $\psi(\theta) = \theta_1$. Find the bound. What does the unknown $\theta_2$ cost?
2. In that model a test keeps the level only at $\theta_0$ itself. What is the largest limit power at $h = (1, 1)$?
3. For the uniform law, find the limit of the total variation distance between the samples for $\theta_0$ and for $\theta_0 - h/\sqrt n$ with $h > 0$.
:::
