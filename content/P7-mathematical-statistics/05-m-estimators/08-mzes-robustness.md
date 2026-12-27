---
title: Robustness
---

How much can a few wrong values change an estimate? One number answers this for a small share of wrong data, and another one for a large share. In this section and the next one the parameter is one real number, and $k$ is the constant of Huber's estimator.

## The influence of one value

Let $T$ be a map from laws to numbers, for example $T(P) = $ the median of $P$. The estimate is $T(P_n)$. Put a small mass $t$ at the point $x$. The **influence function** of $T$ at $P$ is the derivative
$$ \operatorname{IF}(x) = \lim_{t \downarrow 0} \frac{T((1 - t) P + t \delta_x) - T(P)}{t} , $$ {#eq:mzes-influence}
where it exists, and $\delta_x$ is the law with all mass at $x$. Its largest size $\sup_x \lvert \operatorname{IF}(x) \rvert$ is the **gross error sensitivity**. Frank Hampel introduced this curve [@hampel1974].

Let $T(P)$ be a zero $\theta_0$ of $P \psi_\theta$. We look for the zero $\theta(t)$ of $(1 - t) P \psi_\theta + t \psi_\theta(x)$. If $P \psi_\theta$ and $\psi_\theta(x)$ are continuously differentiable in $\theta$ near $\theta_0$, and $V \ne 0$, then the implicit function theorem (@thm:implicit-function) gives a differentiable $\theta(t)$ with $-V \theta'(0) + \psi_{\theta_0}(x) = 0$. So
$$ \operatorname{IF}(x) = V^{-1} \psi_{\theta_0}(x) . $$ {#eq:mzes-influence-zero}
This is the function in @eq:mzes-linear. For the estimators of Sections 5.4 and 5.7 the error is therefore a mean of influences, and the variance of the limit law is $P \operatorname{IF}^2$. For a general map $T$ a derivative along these lines does not prove a limit law.

::: example ex:mzes-influence (Five influence functions at the standard normal law)
Let $z = 0.6745$ be the upper quartile of $N(0, 1)$.

| Estimator | $\operatorname{IF}(x)$ | Sensitivity |
| --- | --- | --- |
| mean | $x$ | $\infty$ |
| median | $\operatorname{sgn}(x) / (2 \varphi_0(0))$ | $1.253$ |
| trimmed mean, $\alpha = \frac14$ | $2 \max(-z, \min(z, x))$ | $1.349$ |
| Huber, $k = 1.345$ | $\max(-k, \min(k, x)) / (2 \Phi(k) - 1)$ | $1.637$ |
| MAD | $\operatorname{sgn}(\lvert x \rvert - z) / (4 \varphi_0(z))$ | $0.787$ |

For the median and $x > 0$ the new median solves $(1 - t) \Phi(\theta) = \frac12$, so $\theta \approx \frac{t}{2 \varphi_0(0)}$. The trimmed mean cuts the values, but its influence is clipped and not $0$ outside: a far value moves the cut. The MAD estimates $z$, a scale. @fig:mzes-influence shows the five functions.
:::

::: figure fig:mzes-influence {fig=p7-mzes-influence width=0.95 panels=2}
Influence functions at $N(0, 1)$. (a) Four estimators of the center: the mean (thin line through all heights), the median (step), the mean trimmed by a quarter on each side (dashed) and Huber's estimator with $k = 1.345$ (thick). (b) The MAD, an estimator of scale. All except the mean are bounded.
:::

## The share of wrong data

The breakdown point of an estimate for given data $x_1, \ldots, x_n$ is $\frac{m}{n}$, where $m$ is the least number with this property: if $m$ of the values are replaced by arbitrary numbers, the estimate can be as large as we like in absolute value, or undefined. Hampel studied this number for laws [@hampel1971]. P2 computes it for the mean and the median (@exr:desc-breakdown). Huber's estimate is here the center of the interval of all zeros of $\sum_i \max(-c, \min(c, x_i - \theta))$, for a fixed cut $c > 0$ or for $c = 1.4826 \, k \operatorname{MAD}$. If the MAD is $0$, we take the median.

::: proposition prop:mzes-breakdown (Breakdown points) {lean="none: Mathlib has the median of a law, but no breakdown points"}
For every $n$ data the breakdown points are:

1. mean: $\frac1n$; median: $\lceil \frac n2 \rceil / n$; trimmed mean of @def:desc-trimmed-mean: $(g + 1)/n$ with $g = \lfloor \alpha n \rfloor$;
2. MAD, for $n \ge 2$: $\lceil \frac n2 \rceil / n$. If the data are distinct, the least number of replaced values that can make the MAD $0$ is $\lfloor \frac n2 \rfloor$;
3. Huber's estimate, with a fixed cut or with the MAD: $\lceil \frac n2 \rceil / n$.
:::

::: proof
Let $a$ be the largest $\lvert x_i \rvert$. We call the replaced values bad and the other ones good.

*Part 1.* One bad value moves the mean without a bound. If $g$ values are bad, each value that remains after trimming lies between two good ones, so the trimmed mean lies in $[-a, a]$. If $g + 1$ values are equal to $t$, at least one of them remains, and the trimmed mean grows with $t$. The same argument works for the median: with less than $\frac n2$ bad values it lies in $[-a, a]$. With $\lceil \frac n2 \rceil$ values $t$ it is at least $\frac12 (t - a)$ for $t \ge a$.

*Part 2.* With less than $\frac n2$ bad values the median lies in $[-a, a]$, and more than half of the distances to it are at most $2a$. So the MAD is at most $2a$. Now let $\lceil \frac n2 \rceil$ values be $t, 2t, 3t, \ldots$ for a large $t$. For even $n$ the median is at most $\frac12 (t + a)$ and at least $\frac12 (t - a)$, and all distances are at least $\frac12 (t - a) - a$. For odd $n$ the median is $t$, and all distances except one are at least $t - a$. In both cases the MAD grows with $t$. The MAD is $0$ if and only if more than $\frac n2$ values are equal to the median. With distinct data this needs one good value and $\lfloor \frac n2 \rfloor$ copies of it.

*Part 3.* Let $m < \frac n2$ values be bad. The MAD is at most $2a$ by part 2, so the cut $c$ is bounded in both cases. For $\theta > a + c$ the good terms of the sum are all $-c$, and the sum is at most $-(n - m) c + m c < 0$. The other side is the same. So all zeros lie in $[-a - c, a + c]$. If the cut is $0$, the median is in $[-a, a]$.

Now let $\lceil \frac n2 \rceil$ values be equal to $t > 3a$. If the MAD is $0$, the estimate is the median, which grows with $t$. Otherwise let $c > 0$ be the cut and $\theta < \frac12 (t - a)$. Put each good $x$ in a pair with one value $t$. Since $t - \theta > \theta - x$, the two terms of a pair have a sum that is at least $0$, and it is $0$ only if $x - \theta \le -c$. So the sum over all data is at least $0$ for these $\theta$, and a zero $\theta < \frac12 (t - a)$ satisfies $\theta \ge x + c > -a$. The interval of the zeros therefore ends at $\frac12 (t - a)$ or later and begins after $-a$. Its center is at least $\frac14 (t - 3a)$, and this grows with $t$.
:::

So one wrong value can ruin the mean. The median, the MAD and Huber's estimate bear almost one half of wrong data. A share of one half is a limit for every reasonable estimate of a center: then the data cannot say which half is the good one. For the MAD both sides matter. A scale $0$ is as useless as an infinite one, and in rounded data many values are equal.

## Center and scale together

Huber's cut needs a scale, and in practice the scale is estimated too. Let $\psi_1$ be odd, let $\psi_2$ be even, and let $\theta$ and $\sigma$ solve $P_n \psi_1(\frac{x - \theta}{\sigma}) = 0$ and $P_n \psi_2(\frac{x - \theta}{\sigma}) = 0$. For a law that is symmetric about $\theta_0$ the mean of $\psi_1 \psi_2$ is $0$. For smooth functions the two mixed derivatives in $V$ are means of the odd functions $u \psi_1'(u)$ and $\psi_2'(u)$, so they are $0$ too. So $V$ and $S$ are diagonal, and the error of the scale does not enter the limit law of the center. @exr:mzes-huber-scale proves this for Huber's estimator with any scale that has an error of the order $1/\sqrt n$. For skew laws the scale does enter.

::: check chk:mzes-robustness
1. For which $n$ is the breakdown point of the median exactly $\frac12$?
2. Newcomb's data have $n = 66$. How many wrong values can the mean trimmed with $\alpha = 0.1$ bear?
3. Half of a sample of counts is $0$. What can happen with the MAD?
:::
