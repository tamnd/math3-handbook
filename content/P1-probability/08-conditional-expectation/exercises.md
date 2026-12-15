---
title: Exercises
---

::: exercise exr:ce-table {level=1}
The pair $(X, Y)$ has the joint probability mass function below.

| | $y = 0$ | $y = 1$ | $y = 2$ |
| --- | --- | --- | --- |
| $x = 0$ | 0.1 | 0.2 | 0.1 |
| $x = 1$ | 0.2 | 0.1 | 0.3 |

1. Find $p_{Y \mid X}(\cdot \mid 0)$ and $p_{Y \mid X}(\cdot \mid 1)$.
2. Find $\mathbb{E}[Y \mid X = x]$ for $x = 0, 1$, write $\mathbb{E}[Y \mid X]$ as a function of $X$, and check the tower rule.
3. Find $p_{X \mid Y}(\cdot \mid 2)$.
4. Are $X$ and $Y$ independent?
:::

::: exercise exr:ce-density {level=1}
Let $(X, Y)$ have the density $x + y$ on the square $[0, 1]^2$.

1. Find $f_X$ and $f_{Y \mid X}(\cdot \mid x)$.
2. Find $\mathbb{E}[Y \mid X = x]$, and check the tower rule.
3. Find $\mathbb{P}(Y > \frac12 \mid X = 0)$ and $\mathbb{P}(Y > \frac12 \mid X = 1)$.
:::

::: exercise exr:ce-dice {level=1}
Roll two fair dice $X_1$ and $X_2$, and let $S = X_1 + X_2$.

1. Find $\mathbb{E}[S \mid X_1]$ and $\operatorname{Var}(S \mid X_1)$.
2. Find the conditional law of $X_1$ given $S = 9$.
3. Explain why $\mathbb{E}[X_1 \mid S] = \mathbb{E}[X_2 \mid S]$, and deduce that $\mathbb{E}[X_1 \mid S] = \frac{S}{2}$.
:::

::: exercise exr:ce-two-heads {level=2}
Toss a fair coin until two heads in a row appear, and let $T$ be the number of tosses.

1. Condition on the first toss, and on the second when the first is a head, to show that $m = \mathbb{E}[T]$ satisfies $m = \frac12 (1 + m) + \frac14 \cdot 2 + \frac14 (2 + m)$. Find $m$.
2. Show that $\mathbb{P}(T > 2k) \le (\frac34)^k$, so that $m < \infty$.
3. Find the mean number of tosses until the pattern head, tail appears. Why is it smaller?
4. Find $\mathbb{E}[T]$ for a coin with the head probability $p$.
:::

::: exercise exr:ce-normal-regression {level=2}
The heights $X$ of fathers and $Y$ of their adult sons have a bivariate normal law with the means 175 cm, the standard deviations 7 cm and the correlation $\rho = 0.5$.

1. A father is 189 cm tall. Find the mean height of his son and its conditional standard deviation.
2. Find the probability that the son is taller than his father, given $X = 189$. Use $\Phi(1.15) \approx 0.875$.
3. A son is 189 cm tall. Find the mean height of his father.
4. Explain why parts 1 and 3 do not contradict each other.
:::

::: exercise exr:ce-binning-sim {level=2 compute=true}
This exercise uses the package `examples/P1/condmean` of @sec:ce-densities.

1. The point $(X, Y)$ with $Y \ge 0$ has the density $\frac2\pi$ on the upper half of the unit disc. Show that for $-1 \le a < b \le 1$,
$$ \mathbb{E}[Y \mid a \le X < b] = \frac{\int_a^b (1 - x^2) \, dx}{2 \int_a^b \sqrt{1 - x^2} \, dx} . $$
2. Run the estimate with $10^3$ and with $10^5$ points and 10 bins. How does the largest error over the bins change, and why?
3. Use 50 bins with $10^5$ points. Which bins are worse, and why?
4. Change the program to estimate $\mathbb{E}[\,|X| \mid Y = y]$ by bins of $Y$, and find the exact function.
:::

::: exercise exr:ce-lean-tower {level=2 lean=true}
In Mathlib, the conditional expectation of `Y` with respect to a σ-algebra `m` is `P[Y | m]`, from `MeasureTheory.condExp`, as in @def:ce-general with the σ-algebra `m` in place of $\sigma(X)$. The condition `hm : m ≤ m₀` says that `m` is a part of the σ-algebra of events. The tower rule is the theorem `MeasureTheory.integral_condExp`. Complete the proof.

```lean
open MeasureTheory

example {Ω : Type*} [m₀ : MeasurableSpace Ω] (P : Measure Ω) [IsProbabilityMeasure P]
    (m : MeasurableSpace Ω) (hm : m ≤ m₀) (Y : Ω → ℝ) :
    ∫ ω, (P[Y | m]) ω ∂P = ∫ ω, Y ω ∂P := by
  sorry
```
:::

::: exercise exr:ce-prediction {level=2}
Let $\mathbb{E}[X^2]$ and $\mathbb{E}[Y^2]$ be finite, with $\operatorname{Var}(X) > 0$.

1. Show that $\mathbb{E}[(Y - a - bX)^2]$ is smallest for $b = \operatorname{Cov}(X, Y)/\operatorname{Var}(X)$ and $a = \mathbb{E}[Y] - b \, \mathbb{E}[X]$, and that the smallest value is $\operatorname{Var}(Y)(1 - \rho^2)$, where $\rho$ is the correlation.
2. Show that if $\mathbb{E}[Y \mid X] = \alpha + \beta X$ for some numbers $\alpha$ and $\beta$, then $\alpha = a$ and $\beta = b$.
3. Find the best linear predictor of $Y$ from $X$ for the four tosses of @sec:ce-discrete.
:::

::: exercise exr:ce-poisson-split {level=2}
A shop has $N$ customers in a day, with $N$ Poisson with the mean $\lambda$ (@def:poisson). Each customer buys something with the probability $p$, independently of the others and of $N$. Let $K$ be the number of buyers and $L = N - K$, and let $q = 1 - p$.

1. Show that $\mathbb{P}(K = k, L = l) = e^{-p\lambda} \frac{(p\lambda)^k}{k!} \cdot e^{-q\lambda} \frac{(q\lambda)^l}{l!}$. What does this say about $K$ and $L$?
2. Find $\mathbb{E}[K \mid N]$ and $\mathbb{E}[N \mid K]$.
:::

::: exercise exr:ce-general-check {level=2}
Let $U$ be uniform on $(0, 1)$ and $W = \max(U, \frac12)$, as in @ex:ce-general-examples.

1. Check property 2 of @def:ce-general for the version $g(W)$ of $\mathbb{E}[U \mid W]$ given there.
2. Let $\tilde g = g$ except at the point $0.7$, where $\tilde g(0.7) = 5$. Is $\tilde g(W)$ also a version?
3. Can you change $g$ at the point $\frac12$ and still have a version?
:::

::: exercise exr:ce-variance-zero {level=2}
Let $\mathbb{E}[Y^2] < \infty$, and let $X$ be discrete or let $(X, Y)$ have a joint density.

1. Show that $\mathbb{E}[\operatorname{Var}(Y \mid X)] = \mathbb{E}[(Y - \mathbb{E}[Y \mid X])^2]$.
2. Deduce that $\operatorname{Var}(\mathbb{E}[Y \mid X]) = \operatorname{Var}(Y)$ exactly when $Y = \mathbb{E}[Y \mid X]$ with the probability 1.
:::

::: exercise exr:ce-slice-limit {level=3}
Let $(X, Y)$ have a joint density $f$, let $y$ be a number, and let $x$ be a point with $f_X(x) > 0$. Assume that $f_X$ and the function $F(s) = \int_{-\infty}^{y} f(s, t) \, dt$ are continuous at $x$. Show that
$$ \lim_{h \to 0^+} \mathbb{P}(Y \le y \mid x \le X \le x + h) = \int_{-\infty}^{y} f_{Y \mid X}(t \mid x) \, dt . $$
:::

::: exercise exr:ce-random-sum-variance {level=3}
1. Let $N$ be Poisson with the mean $\lambda$, independent of the independent terms $X_1, X_2, \dots$, which have one law with $\mathbb{E}[X_1^2] < \infty$. Show that $\operatorname{Var}(S) = \lambda \, \mathbb{E}[X_1^2]$ for $S = X_1 + \cdots + X_N$.
2. Toss a fair coin, let $X_i$ be the indicator of a head on toss $i$, and let $N$ be the toss of the first head. Show that $N$ is a stopping time and that $S = 1$. Compare $\operatorname{Var}(S)$ with $\mathbb{E}[N] \sigma^2 + \mu^2 \operatorname{Var}(N)$.
3. Explain which step of the proof of @thm:wald-identity fails in part 2.
:::

::: exercise exr:ce-wald-proof {level=3}
Let $X_1, X_2, \dots$ be independent with one law and the mean $\mu$, and let $N$ be a stopping time: for each $n$, the event $\{N = n\}$ is decided by $X_1, \dots, X_n$.

1. Show that $\{N \ge i\}$ is independent of $X_i$.
2. Let $N \le m$ for a number $m$. Prove $\mathbb{E}[S] = \mathbb{E}[N] \mu$ from $S = \sum_{i=1}^{m} X_i \mathbf{1}_{\{N \ge i\}}$.
3. Let the $X_i$ be nonnegative and $\mathbb{E}[N] < \infty$, with no bound on $N$. Apply part 2 to $\min(N, m)$, and let $m \to \infty$.
:::

::: exercise exr:ce-mean-independence {level=3}
Call $Y$ mean independent of $X$ when $\mathbb{E}[Y \mid X] = \mathbb{E}[Y]$. Let $X$ be discrete, and let $X$ and $Y$ have finite second moments.

1. Show that independence implies mean independence.
2. Show that mean independence implies $\operatorname{Cov}(X, Y) = 0$.
3. Let $X$ be uniform on $\{-1, 0, 1\}$ and $Y = X^2$. Show that $\operatorname{Cov}(X, Y) = 0$, but $Y$ is not mean independent of $X$. Is $X$ mean independent of $Y$?
4. Use the example after @prop:independent-conditioning to show that the first implication cannot be reversed.
:::

::: exercise exr:ce-conditional-jensen {level=3}
Let $X$ be discrete, let $\varphi$ be convex on $\mathbb{R}$, and let $Y$ and $\varphi(Y)$ have expectations.

1. Prove the conditional Jensen inequality $\varphi(\mathbb{E}[Y \mid X]) \le \mathbb{E}[\varphi(Y) \mid X]$.
2. Deduce $\mathbb{E}\big[\mathbb{E}[Y \mid X]^2\big] \le \mathbb{E}[Y^2]$ and $\mathbb{E}\big[|\mathbb{E}[Y \mid X]|\big] \le \mathbb{E}[|Y|]$.
3. Compare part 2 with the picture of @fig:ce-projection.
:::

::: exercise exr:ce-borel-kolmogorov {level=4 source=kolmogorov1933}
This exercise works out the paradox of @rem:ce-borel-kolmogorov, which Kolmogorov explained in 1933 [@kolmogorov1933, Chapter V]. A point is uniform on the unit sphere, with the longitude $\Lambda \in [-\pi, \pi)$ and the latitude $\Phi \in [-\frac\pi2, \frac\pi2]$.

1. The point $(\cos\varphi \cos\lambda, \cos\varphi \sin\lambda, \sin\varphi)$ moves by $\cos \varphi \, d\lambda$ and $d\varphi$ when the angles change by $d\lambda$ and $d\varphi$. Explain why the pair $(\Lambda, \Phi)$ has the density $\frac{1}{4\pi} \cos \varphi$.
2. Find the conditional law of $\Lambda$ given $|\Phi| < \varepsilon$, and its limit as $\varepsilon \to 0$.
3. Find the conditional law of $\Phi$ given $|\Lambda| < \varepsilon$, and its limit.
4. Turn the sphere so that the great circle of part 3 becomes the equator. Describe the two families of events of parts 2 and 3 in the new picture, and explain the different answers.
5. A device measures the latitude of the point with a small error, and reports "on the equator". Which answer applies? What would a device that measures the longitude report about the meridian?
:::

## Talk about it

- Explain to a friend, with the die and the coins, why the average of the group averages is the overall average. When does a plain average of group averages give the wrong answer?
- Discuss with a partner: a school reports that its students improve less in the second year than in the first, and a news story blames the teachers. How could regression towards the mean explain it? What data would settle the question?
- Discuss in a group the paradox of Borel and Kolmogorov. Is "a uniform point on a great circle" a well posed question? Each person should defend one answer.
- Small project: collect pairs of numbers from your life, such as the hours of sleep and the minutes of a morning run, or the temperature and the sales of a café. Bin the first number, average the second in each bin, and draw the bin means through the cloud of points. Show your picture to others and say what it can and cannot tell.
