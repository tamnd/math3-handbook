---
title: An estimator that seems too good
---

Is the mean of a normal sample the best estimator of $\theta$ for large $n$? One example shows that the question needs care.

## Hodges's estimator

Let $X_1, \ldots, X_n$ be independent with the law $N(\theta, 1)$. **Hodges's estimator** changes the mean $\bar X$ to $0$ if it is small:
$$ T_n = \begin{cases} \bar X & \text{if } \lvert \bar X \rvert \ge n^{-1/4} , \\ 0 & \text{if } \lvert \bar X \rvert < n^{-1/4} . \end{cases} $$ {#eq:cvlm-hodges}

The number $\sqrt n \, (\bar X - \theta)$ has the law $N(0, 1)$. So $\bar X$ is off by about $1/\sqrt n$, and the cut $n^{-1/4}$ is much larger than that.

- If $\theta = 0$, then $\lvert \bar X \rvert < n^{-1/4}$ means $\lvert \sqrt n \bar X \rvert < n^{1/4}$. The chance of this goes to $1$, so $\sqrt n \, T_n \to 0$ in probability.
- If $\theta \ne 0$, the chance of $\lvert \bar X \rvert < n^{-1/4}$ goes to $0$. So $\sqrt n \, (T_n - \theta) \Rightarrow N(0, 1)$, as for the mean.

The limit law is the same as that of the mean for each $\theta \ne 0$, and at $\theta = 0$ it is the mass $1$ at the point $0$. Let $\theta$ be a parameter with the information $I(\theta)$. A **superefficient estimator** at $\theta_0$ is one for which $\sqrt n \, (T_n - \theta_0)$ has under $\theta_0$ a limit law with a smaller mean square than $I(\theta_0)^{-1}$. This is the variance in the limit law of the [[maximum-likelihood-estimator|maximum likelihood estimator]] under the conditions of Chapter 5. Here $I(\theta) = 1$, and $T_n$ is superefficient at $0$.

So the following claim is false: "if $\sqrt n \, (T_n - \theta)$ has a normal limit law for each $\theta$, then its variance is at least $I(\theta)^{-1}$ for each $\theta$".

## The price

Let $n$ be fixed and look at all $\theta$. The mean has $n E_\theta (\bar X - \theta)^2 = 1$ everywhere. For $T_n$ this number has an exact formula (@prop:cvlm-hodges), and @fig:cvlm-hodges shows it. It is very small at $0$ and large near the cut:

| $n$ | cut $n^{-1/4}$ | $n E T_n^2$ at $\theta = 0$ | largest $n E_\theta (T_n - \theta)^2$ | at $\theta =$ |
| --- | --- | --- | --- | --- |
| $100$ | $0.316$ | $0.0186$ | $5.58$ | $0.297$ |
| $400$ | $0.224$ | $0.0002$ | $11.4$ | $0.199$ |
| $10{,}000$ | $0.100$ | $0.0000$ | $68.9$ | $0.088$ |
| $1{,}000{,}000$ | $0.032$ | $0.0000$ | $858$ | $0.030$ |

If $\theta$ is a little smaller than the cut, the estimator is often $0$, and then it misses $\theta$ by almost $n^{-1/4}$. This is $n^{1/4}$ times the usual error. The bad place moves to $0$ as $n$ grows. A limit for one fixed $\theta$ does not see it.

## Two ways to ask

A theorem that says "nothing is better than the mean" must compare estimators at all parameters $\theta_0 + h/\sqrt n$ together. At this distance a sample of $n$ data cannot tell the parameters apart with certainty (Chapter 10). There are two ways:

- *Forbid it.* We admit only estimators whose scaled error has the same limit law for each $h$. Hodges's estimator is not of this kind. For these estimators the convolution theorem gives the form of all limit laws.
- *Take the worst case.* We admit all estimators and look at the largest risk over several $h$. The local asymptotic minimax theorem bounds it from below.

@fig:cvlm-chain shows the way to the two theorems.

::: figure fig:cvlm-chain {fig=p7-cvlm-chain width=0.95}
The proofs of the two main theorems, which stand in thick frames. An arrow says that the proof of the second result uses the first. The numbers are those of the sections. The results of Chapter 10 are shaded.
:::

::: check chk:cvlm-opening
1. For $n = 100$ the mean is $0.31$. What is $T_n$? What is it for $\bar X = 0.32$?
2. Change the cut to $n^{-1/2}$. Is $\sqrt n \, T_n \to 0$ in probability at $\theta = 0$?
3. Is the estimator that always says $5$ superefficient at some $\theta$?
:::
