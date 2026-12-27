---
title: Regular estimators
---

The limit law of a good estimator should not change when the parameter makes a small move. We turn this wish into a definition.

## The setting

In Sections 12.2 to 12.8 the data $X_1, X_2, \ldots$ are independent with the law $P_\theta$, $\theta \in \Theta \subseteq \mathbb{R}^k$, and $\theta_0$ is an inner point of $\Theta$. The model is differentiable in quadratic mean at $\theta_0$ (@def:cgla-dqm) with the score $s = s_{\theta_0}$ and the information $I = E_{\theta_0} [s \, s^{\mathsf T}]$. By @thm:cgla-lan it has local asymptotic normality at $\theta_0$, with
$$ \Delta_n = \frac{1}{\sqrt n} \sum_{i=1}^n s(X_i) \Rightarrow N(0, I) \quad \text{under } \theta_0 . $$

"Under $\theta_0 + h/\sqrt n$" means: under the law $P^n_{\theta_0 + h/\sqrt n}$ of $n$ data. This law exists for large $n$. We write $E_{n,h}$ for the mean under it.

We estimate $\psi(\theta)$, where $\psi \colon \Theta \to \mathbb{R}^m$ is differentiable at $\theta_0$. Its derivative is the $m \times k$ matrix $\dot\psi$. So for each $h \in \mathbb{R}^k$
$$ \sqrt n \, \big( \psi(\theta_0 + h/\sqrt n) - \psi(\theta_0) \big) \to \dot\psi h . $$ {#eq:cvlm-target}
An estimator $T_n$ is a measurable function of $X_1, \ldots, X_n$ with values in $\mathbb{R}^m$. It may also use a random number that is independent of the data and has the same law for each $\theta$. This does not change the likelihood ratios, so the proofs are the same.

## The definition

::: definition def:cvlm-regular (Regular estimator)
Estimators $T_n$ are **regular** for $\psi$ at $\theta_0$ if there is one law $L$ on $\mathbb{R}^m$ such that for every $h \in \mathbb{R}^k$
$$ \sqrt n \, \big( T_n - \psi(\theta_0 + h/\sqrt n) \big) \Rightarrow L \quad \text{under } \theta_0 + h/\sqrt n . $$ {#eq:cvlm-regular}
:::

The law $L$ may depend on $\theta_0$, but not on $h$. Let $S_n = \sqrt n \, (T_n - \psi(\theta_0))$ be the error with the old target. By @eq:cvlm-target the two errors differ by $\dot\psi h + o(1)$. So $T_n$ is regular with the limit law $L$ if and only if for every $h$
$$ S_n \Rightarrow S + \dot\psi h \quad \text{under } \theta_0 + h/\sqrt n , \qquad S \sim L . $$ {#eq:cvlm-shift}
If the true parameter moves, the estimator must move with it.

A reason to want this: let $L$ be known and continuous, and take an interval $T_n \pm c/\sqrt n$ for a real $\psi$. If $T_n$ is regular, its coverage has the same limit for each sequence $\theta_0 + h/\sqrt n$. If not, the coverage at $\theta_0$ says little about the coverage at near parameters.

::: example ex:cvlm-regular (The mean, the median and Hodges's estimator)
Take $P_\theta = N(\theta, 1)$ and $\psi(\theta) = \theta$.

The error $\sqrt n \, (\bar X - \theta)$ has the law $N(0, 1)$ for every $\theta$ and $n$. So the mean is regular at each $\theta_0$ with $L = N(0, 1)$. The law of the error of the median does not depend on $\theta$ either. It has the limit $N(0, \frac\pi2)$, so the median is regular (@exr:cvlm-median).

Let $T_n$ be Hodges's estimator and $\theta_0 = 0$. Under $h/\sqrt n$ the variable $\sqrt n \bar X$ has the law $N(h, 1)$. So the chance of $\lvert \sqrt n \bar X \rvert \ge n^{1/4}$ goes to $0$, and $T_n = 0$ with a chance that goes to $1$. Hence
$$ \sqrt n \, \Big( T_n - \frac{h}{\sqrt n} \Big) \to - h \quad \text{in probability under } h/\sqrt n . $$ {#eq:cvlm-hodges-limit}
The limit depends on $h$, so $T_n$ is not regular at $0$ (@fig:cvlm-regular). At each $\theta_0 \ne 0$ it is regular: under $\theta_0 + h/\sqrt n$ the chance of $T_n \ne \bar X$ goes to $0$.
:::

::: figure fig:cvlm-regular {fig=p7-cvlm-regular width=0.98 panels=2}
Distribution functions of the scaled error $\sqrt n \, (T_n - h/\sqrt n)$ under $h/\sqrt n$ for $n = 100$ values from $N(h/\sqrt n, 1)$. (a) The mean: one curve for all $h$. (b) Hodges's estimator for $h = 0$ (solid), $h = 1$ (dashed) and $h = 2$ (dotted). Most of the mass is at the point $-h$.
:::

## Estimators that are nearly sums

Most estimators of this book are sums up to a small error (@def:dlth-asymptotically-linear). For them the third lemma of Le Cam decides.

::: proposition prop:cvlm-linear-regular (Asymptotically linear estimators) {lean="none: Mathlib has no statistical models"}
Let $a \colon \mathcal{X} \to \mathbb{R}^m$ with $E_{\theta_0} a = 0$ and $E_{\theta_0} \lvert a \rvert^2 < \infty$, and let
$$ \sqrt n \, (T_n - \psi(\theta_0)) = \frac{1}{\sqrt n} \sum_{i=1}^n a(X_i) + o_P(1) \quad \text{under } \theta_0 . $$ {#eq:cvlm-linear}
Then $T_n$ is regular for $\psi$ at $\theta_0$ if and only if
$$ E_{\theta_0} [ a \, s^{\mathsf T} ] = \dot\psi . $$ {#eq:cvlm-condition}
In this case $L = N(0, E_{\theta_0} [a \, a^{\mathsf T}])$.
:::

::: proof
Let $C = E_{\theta_0} [a \, s^{\mathsf T}]$. By part 2 of @cor:cgla-linear the left side of @eq:cvlm-linear converges under $\theta_0 + h/\sqrt n$ to $N(C h, E_{\theta_0} [a \, a^{\mathsf T}])$. With @eq:cvlm-target the error with the new target converges to
$$ N \big( (C - \dot\psi) h , \; E_{\theta_0} [a \, a^{\mathsf T}] \big) . $$
Normal laws with different means are different. So the limit is the same for all $h \in \mathbb{R}^k$ if and only if $(C - \dot\psi) h = 0$ for all $h$.
:::

The function $a$ is the [[influence-function|influence function]] of the estimator. The condition @eq:cvlm-condition says that the covariance of the estimator with the score is the derivative of the target. For unbiased estimators this was the first step to the information bound (@lem:unbi-interchange).

::: example ex:cvlm-mean-sum (Two sums in the normal model)
Let $P_\theta = N(\theta, 1)$ and $\theta_0 = 0$, so $s(x) = x$. The mean has $a(x) = x$ and $E_0 [a s] = 1 = \dot\psi$. The estimator $\frac12 \bar X$ has $a(x) = \frac12 x$ and $E_0 [a s] = \frac12$. It is not regular at $0$. Its scaled error under $h/\sqrt n$ has the law $N(-\frac12 h, \frac14)$. This is better than $N(0, 1)$ for small $h$ and worse for large $h$.
:::

::: check chk:cvlm-regular
1. Let $T_n$ be regular for $\psi$ at $\theta_0$ with the limit law $L$. Is $T_n + 1/\sqrt n$ regular? What is its limit law? Is $T_n + 1/n$ regular?
2. For $P_\theta = N(\theta, 1)$, $\theta_0 = 0$ and $\psi(\theta) = \theta$ let $a(x) = b x^3$. For which $b$ does @eq:cvlm-condition hold? What is the variance of $L$?
3. Let $\dot\psi = 0$. Show that $T_n = \psi(\theta_0)$ is regular.
:::
