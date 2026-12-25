---
title: Efficiency
---

A rank test keeps its level for every continuous law. What does it lose in power when the data are normal, and what does it gain when they are not? This section measures the loss by a ratio of sample sizes and proves that for the Wilcoxon test against the $t$ test it is never large.

## Asymptotic relative efficiency

Take a one-sample problem with the density $f(x - \theta)$, where $f$ is symmetric about 0 with variance $\sigma^2$, and test $H_0 : \theta = 0$ against $\theta > 0$. Two tests of the level $\alpha$ can be compared by the sample sizes they need for the same [[power-function|power]] at the same alternative. For a fixed alternative both powers tend to 1, so the comparison uses alternatives that approach $H_0$ as $n$ grows.

::: definition def:perm-are (Asymptotic relative efficiency) {lean="none: a limit of the least sample sizes over all levels, powers and sequences of alternatives; the module has no families of tests with their power functions"}
Fix $\alpha$ and a power $\beta \in (\alpha, 1)$. For alternatives $\theta_\nu \to 0$, let $n_1(\nu)$ and $n_2(\nu)$ be the smallest sample sizes for which tests 1 and 2 of the level $\alpha$ reach the power $\beta$ at $\theta_\nu$. The **asymptotic relative efficiency** of test 2 with respect to test 1 is the limit of $\frac{n_1(\nu)}{n_2(\nu)}$, when it exists and does not depend on $\alpha$, $\beta$ and the sequence $\theta_\nu$.
:::

An efficiency of 0.9 means that test 2 needs about $\frac{1}{0.9} = 1.11$ times as many observations as test 1. Pitman's method computes it from the means and the variances of the statistics [@vandervaart1998, Chapter 14]. Suppose a test rejects for large $T_n$, and near $\theta = 0$, $\sqrt n \, (T_n - \mu(\theta))/\tau(\theta)$ tends to the standard normal law, uniformly enough in $\theta$, with $\mu$ differentiable and $\tau$ continuous. The efficacy of the test is $e = \frac{\mu'(0)^2}{\tau(0)^2}$, and the efficiency of test 2 with respect to test 1 is $\frac{e_2}{e_1}$. We use this result without proof.

::: proposition prop:perm-are-sign (The efficiency of the sign test) {lean="none: rests on def:perm-are"}
Let $f$ be continuous at 0 with $f(0) > 0$. The efficiency of the sign test with respect to the [[t-test]] (@prop:hyt-t-test) is $4 \sigma^2 f(0)^2$. For the normal law it is $\frac{2}{\pi} = 0.637$.
:::

::: proof
For the $t$ test take $T_n = \bar X$: $\mu(\theta) = \theta$ and $\tau = \sigma$, so $e_t = \frac{1}{\sigma^2}$. Replacing $\sigma$ with the sample standard deviation does not change the limit, by Slutsky's theorem (@thm:sdist-slutsky). For the sign test take $T_n = \frac Sn$, a mean of the indicators $1\{X_i > 0\}$: $\mu(\theta) = P_\theta(X > 0) = \int_{-\theta}^\infty f(x) \, dx$, so $\mu'(0) = f(0)$, and $\tau(0) = \frac12$. So $e_s = 4 f(0)^2$, and the ratio is $4 \sigma^2 f(0)^2$. For the normal law, $f(0) = \frac{1}{\sigma \sqrt{2\pi}}$ gives $\frac{4}{2\pi}$.
:::

So for normal data the sign test needs about $\frac{\pi}{2} = 1.57$ times as many observations as the $t$ test. For the Laplace law $f(x) = \frac12 e^{-|x|}$, with $\sigma^2 = 2$ and $f(0) = \frac12$, the efficiency is 2.

For the signed-rank test the same method gives the efficacy $12 \bigl(\int f^2\bigr)^2$, and the efficiency with respect to the $t$ test is
$$ e_{W, t}(f) = 12 \, \sigma^2 \Bigl( \int_{-\infty}^\infty f(x)^2 \, dx \Bigr)^2 . $$ {#eq:perm-are-wilcoxon}
The same value holds for the rank-sum test against the [[two-sample-t-test]] (@prop:hyt-two-sample) [@hodges1956]. For the normal law $\int f^2 = \frac{1}{2 \sigma \sqrt \pi}$, so $e_{W,t} = \frac{3}{\pi} = 0.955$. For the Laplace law it is 1.5, and for the [[cauchy-distribution|Cauchy law]] the $t$ test fails and the efficiency is infinite.

## The bound of Hodges and Lehmann

::: theorem thm:perm-hodges-lehmann-bound (The efficiency of the Wilcoxon test is at least 0.864)
For every density $f$ with a finite variance $\sigma^2 > 0$,
$$ 12 \, \sigma^2 \Bigl(\int f^2\Bigr)^2 \ge \frac{108}{125} = 0.864 , $$
with equality for $f(x) = \frac{3}{20\sqrt5} (5 - x^2)$ on $[-\sqrt5, \sqrt5]$ and 0 elsewhere.
:::

::: proof
Moving $f$ does not change $\int f^2$ or $\sigma^2$, and $f_c(x) = \frac1c f(\frac xc)$ has $\int f_c^2 = \frac1c \int f^2$ and the variance $c^2 \sigma^2$. So the left side does not change under these maps, and we may assume that $f$ has the mean 0 and the variance 1. Then $\int f = 1$ and $\int x^2 f = 1$.

Let $a = \frac{3}{20\sqrt5}$, $g(x) = a(5 - x^2)$ for all $x$, and $h = \max(g, 0)$, the density of the statement. For every $x$, $(f - h)^2 \ge 0$ gives $f^2 \ge 2fh - h^2$, and $f \ge 0$ with $h \ge g$ gives $fh \ge fg$. Hence
$$ \int f^2 \ge 2 \int f g - \int h^2 = 2a(5 - 1) - \int h^2 = \frac{6}{5\sqrt5} - \int h^2 . $$
A direct integration gives $\int h^2 = a^2 \int_{-\sqrt5}^{\sqrt5} (5 - x^2)^2 \, dx = a^2 \cdot \frac{80\sqrt5}{3} = \frac{3}{5\sqrt5}$. So $\int f^2 \ge \frac{3}{5\sqrt5}$, and $12 (\int f^2)^2 \ge 12 \cdot \frac{9}{125} = \frac{108}{125}$. For $f = h$ every step is an equality, and $h$ has the variance 1.
:::

::: lean thm:perm-hodges-lehmann-bound
:::

Hodges and Lehmann proved this bound in 1956 [@hodges1956]. In the worst case the Wilcoxon test needs $\frac{125}{108} = 1.16$ times as many observations as the $t$ test, and for heavy tails it can need far fewer. The sign test has no such floor: for the uniform law, $4 \sigma^2 f(0)^2 = \frac13$.

## Power by simulation

The efficiency is a limit for small shifts and large samples. @fig:perm-power computes the power for $n = 20$ by simulation. For normal data the $t$ test and the Wilcoxon test are close (power 0.56 and 0.54 at the shift 0.5), and the sign test lags (0.39). For Cauchy data the order turns: at the shift 1, the $t$ test has the power 0.18, the Wilcoxon test 0.51 and the sign test 0.62. The Cauchy law has $4 f(0)^2 = \frac{4}{\pi^2}$ against $12 (\int f^2)^2 = \frac{3}{\pi^2}$ for the Wilcoxon test, so the sign test is the better of the two there.

::: figure fig:perm-power {fig=p2-perm-power width=0.82}
The power of the two-sided one-sample tests at the level 0.05 for $n = 20$ and a shift $\theta$, from 2000 samples at each $\theta$ (seed 85). The curves are the $t$ test (solid), the Wilcoxon signed-rank test (dashed) and the sign test (dotted). (a) Normal data. (b) Cauchy data.
:::

The rank tests cost little when the data are normal and protect against heavy tails. This is the case for them made by the numbers of this section.

::: check chk:perm-efficiency
1. If the efficiency of test 2 with respect to test 1 is 0.637, about how many observations does test 2 need when test 1 needs 100?
2. Find the efficiency of the sign test with respect to the $t$ test for the logistic density $f(x) = \frac{e^{-x}}{(1 + e^{-x})^2}$, with variance $\frac{\pi^2}{3}$.
3. Why does the proof of @thm:perm-hodges-lehmann-bound need $h \ge g$ and not only $h = g$ on $[-\sqrt5, \sqrt5]$?
:::
