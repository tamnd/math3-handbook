---
title: Exercises
---

::: exercise exr:jd-table-marginals {level=1}
A pair $(X, Y)$ has the joint pmf in the table below.

| | $X = 0$ | $X = 1$ | $X = 2$ |
| --- | --- | --- | --- |
| $Y = 0$ | 0.1 | 0.2 | 0.1 |
| $Y = 1$ | 0.2 | 0.3 | 0.1 |

1. Find the marginal pmfs of $X$ and $Y$.
2. Are $X$ and $Y$ independent?
3. Find $\mathbb{P}(X > Y)$ and $\operatorname{Cov}(X, Y)$.
:::

::: exercise exr:jd-cdf-rectangle {level=1}
A pair $(X, Y)$ with values in $[0, 1]^2$ has the joint distribution function $F(x, y) = \frac12 xy(x + y)$ for $0 \le x, y \le 1$.

1. Find the marginal distribution function $F_X$.
2. Find $\mathbb{P}(\frac12 < X \le 1, \ \frac12 < Y \le 1)$ with the rectangle formula of @thm:jd-joint-cdf-properties.
3. Compute $\frac{\partial^2 F}{\partial x \, \partial y}$, and compare it with @ex:jd-x-plus-y.
:::

::: exercise exr:jd-factor-check {level=1}
For each joint density, find the marginal densities and decide whether $X$ and $Y$ are independent.

1. $f(x, y) = e^{-x-y}$ for $x, y > 0$.
2. $f(x, y) = 8xy$ for $0 < x < y < 1$.
3. $f(x, y) = \frac14 (1 + xy)$ for $-1 \le x, y \le 1$.
:::

::: exercise exr:jd-sum-difference {level=1}
Let $X$ and $Y$ be the numbers on two fair dice, and let $U = X + Y$ and $V = X - Y$.

1. Find $\operatorname{Var}(U)$ and $\operatorname{Var}(V)$ with @thm:variance-of-sum.
2. Show that $\operatorname{Cov}(U, V) = 0$.
3. Are $U$ and $V$ independent? Compare $\mathbb{P}(U = 2, V = 1)$ with $\mathbb{P}(U = 2) \, \mathbb{P}(V = 1)$.
:::

::: exercise exr:jd-correlation-units {level=1}
Let $X$ and $Y$ have positive variances, and let $a, c \ne 0$ and $b, d \in \mathbb{R}$.

1. Prove that $\rho(aX + b, cY + d) = \rho(X, Y)$ when $ac > 0$, and $-\rho(X, Y)$ when $ac < 0$.
2. A table gives temperatures in degrees Celsius, and another table gives the same temperatures in degrees Fahrenheit, $F = 1.8\,C + 32$. Does the correlation of the temperature with the sales of ice cream depend on the table?
:::

::: exercise exr:jd-exponential-sum {level=2}
Let $X$ and $Y$ be independent with the law $\operatorname{Exp}(\lambda)$, with the density $\lambda e^{-\lambda x}$ for $x > 0$.

1. Prove with @thm:convolution-density that $X + Y$ has the density $\lambda^2 s e^{-\lambda s}$ for $s > 0$.
2. Prove by induction that a sum of $n$ independent $\operatorname{Exp}(\lambda)$ variables has the density $\lambda^n s^{n-1} e^{-\lambda s} / (n-1)!$ for $s > 0$, the gamma density of @def:gamma-law.
3. A lamp has a life $\operatorname{Exp}(1)$ in years, and there is one spare lamp. Find the probability that the two lamps together last more than 3 years.
:::

::: exercise exr:jd-indicator-covariance {level=2}
An urn has $N$ balls, and $K$ of them are red. Draw $n \le N$ balls without replacement, and let $I_i$ be the indicator that the $i$-th draw is red, with $p = K/N$.

1. Show that $\mathbb{P}(I_i = 1) = p$ and $\mathbb{P}(I_i = 1, I_j = 1) = \frac{K(K-1)}{N(N-1)}$ for $i \ne j$.
2. Find $\operatorname{Cov}(I_i, I_j)$ for $i \ne j$. Why is it negative?
3. Deduce the variance $np(1-p) \frac{N-n}{N-1}$ of the hypergeometric law from @thm:variance-of-sum.
:::

::: exercise exr:jd-min-max {level=2}
Let $U$ and $V$ be independent and uniform on $[0, 1]$, and let $m = \min(U, V)$ and $M = \max(U, V)$.

1. Find $\mathbb{E}[m]$ and $\mathbb{E}[M]$ with the density of @ex:jd-min-max-density.
2. Show that $mM = UV$, and find $\operatorname{Cov}(m, M)$.
3. Find $\operatorname{Var}(m)$ and $\rho(m, M)$.
:::

::: exercise exr:jd-binomial-sum {level=2}
Let $X \sim \operatorname{Bin}(m, p)$ and $Y \sim \operatorname{Bin}(n, p)$ be independent.

1. Prove that $X + Y \sim \operatorname{Bin}(m + n, p)$ with @prop:jd-convolution-pmf and the identity $\sum_k \binom{m}{k} \binom{n}{j-k} = \binom{m+n}{j}$.
2. Prove the identity by counting the ways to choose $j$ people from $m$ women and $n$ men.
3. Explain the result with $m + n$ independent trials.
:::

::: exercise exr:jd-sample-variance {level=2}
Let $X_1, \ldots, X_n$ be independent, with the same mean $\mu$ and the same variance $\sigma^2$, and let $\bar X = \frac1n \sum_i X_i$, with $n \ge 2$.

1. Show that $\sum_i (X_i - \bar X)^2 = \sum_i (X_i - \mu)^2 - n (\bar X - \mu)^2$.
2. Deduce that $S^2 = \frac{1}{n-1} \sum_i (X_i - \bar X)^2$ has $\mathbb{E}[S^2] = \sigma^2$, with @ex:jd-sample-mean.
3. Why does a statistician divide by $n - 1$ and not by $n$?
:::

::: exercise exr:jd-portfolio {level=2}
Two shares have the returns $X$ and $Y$, with the variances $\sigma_1^2 = 4$ and $\sigma_2^2 = 1$ and the correlation $\rho$. A portfolio puts the fraction $t$ of the money in the first share and $1 - t$ in the second, so its return is $tX + (1 - t) Y$.

1. Find the variance $v(t)$ of the return.
2. For $\rho = 0$, find the value of $t$ that makes $v(t)$ least, and the least variance. Compare it with both variances.
3. Do the same for $\rho = 0.5$ and $\rho = -1$.
:::

::: exercise exr:jd-lean-covariance {level=2 lean=true}
Mathlib defines the covariance `ProbabilityTheory.covariance X Y μ`, with the notation `cov[X, Y; μ]`, as the integral of $(X - \mathbb{E}[X])(Y - \mathbb{E}[Y])$. The theorem `ProbabilityTheory.IndepFun.covariance_eq_zero` is part 4 of @prop:jd-covariance-rules. Complete the proof. Then explain the hypotheses `MemLp X 2 μ` and `MemLp Y 2 μ` in the words of this chapter.

```lean
open MeasureTheory ProbabilityTheory

example {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω} {X Y : Ω → ℝ}
    (h : IndepFun X Y μ) (hX : MemLp X 2 μ) (hY : MemLp Y 2 μ) :
    cov[X, Y; μ] = 0 := by
  sorry
```
:::

::: exercise exr:jd-bertrand-sim {level=2 compute=true}
This exercise uses the package `examples/P1/bertrand`.

1. Run `Simulate` for the three models with $10^6$ chords, and compare the results with the table of @sec:jd-change-of-variables.
2. Add a fourth model: choose a point uniformly in the disc and a direction uniformly in $[0, \pi)$, independently, and take the chord through the point in this direction. Estimate the probability of a long chord.
3. Show that in the fourth model the distance of the chord from the centre is $R \lvert \sin \Phi \rvert$, with $R$ the distance of the point from the centre and $\Phi$ the angle between the direction and the radius. Compute the probability of a long chord exactly, and compare it with part 2.
:::

::: exercise exr:jd-convolution-general {level=3}
Let $(X, Y)$ have a joint density $f$, not necessarily a product.

1. Prove that $S = X + Y$ has the density $f_S(s) = \int_{-\infty}^{\infty} f(x, s - x) \, dx$. Follow the proof of @thm:convolution-density.
2. For $f(x, y) = x + y$ on $[0, 1]^2$, show that $f_S(s) = s^2$ for $0 \le s \le 1$ and $f_S(s) = s(2 - s)$ for $1 \le s \le 2$.
3. Check that $f_S$ integrates to 1, and find $\mathbb{E}[S]$ in two ways.
:::

::: exercise exr:jd-uncorrelated-dependent {level=3}
1. Let $\Theta$ be uniform on $[0, 2\pi)$, $X = \cos \Theta$ and $Y = \sin \Theta$. Show that $X$ and $Y$ are uncorrelated and dependent.
2. Let $X$ and $Y$ each take only two values. Prove that if $X$ and $Y$ are uncorrelated, then they are independent. Reduce to indicators with an affine map first.
3. Find two variables with three values each that are uncorrelated and dependent.
:::

::: exercise exr:jd-needle {level=3}
A floor has parallel lines at the distance 1. A needle of the length 1 falls on the floor. Let $D$ be the distance from the centre of the needle to the nearest line, uniform on $[0, \frac12]$, and let $\Theta$ be the angle between the needle and the lines, uniform on $[0, \pi)$ and independent of $D$.

1. Show that the needle crosses a line exactly when $D \le \frac12 \sin \Theta$.
2. Prove that the probability of a crossing is $\frac{2}{\pi}$.
3. Explain how $n$ throws of a needle give an estimate of $\pi$, and estimate the standard deviation of the estimate for $n = 1000$ with the variance of a binomial count.
:::

::: exercise exr:jd-ratio-cauchy {level=3}
(Link to N2, optional.) Let $X$ and $Y$ be independent and standard normal.

1. Write $(X, Y)$ in polar coordinates as in @sec:jd-change-of-variables. Show that $Y / X = \tan \Theta$, with $\Theta$ uniform on $[0, 2\pi)$.
2. Deduce that $Y / X$ has the Cauchy density $\frac{1}{\pi (1 + t^2)}$ of @def:cauchy-law.
3. The Cauchy law has no mean. Explain why the ratio of two variables with means can have no mean.
:::

::: exercise exr:jd-ellipse-probability {level=3}
(Link to N2, optional.) Let $(X, Y)$ have the standard bivariate normal distribution with the correlation $\rho$, and let $c > 0$.

1. Let $W = (Y - \rho X) / \sqrt{1 - \rho^2}$. Show that $X$ and $W$ are independent and standard normal, with part 3 of @prop:jd-bivariate-normal.
2. Show that $x^2 - 2\rho xy + y^2 = (1 - \rho^2)(x^2 + w^2)$ for $w = (y - \rho x)/\sqrt{1 - \rho^2}$.
3. Prove that the ellipse $x^2 - 2\rho xy + y^2 \le (1 - \rho^2) c$ has the probability $1 - e^{-c/2}$, with polar coordinates.
4. Find the values of $c$ for the probabilities $0.25$, $0.5$, $0.75$ and $0.95$ of @fig:jd-bivariate-normal-contours.
:::

::: exercise exr:jd-bertrand {level=4 source=bertrand1889}
In 1889 Joseph Bertrand asked for the probability that a random chord of a circle is longer than the side of the inscribed equilateral triangle, and gave three answers [@bertrand1889].

1. For the unit circle, find the distribution function of the length $L$ of the chord in each of the three models of @sec:jd-change-of-variables. Check the mean lengths $4/\pi$, $\pi/2$ and $4/3$.
2. In 1973 Edwin Jaynes argued that the problem has one answer when it describes straws thrown on a circle from far away [@jaynes1973]. Read his argument and explain which model he finds, and which invariance he asks for.
3. Throw a stick at random on a circle drawn on paper, 50 times or more, and record which chords are long. Which model do your data support? Discuss whether your throws were "random" in the sense of Jaynes.
:::

## Talk about it

- Explain to a friend why two numbers with correlation 0 can still depend on each other. Use the picture of @fig:jd-zero-correlation-dependent.
- Discuss with a partner: a newspaper reports a correlation of 0.3 between the hours of sleep and the marks of students. What does this number say, and what does it not say?
- Explain Bertrand's paradox to someone who knows no probability. Is the problem badly posed, or are the three answers answers to three different questions?
- Find two quantities in your daily life that you think are independent, and two that you think are correlated. How would you test this with data?
- Small project: measure the heights of some families, or use published data, and draw the heights of the children against the mean heights of the parents. Do you see the regression to the mean of @sec:jd-bivariate-normal?
