---
title: Chernoff bounds for coins
---

The load of one bin is a sum of coins. Ball $t$ is in the bin $j$ or it is not, with the probabilities $\frac{1}{n}$ and $1 - \frac{1}{n}$. With $n$ balls the mean load is $1$, and we need the probability that the load is $10$ or more. This probability must be much smaller than $\frac{1}{n}$, since the union bound over the $n$ bins multiplies it by $n$. Chebyshev's inequality gives only $\operatorname{Var}(X_j)/81 \le \frac{1}{81}$, which does not depend on $n$. The method of Chernoff gives a bound that falls faster than any power of the threshold.

In this section $N$ is the number of coins, and $X_1, \dots, X_N$ are independent random variables with values in $\{0, 1\}$. We write $p_i = \mathbb{P}(X_i = 1)$, $X = X_1 + \dots + X_N$ and $\mu = \mathbb{E}X = p_1 + \dots + p_N$. The $p_i$ may differ. When they are all equal to $p$, the sum $X$ has the law $\operatorname{Bin}(N, p)$. The first part of @thm:chernoff-bound (P1 Chapter 10) says that $\mathbb{P}(X \ge a) \le e^{-ta} \, \mathbb{E}[e^{tX}]$ for each $t \ge 0$. For sums of coins the [[moment-generating-function|moment generating function]] has a simple bound, and the best $t$ gives the **multiplicative Chernoff bound**. It bounds the probability that $X$ exceeds its mean by a factor $1 + \delta$.

::: theorem thm:bins-chernoff (Multiplicative Chernoff bound) {lean="none: planned for Math3/D15/Ch02BallsBins.lean, which is not written yet"}
Let $N \ge 1$, and let $X_1, \dots, X_N$ be independent random variables with values in $\{0, 1\}$. Let $X = X_1 + \dots + X_N$ and $\mu = \mathbb{E}X$. Let $\mu_H$ be a number with $\mu_H \ge \mu$ and $\mu_H > 0$. Then for each $\delta > 0$

$$ \mathbb{P}\bigl(X \ge (1 + \delta)\mu_H\bigr) \le \Bigl( \frac{e^\delta}{(1 + \delta)^{1 + \delta}} \Bigr)^{\mu_H} . $$ {#eq:bins-chernoff}

In particular, if $\mu > 0$, the bound holds with $\mu_H = \mu$.
:::

::: proof
Fix $t > 0$. For each $i$,
$$ \mathbb{E}\bigl[e^{tX_i}\bigr] = 1 - p_i + p_i e^t = 1 + p_i (e^t - 1) \le \exp\bigl(p_i (e^t - 1)\bigr) , $$
since $1 + x \le e^x$ for every real $x$. The $X_i$ are independent, so the moment generating function of $X$ is the product of those of the $X_i$ (@thm:mgf-sum-independent). Hence
$$ \mathbb{E}\bigl[e^{tX}\bigr] = \prod_{i=1}^{N} \mathbb{E}\bigl[e^{tX_i}\bigr] \le \exp\bigl(\mu (e^t - 1)\bigr) \le \exp\bigl(\mu_H (e^t - 1)\bigr) . $$
The last step uses $\mu \le \mu_H$ and $e^t - 1 > 0$. Now apply the first part of @thm:chernoff-bound with $a = (1 + \delta)\mu_H$:
$$ \mathbb{P}\bigl(X \ge (1 + \delta)\mu_H\bigr) \le \exp\bigl(\mu_H (e^t - 1) - t (1 + \delta) \mu_H\bigr) . $$
Choose $t = \ln(1 + \delta)$, which is positive. Then $e^t - 1 = \delta$, and the exponent is $\mu_H \bigl(\delta - (1 + \delta)\ln(1 + \delta)\bigr)$. This is the logarithm of the right side of @eq:bins-chernoff.
:::

The choice of $t$ is the best one: the derivative of the exponent in $t$ is $\mu_H (e^t - 1 - \delta)$, and it vanishes at $t = \ln(1 + \delta)$. Write $\varphi(\delta) = (1 + \delta)\ln(1 + \delta) - \delta$. Then @eq:bins-chernoff reads $\mathbb{P}(X \ge (1 + \delta)\mu_H) \le e^{-\mu_H \varphi(\delta)}$, and $\varphi(\delta) > 0$ for $\delta > 0$, since $\varphi(0) = 0$ and $\varphi'(\delta) = \ln(1 + \delta) > 0$. One value comes back often. For $1 + \delta = e$ we get $\varphi(e - 1) = 1$, so

$$ \mathbb{P}(X \ge e \mu_H) \le e^{-\mu_H} . $$ {#eq:bins-chernoff-e}

The number $\mu_H$ helps when only an upper bound on the mean is known. Let $N = 200$, and let each $p_i$ be at most $\frac{1}{10}$, so $\mu \le 20$. With $\mu_H = 20$ and $\delta = 1$, @eq:bins-chernoff gives $\mathbb{P}(X \ge 40) \le (e/4)^{20} = 4.41 \cdot 10^{-4}$, whatever the $p_i$ are. A lower bound on $\mu$ does not help in this way for the upper tail.

The bound of @thm:bins-chernoff has the best exponent that its proof gives, but its form is hard to use. Three simpler forms follow.

::: corollary cor:bins-chernoff-forms (Simple forms of the bound) {lean="none: planned for Math3/D15/Ch02BallsBins.lean, which is not written yet"}
Let $X$ and $\mu$ be as in @thm:bins-chernoff, with $\mu > 0$.

1. For $0 < \delta \le 1$, $\mathbb{P}\bigl(X \ge (1 + \delta)\mu\bigr) \le e^{-\delta^2 \mu/3}$.
2. For every $R \ge 6\mu$, $\mathbb{P}(X \ge R) \le 2^{-R}$.
3. For $0 < \delta < 1$, $\mathbb{P}\bigl(X \le (1 - \delta)\mu\bigr) \le \Bigl( \dfrac{e^{-\delta}}{(1 - \delta)^{1 - \delta}} \Bigr)^{\mu} \le e^{-\delta^2 \mu/2}$.
:::

::: proof
Part 1. By @thm:bins-chernoff it is enough to show $\varphi(\delta) \ge \delta^2/3$ for $0 \le \delta \le 1$. Let $f(\delta) = \delta^2/3 - \varphi(\delta)$. Then $f(0) = 0$ and $f'(\delta) = \frac{2\delta}{3} - \ln(1 + \delta)$. Further $f''(\delta) = \frac{2}{3} - \frac{1}{1 + \delta}$, which is negative for $\delta < \frac{1}{2}$ and positive for $\delta > \frac{1}{2}$. So $f'$ decreases on $[0, \frac{1}{2}]$ and increases on $[\frac{1}{2}, 1]$, and its largest value on $[0, 1]$ is at an end point. Both end values are at most $0$: $f'(0) = 0$ and $f'(1) = \frac{2}{3} - \ln 2 < 0$. So $f' \le 0$ on $[0, 1]$, and $f(\delta) \le f(0) = 0$.

Part 2. Let $1 + \delta = R/\mu$, so $1 + \delta \ge 6$. Since $e^\delta \le e^{1 + \delta}$, @thm:bins-chernoff gives
$$ \begin{aligned} \mathbb{P}(X \ge R) &\le \Bigl( \frac{e^{1 + \delta}}{(1 + \delta)^{1 + \delta}} \Bigr)^{\mu} = \Bigl( \frac{e}{1 + \delta} \Bigr)^{(1 + \delta)\mu} \\ &\le \Bigl( \frac{e}{6} \Bigr)^{R} \le 2^{-R} , \end{aligned} $$
where the last step uses $e < 3$.

Part 3. Fix $t > 0$. The variable $e^{-tX}$ is positive, so Markov's inequality (@thm:markov-inequality) gives
$$ \begin{aligned} \mathbb{P}\bigl(X \le (1 - \delta)\mu\bigr) &= \mathbb{P}\bigl(e^{-tX} \ge e^{-t(1 - \delta)\mu}\bigr) \\ &\le e^{t(1 - \delta)\mu} \, \mathbb{E}\bigl[e^{-tX}\bigr] . \end{aligned} $$
As in the proof of @thm:bins-chernoff with $-t$ in place of $t$, $\mathbb{E}[e^{-tX}] \le \exp(\mu(e^{-t} - 1))$. Choose $t = -\ln(1 - \delta) > 0$, so $e^{-t} - 1 = -\delta$. The exponent of the bound is $\mu\bigl(-\delta - (1 - \delta)\ln(1 - \delta)\bigr)$, which gives the first bound. For the second, expand $\ln(1 - \delta) = -\sum_{k \ge 1} \delta^k/k$:
$$ \begin{aligned} (1 - \delta)\ln(1 - \delta) &= -\sum_{k \ge 1} \frac{\delta^k}{k} + \sum_{k \ge 1} \frac{\delta^{k+1}}{k} \\ &= -\delta + \sum_{k \ge 2} \frac{\delta^k}{k(k-1)} \ge -\delta + \frac{\delta^2}{2} . \end{aligned} $$
So $-\delta - (1 - \delta)\ln(1 - \delta) \le -\delta^2/2$.
:::

::: example ex:bins-chernoff-coins (A hundred fair coins)
Toss $N = 100$ fair coins, so $\mu = 50$. What is the probability of at least $75$ heads? Here $(1 + \delta)\mu = 75$ gives $\delta = \frac{1}{2}$. The table compares the exact tail with @thm:bins-chernoff, part 1 of @cor:bins-chernoff-forms, and Hoeffding's inequality (@thm:hoeffding), which gives $e^{-2s^2/N}$ for $X - \mu \ge s$. The second column does the same for $60$ heads, with $\delta = \frac{1}{5}$.

| Bound | $75$ heads | $60$ heads |
| --- | --- | --- |
| exact $\mathbb{P}(X \ge a)$ | $2.81814 \cdot 10^{-7}$ | $0.028444$ |
| @thm:bins-chernoff | $0.00447216$ | $0.390904$ |
| $e^{-\delta^2\mu/3}$ | $0.0155039$ | $0.513417$ |
| $e^{-2s^2/N}$ | $3.72665 \cdot 10^{-6}$ | $0.135335$ |

For fair coins Hoeffding's bound is the best of the three, as @fig:bins-chernoff shows. The multiplicative bound wins when $\mu$ is small compared with $N$. The load of one bin is such a case: $N = n$ balls and $\mu = 1$. Hoeffding's bound for a load of $1 + s$ is $e^{-2s^2/n}$, which is close to $1$ when $s$ is near $\ln n$. The bound of @thm:bins-chernoff with $\mu = 1$ and $a = 1 + \delta$ is $e^{\delta}/a^{a} \le (e/a)^a$, and this is smaller than $n^{-2}$ for $a$ near $3\ln n/\ln \ln n$. @sec:bins-max-load works this out.
:::

::: figure fig:bins-chernoff {fig=d15-bins-chernoff width=0.85}
Tails of the number $X$ of heads in $100$ fair coins, for $a = 51, \dots, 100$, on a scale of logarithms. The curves are the exact $\mathbb{P}(X \ge a)$ (solid), the bound of @thm:bins-chernoff (dashed), the form $e^{-\delta^2\mu/3}$ of @cor:bins-chernoff-forms (dotted) and Hoeffding's bound (dash and dot). The vertical line marks $a = 75$. All bounds lie above the exact tail.
:::

::: pitfall pit:bins-chernoff-half (The exponent one half)
The form $e^{-\delta^2\mu/2}$ is a bound for the lower tail only. For the upper tail the method gives $e^{-\mu\varphi(\delta)}$, and $\varphi(\delta) < \delta^2/2$ for every $\delta > 0$ (@exr:bins-chernoff-half). For $\delta = 1$ and $\mu = 10$, @eq:bins-chernoff is $0.0210$, while $e^{-\delta^2\mu/2} = e^{-5} = 0.00674$. Use the exponent $\frac{1}{3}$ of part 1 above the mean.
:::

::: check chk:bins-chernoff

1. Let $X \sim \operatorname{Bin}(N, p)$ with $Np = 5$. Bound $\mathbb{P}(X \ge 10)$ with part 1 of @cor:bins-chernoff-forms.
2. Which step of the proof of @thm:bins-chernoff uses that the $X_i$ are independent?
3. You know only that $\mu \le \mu_H$. Can you bound $\mathbb{P}(X \le (1 - \delta)\mu_H)$ with part 3?
:::
