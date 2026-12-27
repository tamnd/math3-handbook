---
title: Two ways to define an estimator
---

An estimator can be the point where a criterion is largest, or the point where an equation holds. Both forms use only means over the sample.

## Means under two laws

Let $X_1, X_2, \ldots$ be independent with the law $P$ on a space $\mathcal{X}$. For a function $f$ on $\mathcal{X}$ with values in $\mathbb{R}$, $\mathbb{R}^k$ or a space of matrices we write
$$ P f = \int f \, dP , \qquad P_n f = \frac1n \sum_{i = 1}^n f(X_i) , \qquad G_n f = \sqrt n \, (P_n f - P f) . $$ {#eq:mzes-means}
Here $P_n$ is the empirical law, which gives each data point the mass $\frac1n$. If $Pf$ is finite, then $P_n f \to P f$ almost surely by the law of large numbers (@prop:slaw-iid-truncation). If $f$ has values in $\mathbb{R}^k$ and $P \lvert f \rvert^2 < \infty$, then $G_n f \Rightarrow N(0, \operatorname{Cov}_P f)$ by the central limit theorem (@thm:lind-multivariate).

Two symbols save words. A sequence of random vectors or matrices is $o_P(1)$ if it converges to $0$ in probability. It is $O_P(1)$ if it is bounded in probability: for each $\varepsilon > 0$ there is a number $M$ such that $P(\lvert Y_n \rvert > M) < \varepsilon$ for all large $n$. A sequence with a limit law is $O_P(1)$, and a product of a term $o_P(1)$ and a term $O_P(1)$ is $o_P(1)$. We write $o_P(1/\sqrt n)$ for $o_P(1)/\sqrt n$. Section 6.2 has the full calculus.

## The definition

::: definition def:mzes-estimators (M-estimators and Z-estimators)
Let $\Theta$ be a metric space, often a subset of $\mathbb{R}^k$, and let $\hat\theta_n$ be measurable functions of $X_1, \ldots, X_n$ with values in $\Theta$.

1. For each $\theta \in \Theta$ let $m_\theta \colon \mathcal{X} \to [-\infty, \infty)$ be measurable. The $\hat\theta_n$ are *M-estimators* for the criterion $m_\theta$ if
$$ P_n m_{\hat\theta_n} \ge \sup_{\theta \in \Theta} P_n m_\theta - o_P(1) . $$ {#eq:mzes-near-max}
2. For each $\theta \in \Theta$ let $\psi_\theta \colon \mathcal{X} \to \mathbb{R}^k$ be measurable. The $\hat\theta_n$ are **Z-estimators** for $\psi_\theta$ if they solve the **estimating equation**
$$ P_n \psi_{\hat\theta_n} = 0 , $$ {#eq:mzes-equation}
exactly or up to a small error that each theorem states.
:::

The letters stand for "maximum" and "zero". An M-estimator is a point where a mean of a criterion over the data is nearly largest. Near-maximizers are allowed, since a largest value need not exist, and since a computer finds only a near one. The supremum in @eq:mzes-near-max need not be measurable. Then the condition means that the difference of the two sides has a bound by measurable variables that converge to $0$ in probability. If a smooth criterion has its largest value in the interior, then its gradient is $0$ there. So with $\psi_\theta = \nabla_\theta m_\theta$ an M-estimator is a Z-estimator. The converse is false: a zero can be a lowest point.

## A list of examples

We often have a loss $\rho_\theta$ to make small. Then $m_\theta = -\rho_\theta$. This $\rho$ is not the affinity of Section 4.9.

| Estimator | Loss or criterion | $\psi_\theta(x)$ |
| --- | --- | --- |
| mean | $\rho = \frac12 (x - \theta)^2$ | $x - \theta$ |
| median | $\rho = \lvert x - \theta \rvert$ | $\operatorname{sgn}(x - \theta)$ |
| $\tau$-quantile | $\rho = (\tau - \mathbf{1}\{x < \theta\})(x - \theta)$ | $\tau - \mathbf{1}\{x < \theta\}$ |
| Huber | $\rho$ of @eq:mzes-huber-loss | $\max(-k, \min(k, x - \theta))$ |
| maximum likelihood | $m = \ln p_\theta(x)$ | the score $s_\theta(x)$ |
| moments | | $g(x) - E_\theta \, g(X)$ |
| least squares, $x = (z, y)$ | $\rho = \frac12 (y - z^{\mathsf T} \theta)^2$ | $z \, (y - z^{\mathsf T} \theta)$ |

The loss of the quantile, for $0 < \tau < 1$, is called the check function because its graph looks like a check mark. For $\tau = \frac12$ it is half the absolute value. Its lowest points are the $\tau$-quantiles, as in @prop:desc-median-minimizes for the median. Huber's loss is quadratic in the middle and linear outside,
$$ \rho(r) = \begin{cases} \frac12 r^2, & \lvert r \rvert \le k , \\ k \lvert r \rvert - \frac12 k^2, & \lvert r \rvert > k , \end{cases} \qquad r = x - \theta . $$ {#eq:mzes-huber-loss}
Its derivative is $r$ clipped at $-k$ and $k$. So a value far away pulls with the force $k$ and not more.

::: example ex:mzes-newcomb-huber (Huber's estimate for Newcomb's data)
The cut must be compared with the spread of the data. The median of the distances $\lvert x_i - 27 \rvert$ is the MAD, here $3$. For a normal law the standard deviation is $1.4826$ times the MAD (@def:desc-mad), so the scale of the data is about $4.448$. With $k = 1.345$ scale units the cut is $5.982$. The zero of the sum of the clipped distances is $27.38$, between the median and the mean without the two values. @fig:mzes-criteria shows the three criteria for these data.
:::

::: figure fig:mzes-criteria {fig=p7-mzes-criteria width=0.8}
Three criteria for Newcomb's data as functions of the center $\theta$: the sum of squares (solid), the sum of absolute values (dashed) and Huber's loss (dotted). From each curve its least value is subtracted, and the rest is divided by its value at $\theta = 34$. The lowest points are $26.21$, $27$ and $27.38$.
:::

## The target

By the law of large numbers $P_n m_\theta$ is near $P m_\theta$, and $P_n \psi_\theta$ is near $P \psi_\theta$. So the estimator should be near the point $\theta_0$ where $P m_\theta$ is largest, or where $P \psi_\theta = 0$. This point is the *target*. It depends on the law $P$ and on the criterion, and $P$ need not belong to a model.

- For the mean the target is the mean of $P$, for the median it is the median of $P$. For a symmetric law both are the center.
- For a skew law they differ. Then the choice of the equation is a choice of the question.
- For maximum likelihood in a right model $P = P_{\theta_0}$, the target is $\theta_0$. The next section proves this.

The target must be unique. If $P \psi_\theta = 0$ has two solutions, the data cannot say which one to take. We call the target *identified* if it is the only maximum point of $P m_\theta$, or the only zero of $P \psi_\theta$. For maximum likelihood this holds if the parameter is identifiable. The next section shows that a unique target is not enough: the values of $P m_\theta$ far away must also stay below the largest value.

::: check chk:mzes-definition
1. Which $\psi_\theta$ belongs to the pair (mean, variance) with $\theta = (\mu, v)$?
2. Newcomb's data have $28$ values below $27$ and $32$ above. Why is $P_n \psi_\theta = 0$ not solved exactly by the median?
3. What is the target of the $\tau$-quantile if $P$ has a continuous and strictly increasing distribution function?
:::
