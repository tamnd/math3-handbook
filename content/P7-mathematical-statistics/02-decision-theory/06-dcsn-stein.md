---
title: Stein's phenomenon
---

Let $X$ have the law $N(\theta, \mathbf{1}_d)$ with $\theta \in \mathbb{R}^d$, and let the loss be the total squared error $\lvert a - \theta \rvert^2 = \sum_i (a_i - \theta_i)^2$. The rule $X$ has the risk $d$. In 1956 Charles Stein proved that it is not admissible for $d \ge 3$ [@stein1956a]. A few years later he and Willard James gave a formula for a better rule. This section proves their theorem with an identity that Stein found later [@stein1981].

## Stein's identity

For $d = 1$ the identity is one integration by parts: $\varphi_0'(x) = -x \, \varphi_0(x)$, so $\int x \, g(x) \, \varphi_0(x) \, dx = \int g'(x) \, \varphi_0(x) \, dx$. We need it for a function that is not smooth at one point of $\mathbb{R}^d$, so the hypotheses matter.

::: lemma lem:dcsn-stein-identity (Stein's identity) {lean="none: Mathlib has integration by parts, but not this identity for the normal law"}
Let $X$ have the law $N(\theta, \mathbf{1}_d)$, and let $g \colon \mathbb{R}^d \to \mathbb{R}^d$ be measurable. For each $i = 1, \ldots, d$ suppose:

1. on almost every line parallel to the $i$-th axis, $g_i$ is [[absolutely-continuous-function|absolutely continuous]] on each bounded interval;
2. $\partial_i g_i(X)$ and $(X_i - \theta_i) \, g_i(X)$ are integrable.

Then, with the divergence $\operatorname{div} g = \sum_i \partial_i g_i$,
$$ E_\theta \langle X - \theta, g(X) \rangle = E_\theta \operatorname{div} g(X) . $$ {#eq:dcsn-stein-identity}
If in addition $E_\theta \lvert g(X) \rvert^2 < \infty$, then the second part of 2 holds by itself, and
$$ E_\theta \lvert X + g(X) - \theta \rvert^2 = d + E_\theta \big( 2 \operatorname{div} g(X) + \lvert g(X) \rvert^2 \big) . $$ {#eq:dcsn-stein-risk}
:::

::: proof
By 1 the partial derivative $\partial_i g_i$ exists at almost every point of $\mathbb{R}^d$.

*One line.* Let $h \colon \mathbb{R} \to \mathbb{R}$ be absolutely continuous on each bounded interval, let $s \in \mathbb{R}$ and $w(t) = \varphi_0(t - s)$, and let $h' w$ and $(t - s) h w$ be integrable on $\mathbb{R}$. Then $hw$ is absolutely continuous on bounded intervals, with the derivative $h' w - (t - s) h w$. So for $a < b$ @thm:ldiff-ftc gives
$$ h(b) w(b) - h(a) w(a) = \int_a^b \big( h'(t) - (t - s) h(t) \big) w(t) \, dt . $$ {#eq:dcsn-one-line}
For $b \to \infty$ the right side converges, so $h(b) w(b)$ has a limit. If the limit was not $0$, then $\lvert (t - s) h(t) w(t) \rvert$ would be larger than a positive constant for all large $t$, and it would not be integrable. So the limit is $0$. In the same way $h(a) w(a) \to 0$ for $a \to -\infty$. Hence $\int h' w = \int (t - s) h w$.

*All lines.* Fix $i$. The density of $X$ is the product of the $\varphi_0(x_k - \theta_k)$. By 2 and Fubini's theorem (@thm:fub-fubini), on almost every line parallel to the $i$-th axis the function $h(t) = g_i(x_1, \ldots, t, \ldots, x_d)$ satisfies the hypotheses of the first step with $s = \theta_i$. So the two integrals over the line agree. Integrate over the other coordinates, which gives $E_\theta (X_i - \theta_i) g_i(X) = E_\theta \, \partial_i g_i(X)$, and add over $i$.

*The risk.* If $E_\theta \lvert g(X) \rvert^2 < \infty$, then $(X_i - \theta_i) g_i(X)$ is a product of two variables with finite second moments, so it is integrable. Expand $\lvert (X - \theta) + g(X) \rvert^2$ and use @eq:dcsn-stein-identity for the middle term.
:::

Condition 2 cannot be shortened to the integrability of $\partial_i g_i(X)$. For $d = 2$ and $g(x) = (c(x_2), 0)$ the divergence is $0$. If $c(X_2)$ is not integrable, for example $c(x_2) = e^{x_2^2}$, then the left side of @eq:dcsn-stein-identity has no meaning.

The right side of @eq:dcsn-stein-risk is the mean of $d + 2 \operatorname{div} g(X) + \lvert g(X) \rvert^2$, which does not contain $\theta$. So a person can compute from the data an unbiased estimate of the risk of the rule that was used.

## The theorem of James and Stein

To make the risk smaller than $d$, we look for a $g$ with $2 \operatorname{div} g + \lvert g \rvert^2 < 0$ everywhere. The next theorem finds one of the form $-c x/\lvert x \rvert^2$.

::: theorem thm:dcsn-james-stein (James and Stein) {lean="none: Mathlib has no estimators for the normal mean"}
Let $X$ have the law $N(\theta, \mathbf{1}_d)$ with $d \ge 3$. The rule
$$ \delta_{JS}(X) = \Big( 1 - \frac{d - 2}{\lvert X \rvert^2} \Big) X , \qquad \delta_{JS}(0) = 0 , $$ {#eq:dcsn-james-stein}
has the risk
$$ R(\theta, \delta_{JS}) = d - (d - 2)^2 \, E_\theta \lvert X \rvert^{-2} < d \qquad \text{for every } \theta \in \mathbb{R}^d . $$ {#eq:dcsn-james-stein-risk}
So $X$ is not admissible. At $\theta = 0$ the risk of $\delta_{JS}$ is $2$, for every $d \ge 3$.
:::

::: proof
*A finite mean.* The density of $X$ is at most $1$. In polar coordinates the integral of $\lvert x \rvert^{-2}$ over the unit ball is a constant times $\int_0^1 r^{d - 3} \, dr$, which is finite for $d \ge 3$. Outside of the ball $\lvert x \rvert^{-2} \le 1$. So $E_\theta \lvert X \rvert^{-2} < \infty$, and it is positive.

*The hypotheses of the lemma.* Let $g(x) = -(d - 2) x/\lvert x \rvert^2$ and $g(0) = 0$. A line parallel to an axis that does not contain $0$ lies in the set where $g$ is smooth, so condition 1 holds. For $x \ne 0$
$$ \partial_i g_i(x) = -(d - 2) \Big( \frac{1}{\lvert x \rvert^2} - \frac{2 x_i^2}{\lvert x \rvert^4} \Big) , \qquad \operatorname{div} g(x) = -\frac{(d - 2)^2}{\lvert x \rvert^2} , \qquad \lvert g(x) \rvert^2 = \frac{(d - 2)^2}{\lvert x \rvert^2} . $$
All these functions are at most $(d - 2)^2/\lvert x \rvert^2$ in absolute value. So $\partial_i g_i(X)$ is integrable, and $E_\theta \lvert g(X) \rvert^2 < \infty$. Now @eq:dcsn-stein-risk is @eq:dcsn-james-stein-risk.

*The value at $0$.* Let $\theta = 0$ and use @eq:dcsn-stein-identity for $x/\lvert x \rvert^2$. The left side is $E_0 \, 1 = 1$, and the right side is $(d - 2) E_0 \lvert X \rvert^{-2}$. So $E_0 \lvert X \rvert^{-2} = \frac{1}{d - 2}$, and the risk is $d - (d - 2) = 2$.
:::

This is the **James-Stein estimator**. A **shrinkage estimator** is an estimator that moves the data toward a fixed point or toward a set, here toward $0$. The point is our choice. For each $v \in \mathbb{R}^d$ the rule $v + \delta_{JS}(X - v)$ has a risk below $d$ for every $\theta$, and the gain is large if $\theta$ is near $v$.

To compute the risk, use that $\lvert X \rvert^2$ has a [[noncentral-chi-squared-distribution|noncentral chi-squared law]], which is a mixture over a Poisson variable $K$ with the mean $\frac12 \lvert \theta \rvert^2$ (@prop:nlm-noncentral-mean). Given $K = k$ it is a chi-squared law with $d + 2k$ degrees of freedom, and the last step of the proof with $d + 2k$ in place of $d$ gives the mean of its inverse. So
$$ E_\theta \lvert X \rvert^{-2} = E \, \frac{1}{d - 2 + 2K} \ge \frac{1}{d - 2 + \lvert \theta \rvert^2} , $$ {#eq:dcsn-poisson}
where the inequality is Jensen's. The next table has the risk for $d = 10$ from this formula. The rule $X$ has the risk $10$.

| $\lvert \theta \rvert^2$ | $0$ | $5$ | $10$ | $20$ | $40$ | $100$ |
| --- | --- | --- | --- | --- | --- | --- |
| risk of $\delta_{JS}$ | $2.00$ | $4.78$ | $6.21$ | $7.59$ | $8.62$ | $9.40$ |

For $d = 3$ the gain is smaller: the risk is $2.00$ at $\theta = 0$ and $2.59$ at $\lvert \theta \rvert^2 = 3$.

Where does the factor come from? Suppose that $\theta$ has the prior $N(0, \tau^2 \mathbf{1}_d)$. The Bayes rule is $\big( 1 - \frac{1}{1 + \tau^2} \big) X$. If we do not know $\tau^2$, we can estimate it. Under this prior $X$ has the law $N(0, (1 + \tau^2) \mathbf{1}_d)$, and by the value at $0$ the mean of $\frac{d - 2}{\lvert X \rvert^2}$ is $\frac{1}{1 + \tau^2}$. So $\delta_{JS}$ is the Bayes rule with an unbiased estimate of the unknown factor. The data of all coordinates together tell how far the $\theta_i$ are from $0$.

## A factor that is never negative

If $\lvert X \rvert^2 < d - 2$, then the factor in @eq:dcsn-james-stein is negative, and the rule changes the sign of all coordinates. It is better to stop at $0$.

::: proposition prop:dcsn-positive-part (The positive part) {lean="none: Mathlib has no estimators for the normal mean"}
Let $d \ge 3$, and let $\delta_+(X) = \max\big( 0, \, 1 - \frac{d - 2}{\lvert X \rvert^2} \big) X$. Then $R(\theta, \delta_+) < R(\theta, \delta_{JS})$ for every $\theta \in \mathbb{R}^d$.
:::

::: proof
Let $u(x) = \frac{d - 2}{\lvert x \rvert^2} - 1$ and $B = \{x : 0 < \lvert x \rvert^2 < d - 2\}$. On $B$ we have $u > 0$, $\delta_{JS}(x) = -u(x) x$ and $\delta_+(x) = 0$. Outside of $B$ the two rules agree almost everywhere. So
$$ R(\theta, \delta_{JS}) - R(\theta, \delta_+) = E_\theta \, \mathbf{1}_B(X) \big( \lvert u(X) X + \theta \rvert^2 - \lvert \theta \rvert^2 \big) = E_\theta \, \mathbf{1}_B(X) \big( u(X)^2 \lvert X \rvert^2 + 2 u(X) \langle X, \theta \rangle \big) . $$
All terms are integrable, since $u(x) \lvert x \rvert \le (d - 2)/\lvert x \rvert$ on $B$. The first term has a positive mean. For the second term note that $B$ and $u$ do not change under $x \mapsto -x$. The density $p_\theta$ of $X$ satisfies $p_\theta(x) = q(x) \, e^{\langle x, \theta \rangle}$ with an even function $q > 0$. Take the mean of the integral over $x$ and over $-x$:
$$ E_\theta \, \mathbf{1}_B(X) \, u(X) \langle X, \theta \rangle = \frac12 \int_B u(x) \, q(x) \, \langle x, \theta \rangle \big( e^{\langle x, \theta \rangle} - e^{-\langle x, \theta \rangle} \big) \, dx \ge 0 , $$
because $s (e^s - e^{-s}) \ge 0$ for each real $s$. So the difference of the risks is positive, also for $\theta = 0$.
:::

At $\theta = 0$ the risk falls from $2$ to $1.26$ for $d = 10$ and to $1.60$ for $d = 3$. @fig:dcsn-stein-risk shows both rules. The rule $\delta_+$ is not admissible either (stated, from [@brown1971a]): an admissible rule for this problem is a smooth function of $x$, and $\delta_+$ has a corner at $\lvert x \rvert^2 = d - 2$.

::: figure fig:dcsn-stein-risk {fig=p7-dcsn-stein-risk width=1.0 panels=2}
The total squared error of three rules for a normal mean in $\mathbb{R}^d$, as a function of $\lvert \theta \rvert^2$: the observation $X$ (thick line at the height $d$), the James-Stein rule (thin line) and its positive part (dashed). (a) $d = 3$. (b) $d = 10$. The curves of the two shrinkage rules start at $2$ and $1.60$ in (a), and at $2$ and $1.26$ in (b).
:::

## Eighteen batters

::: example ex:dcsn-players (Batting averages)
Bradley Efron and Carl Morris took the batting averages of 18 players after their first 45 times at bat in the season of 1970 [@efronmorris1975]. The task is to predict the average $p_i$ of each player for the rest of the season. A batting average is the share of hits. So $y_i$ has the variance $p_i(1 - p_i)/45$, and it is nearly normal.

The mean of the 18 averages is $\bar y = 0.265$. Take $v = \bar y (1 - \bar y)/45$ as the variance of all $y_i$, and shrink toward $\bar y$:
$$ z_i = \bar y + c \, (y_i - \bar y) , \qquad c = 1 - \frac{(18 - 3) \, v}{\sum_i (y_i - \bar y)^2} = 0.212 . $$ {#eq:dcsn-players}
The number $d - 2$ is replaced by $d - 3$, because $\bar y$ comes from the same data (@exr:dcsn-common-mean). For Roberto Clemente, who had $0.400$, this gives $0.294$, and he had $0.346$ in the rest of the season. For Thurman Munson $0.178$ becomes $0.247$, and he had $0.316$.

The sum of the squared errors is $\sum_i (y_i - p_i)^2 = 0.075$ for the first averages and $\sum_i (z_i - p_i)^2 = 0.021$ for the shrunken ones. The number $z_i$ is nearer to $p_i$ than $y_i$ for 16 of the 18 players. The other two are Swoboda and Rodriguez. @fig:dcsn-players shows all of them.
:::

::: figure fig:dcsn-players {fig=p7-dcsn-players width=0.75}
Three numbers for each of 18 players, joined by lines: the average $y_i$ after 45 times at bat (top), the shrunken value $z_i$ (middle), and the average $p_i$ for the rest of the season (bottom). The dotted vertical line is the common mean $0.265$. The two players for whom $y_i$ was nearer to $p_i$ have dashed lines.
:::

The computation is a short program.

```go file=examples/P7/risk/risk.go region=shrink
// ShrinkToMean moves each number of y to the mean of y by one common factor,
// which it returns too. The numbers have normal errors with the variance v.
func ShrinkToMean(y []float64, v float64) (z []float64, factor float64) {
	k, mean, spread := float64(len(y)), 0.0, 0.0
	for _, a := range y {
		mean += a / k
	}
	for _, a := range y {
		spread += (a - mean) * (a - mean)
	}
	factor = 1 - (k-3)*v/spread
	for _, a := range y {
		z = append(z, mean+factor*(a-mean))
	}
	return z, factor
}
```

::: pitfall pit:dcsn-one-coordinate (The gain is in the total)
Stein's phenomenon is a statement about the total squared error. The error of one coordinate can grow. Let $d = 10$ and $\theta = (3, 0, \ldots, 0)$. Then the total risk of $\delta_{JS}$ is below $10$, but the risk $E_\theta (\delta_{JS}(X)_1 - \theta_1)^2$ of the first coordinate is $2.84$, and $X_1$ has the risk $1$. A coordinate that is far from all others pays for the gain of the rest. If one $\theta_i$ is the reason for the experiment, the total error is the wrong loss.
:::

::: check chk:dcsn-stein
1. Use @eq:dcsn-stein-risk to find the risk of $cX$ for a real number $c$. Compare with a direct computation.
2. For $d = 2$, what does the formula @eq:dcsn-james-stein give? Why does the theorem say nothing about $d = 2$?
3. Let $X$ have the law $N(\theta, \sigma^2 \mathbf{1}_d)$ with a known $\sigma^2$. Write down the James-Stein rule and its risk at $\theta = 0$.
:::
