---
title: Tilting and rare events
---

Let $p_n$ be a probability that tends to 0 as a parameter $n$ grows. By @eq:mcin-relative-error, crude Monte Carlo needs about $1/p_n$ draws for a fixed relative error. This section defines two ways for an estimator to do better, and proves that exponential tilting has the weaker one for the tail of a sum.

## Two kinds of efficiency

For each $n$, let $R_n$ be a random variable with $\mathbb{E} R_n = p_n > 0$, and let $p_n \to 0$. The mean of $N$ copies of $R_n$ has the relative variance $\operatorname{Var}(R_n)/(N p_n^2)$. The ratio $\mathbb{E} R_n^2 / p_n^2 = 1 + \operatorname{Var}(R_n)/p_n^2$ thus tells the cost of a fixed relative error.

::: definition def:imps-bounded-relative-error (Bounded relative error) {lean="none: Mathlib has no name for this property"}
The family $(R_n)$ has **bounded relative error** if $\sup_n \mathbb{E} R_n^2 / p_n^2 < \infty$.
:::

::: definition def:imps-logarithmic-efficiency (Logarithmic efficiency) {lean="none: Mathlib has no name for this property"}
The family $(R_n)$ is **logarithmically efficient** if

$$ \lim_{n \to \infty} \frac{\log \mathbb{E} R_n^2}{2 \log p_n} = 1 . $$
:::

Since $\mathbb{E} R_n^2 \ge (\mathbb{E} R_n)^2 = p_n^2$ and $\log p_n < 0$, the ratio in the limit is always at most 1. So logarithmic efficiency says that $\mathbb{E} R_n^2$ is not much larger than $p_n^2$ on the scale of exponents: for each $\varepsilon > 0$, $\mathbb{E} R_n^2 \le p_n^{2 - \varepsilon}$ for all large $n$. Bounded relative error implies it. If $\mathbb{E} R_n^2 \le C p_n^2$, then

$$ 1 \ge \frac{\log \mathbb{E} R_n^2}{2 \log p_n} \ge \frac{\log C}{2 \log p_n} + 1 \to 1 . $$

The crude record $R_n = \mathbf{1}_A$ with $\mathbb{P}(A) = p_n$ has $\mathbb{E} R_n^2 = p_n$, so the ratio is $\frac{1}{2}$. It is neither.

## The tilted estimator

Let $X_1, X_2, \ldots$ be i.i.d. real random variables, not constant, with the mean $m$ and a [[cumulant-generating-function|cumulant generating function]] $\Lambda$ that is finite on $\mathbb{R}$. Let $S_n = X_1 + \cdots + X_n$, let $a > m$, and let $p_n = \mathbb{P}(S_n \ge na)$. Its [[rate-function|rate function]] $I$ is given by @eq:ldev-rate.

The proposal is the [[exponential-tilting|exponential tilting]] of @def:ldev-tilted. In this section we write $\lambda$ for the tilt, where P3 writes $\theta$. Let $\Lambda'(\lambda) = a$. Under $\mathbb{P}_\lambda$ of part 2 of @prop:ldev-tilted-mean, the $X_i$ are i.i.d. with the mean $a$, so the event $\{S_n \ge na\}$ is no longer rare. The record is

$$ R_n = W_n \mathbf{1}\{S_n \ge na\} , \qquad W_n = e^{-\lambda S_n + n\Lambda(\lambda)} , $$ {#eq:imps-tilted-record}

and $\mathbb{E}_\lambda R_n = p_n$ by part 3 of @prop:ldev-tilted-mean. Here $W_n$ is the importance weight of the vector $(X_1, \ldots, X_n)$.

::: theorem thm:imps-log-efficiency (The tilted estimator is logarithmically efficient) {lean="none: the change of law is MeasureTheory.integral_toReal_rnDeriv_mul; Cramér's theorem is not in Mathlib"}
Under the assumptions above, let $\lambda \in \mathbb{R}$ satisfy $\Lambda'(\lambda) = a$. Then $\lambda > 0$, $0 < I(a) < \infty$, and

$$ \lim_{n \to \infty} \frac{1}{n} \log \mathbb{E}_\lambda R_n^2 = -2I(a) = 2 \lim_{n \to \infty} \frac{1}{n} \log p_n . $$

So the family $(R_n)$ under $\mathbb{P}_\lambda$ is logarithmically efficient.
:::

::: proof
*Plan.* The upper bound on $\mathbb{E}_\lambda R_n^2$ is @prop:ldev-importance, and the lower bound is $p_n^2$. Cramér's theorem gives the rate of $p_n$ for both.

*The sign of $\lambda$ and the value of $I(a)$.* By part 4 of @prop:ldev-tilted-mean, $\Lambda'$ is strictly increasing, and $\Lambda'(0) = m < a = \Lambda'(\lambda)$. So $\lambda > 0$. The function $\theta \mapsto \theta a - \Lambda(\theta)$ is concave with the derivative 0 at $\lambda$, so $I(a) = \lambda a - \Lambda(\lambda)$, which is finite. Since $\Lambda'' > 0$, the strict tangent inequality at $\lambda$ gives $0 = \Lambda(0) > \Lambda(\lambda) - \lambda a$. So $I(a) > 0$.

*A hit has positive probability.* If $\mathbb{P}(X_1 \ge a) = 0$, then $X_1 < a$ almost surely under $\mathbb{P}$, and also under $\mathbb{P}_\lambda$, which has the same null sets. Then the tilted mean $\Lambda'(\lambda)$ would be less than $a$. So $\mathbb{P}(X_1 \ge a) > 0$, and part 2 of @thm:ldev-cramer, [[cramer-theorem|Cramér's theorem]], gives $\frac{1}{n} \log p_n \to -I(a)$.

*Upper bound.* With $\theta = \lambda$ and $x = a$, @prop:ldev-importance gives $\operatorname{Var}_\lambda(R_n)/p_n^2 \le e^{-nI(a)}/p_n - 1$, that is $\mathbb{E}_\lambda R_n^2 \le e^{-nI(a)} p_n$. So

$$ \limsup_n \frac{1}{n} \log \mathbb{E}_\lambda R_n^2 \le -I(a) + \lim_n \frac{1}{n} \log p_n = -2I(a) . $$

*Lower bound.* $\mathbb{E}_\lambda R_n^2 \ge (\mathbb{E}_\lambda R_n)^2 = p_n^2$, so $\liminf_n \frac{1}{n} \log \mathbb{E}_\lambda R_n^2 \ge -2I(a)$.

*Efficiency.* Divide the two limits. Since $I(a) > 0$, $\log \mathbb{E}_\lambda R_n^2 / (2 \log p_n) \to (-2I(a))/(-2I(a)) = 1$.
:::

The proof uses the bound $W_n \le e^{-n(\lambda a - \Lambda(\lambda))}$ on the event, and $\lambda$ makes the exponent largest. A tilt with the mean $b > a$ makes the event likely, but the weights near $S_n = na$ are then larger than $e^{-nI(a)}$, and the exponent is lost; @exr:imps-shift-efficiency shows the same loss for one normal tail. For a two-sided event such as $\{\lvert S_n \rvert \ge na\}$ with standard normal steps, no single tilt is efficient, but the mixture of the tilts by $a$ and $-a$ is (@exr:imps-two-sided).

## A coin with 80 percent heads

Let the $X_i$ be fair coin tosses, with values 0 and 1, and let $a = 0.8$. Then $\Lambda(\theta) = \log\big( (1 + e^\theta)/2 \big)$, the tilt is $\lambda = \log 4 = 1.386294$, and $\mathbb{P}_\lambda$ tosses a coin with the head probability $0.8$. The rate is $I(0.8) = 0.8 \log 1.6 + 0.2 \log 0.4 = 0.192745$. Both $p_n$ and

$$ \mathbb{E}_\lambda R_n^2 = \mathbb{E}[W_n \mathbf{1}\{S_n \ge na\}] = \sum_{k \ge 0.8n} \binom{n}{k} 2^{-n} \, 4^{-k} \Big( \frac{5}{2} \Big)^n $$

are finite sums, and the Go program computes them exactly:

| $n$ | $p_n$ | $\frac{1}{n} \log p_n$ | $\frac{1}{n} \log \mathbb{E}_\lambda R_n^2$ | $\operatorname{Var}_\lambda(R_n)/p_n^2$ | $(1 - p_n)/p_n$ |
| --- | --- | --- | --- | --- | --- |
| 25 | $2.038658 \cdot 10^{-3}$ | $-0.24782$ | $-0.44825$ | $2.2693$ | $4.8952 \cdot 10^{2}$ |
| 100 | $5.579545 \cdot 10^{-10}$ | $-0.21307$ | $-0.40795$ | $5.1619$ | $1.7923 \cdot 10^{9}$ |
| 400 | $2.177241 \cdot 10^{-35}$ | $-0.19953$ | $-0.39283$ | $11.1075$ | $4.5930 \cdot 10^{34}$ |
| 1600 | $3.877349 \cdot 10^{-136}$ | $-0.19487$ | $-0.38776$ | $23.1018$ | $2.5791 \cdot 10^{135}$ |

The third column tends slowly to $-I(0.8) = -0.192745$ and the fourth to $-2I(0.8) = -0.38549$, as the theorem says. The last column is the relative variance of the crude record. The relative variance of the tilted record grows too, but only by a factor near 2 when $n$ grows by 4, about like $\sqrt{n}$. So the tilted estimator does not have bounded relative error here. The cost of a fixed relative error grows like $\sqrt{n}$ for the tilt and like $e^{0.19 n}$ for the crude method.

For $n = 100$ the bound of @prop:ldev-importance is $e^{-nI}/p_n - 1 = 6.6314$, above the exact $5.1619$. A run of $10^4$ tilted records with the seed $(2026, 8)$ gave $5.767914 \cdot 10^{-10}$ with the standard error $1.292 \cdot 10^{-11}$, which is $1.46$ standard errors from $p_{100}$. Crude Monte Carlo would need about $10^4 \cdot 1.7923 \cdot 10^9 / 5.1619 = 3.5 \cdot 10^{12}$ draws for the same relative error. @fig:imps-tilting shows why the tilt works: the tilted law puts its mass at the edge of the event.

::: figure fig:imps-tilting {fig=c13-imps-tilting width=0.85}
The law of $S_{100}$ for a fair coin (dots) and for the tilted coin with the head probability $0.8$ (circles), on a log scale. The event $S_{100} \ge 80$ lies right of the dashed line. The tilted law has its mean $na = 80$ on the line, so about half of the tilted runs hit the event.
:::

::: pitfall pit:imps-overshoot (A tilt that overshoots)
More tilt does not give more hits for free. A tilt past the edge $a$ makes almost every run a hit, but the weights $e^{-\lambda S_n + n\Lambda(\lambda)}$ near the edge become larger than $p_n$ by a factor that grows exponentially in $n$. Put the tilted mean at the point where the event is most likely to happen, which is the edge for a tail.
:::

::: check chk:imps-tilting

1. Is the crude record of a rare event logarithmically efficient? Give the limit in @def:imps-logarithmic-efficiency.
2. For normal increments $\mathcal{N}(0, 1)$ and $a > 0$, find $\lambda$ and the tilted law.
3. In the table, by what factor does the crude relative variance grow when $n$ goes from 100 to 400? Compare it with $e^{300 I(0.8)}$.
:::
