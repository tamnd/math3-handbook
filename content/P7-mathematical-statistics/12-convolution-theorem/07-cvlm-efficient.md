---
title: Efficient estimators
---

Which regular estimators reach the bound? Up to an error that vanishes there is only one, and maximum likelihood finds it.

## One influence function

**Asymptotically efficient estimators** for $\psi$ at $\theta_0$ are estimators that are regular for $\psi$ at $\theta_0$ with the limit law $L = N(0, \Sigma)$, $\Sigma = \dot\psi I^{-1} \dot\psi^{\mathsf T}$. So the noise $M$ of @thm:cvlm-convolution is the mass $1$ at the point $0$. By @eq:cvlm-regular-loss they have the least mean loss in the limit among regular estimators, for every bowl-shaped loss. By @cor:cvlm-attained they reach the minimax bound for bounded continuous losses.

::: theorem thm:cvlm-best-regular (The efficient influence function) {lean="none: rests on thm:cvlm-convolution"}
In the setting of Section 12.2 let $I$ be invertible. Estimators $T_n$ are asymptotically efficient for $\psi$ at $\theta_0$ if and only if under $\theta_0$
$$ \sqrt n \, (T_n - \psi(\theta_0)) = \frac{1}{\sqrt n} \sum_{i=1}^n \dot\psi I^{-1} s(X_i) + o_P(1) . $$ {#eq:cvlm-efficient}
:::

::: proof
Let $T_n$ be asymptotically efficient. Then $R$ in @eq:cvlm-split has the mass $1$ at $0$. So $\sqrt n \, (T_n - \psi(\theta_0)) - \dot\psi I^{-1} \Delta_n$ converges to $0$ in law, and hence in probability. This is @eq:cvlm-efficient.

Let @eq:cvlm-efficient hold. Then $T_n$ is asymptotically linear with $a = \dot\psi I^{-1} s$, and
$$ E_{\theta_0} [a \, s^{\mathsf T}] = \dot\psi I^{-1} I = \dot\psi , \qquad E_{\theta_0} [a \, a^{\mathsf T}] = \dot\psi I^{-1} I \, I^{-1} \dot\psi^{\mathsf T} = \Sigma . $$
By @prop:cvlm-linear-regular $T_n$ is regular with $L = N(0, \Sigma)$.
:::

The function $\dot\psi I^{-1} s$ is the **efficient influence function**. Two asymptotically efficient estimators $T_n$ and $T_n'$ satisfy $\sqrt n \, (T_n - T_n') \to 0$ in probability under $\theta_0$. By contiguity the same holds under each $\theta_0 + h/\sqrt n$.

Every other influence function $a$ with @eq:cvlm-condition is a sum $a = \dot\psi I^{-1} s + b$ with $E_{\theta_0} [b \, s^{\mathsf T}] = 0$. The part $b$ gives the noise.

## Maximum likelihood

::: theorem thm:cvlm-mle-efficient (Efficiency of maximum likelihood) {lean="none: Mathlib has no statistical models"}
Let the model satisfy the information conditions of @def:unbi-regular on a ball around $\theta_0$, and let the score satisfy the classical conditions of @def:mzes-classical at $\theta_0$ under $P_{\theta_0}$.

1. Let $\hat\theta_n \to \theta_0$ in probability under $\theta_0$, and let $P_n s_{\hat\theta_n} = o_P(1/\sqrt n)$. Then $\hat\theta_n$ is asymptotically efficient for $\theta$ at $\theta_0$.
2. Let $\sqrt n \, (\tilde\theta_n - \theta_0) = O_P(1)$ under $\theta_0$. Then the one-step estimator @eq:mzes-one-step from $\tilde\theta_n$ with $\psi_\theta = s_\theta$ is asymptotically efficient for $\theta$ at $\theta_0$.
3. If $\hat\theta_n$ is asymptotically efficient for $\theta$ at $\theta_0$ and $\psi$ is differentiable at $\theta_0$, then $\psi(\hat\theta_n)$ is asymptotically efficient for $\psi$ at $\theta_0$.
:::

::: proof
By @prop:cgla-dqm-sufficient on the ball the model is differentiable in quadratic mean at $\theta_0$, with the score $s = s_{\theta_0}$. The information $I$ is invertible, because it is the matrix $V$ of the classical conditions (@cor:mzes-mle).

1. By @eq:mzes-mle-law $\sqrt n \, (\hat\theta_n - \theta_0) = I^{-1} \Delta_n + o_P(1)$. This is @eq:cvlm-efficient for $\psi(\theta) = \theta$, where $\dot\psi = \mathbf{1}_k$.
2. By @thm:mzes-one-step the one-step estimator satisfies the same equation.
3. By @eq:cvlm-efficient $\hat\theta_n - \theta_0 = O_P(1/\sqrt n)$. The derivative gives $\sqrt n \, (\psi(\hat\theta_n) - \psi(\theta_0)) = \dot\psi \sqrt n \, (\hat\theta_n - \theta_0) + o_P(1)$. Insert @eq:cvlm-efficient.
:::

A maximum likelihood estimator in the ball satisfies $P_n s_{\hat\theta_n} = 0$. That it is consistent must be shown first, and Section 5.3 has theorems for this. Without the conditions the claim can fail. For the uniform laws on $(0, \theta)$ the rate is not even $\sqrt n$ (@exr:cvlm-uniform).

*Bayes estimators.* Under the conditions of @thm:brvm-bayes-estimators, with a prior density that is positive and continuous near $\theta_0$, the posterior median of $a^{\mathsf T} \theta$ satisfies @eq:cvlm-efficient. If the prior has a finite mean, the posterior mean does too. So these estimators are asymptotically efficient at $\theta_0$, and the prior plays no role in the limit.

## The price of a nuisance parameter

Let $\theta = (\theta_1, \theta_2)$, and let $\theta_1$ be the parameter of interest. So $\psi(\theta) = \theta_1$ and $\dot\psi = (1, 0)$ in blocks. Write $s = (s_1, s_2)$ and $I$ in the same blocks. The **efficient score** for $\theta_1$ is the function $\tilde s_1$ of @eq:unbi-efficient-score,
$$ \tilde s_1 = s_1 - I_{12} I_{22}^{-1} s_2 , \qquad E_{\theta_0} \, \tilde s_1 \tilde s_1^{\mathsf T} = I_{11 \cdot 2} . $$ {#eq:cvlm-efficient-score}
It is the part of $s_1$ that is not correlated with $s_2$. By the formula for the inverse in blocks (@prop:unbi-nuisance) the first block row of $I^{-1}$ is $I_{11 \cdot 2}^{-1} (1, \, - I_{12} I_{22}^{-1})$. So the efficient influence function and the bound for $\theta_1$ are
$$ \dot\psi I^{-1} s = I_{11 \cdot 2}^{-1} \, \tilde s_1 , \qquad \Sigma = I_{11 \cdot 2}^{-1} . $$ {#eq:cvlm-nuisance}
If $\theta_2$ is known, the score is $s_1$ and the bound is $I_{11}^{-1}$. For unbiased estimators this was @prop:unbi-nuisance. Now it holds for all regular estimators.

::: example ex:cvlm-gamma (The shape of a gamma law)
Let the data have the gamma law with the shape $a = 2$ and the scale $b$. By @eq:unbi-gamma $I_{11} = v(2) = 0.6449$ with the trigamma function $v$, and $I_{11 \cdot 2} = v(2) - \frac12 = 0.1449$. Three limit variances for estimators of the shape are:

| estimator | variance |
| --- | --- |
| efficient, scale known | $1/v(2) = 1.551$ |
| efficient, scale unknown | $1/(v(2) - \frac12) = 6.900$ |
| $\bar X^2$ divided by the sample variance | $2 a (a + 1) = 12$ |

The last value is from @exr:mzes-gamma-shape. This moment estimator is a smooth function of two sample means. So it is asymptotically linear, and by @lem:unbi-interchange and the chain rule it satisfies @eq:cvlm-condition. It is regular, with noise of the variance $12 - 6.900 = 5.100$. For the same precision it needs $1.74$ times as many data as maximum likelihood.
:::

::: check chk:cvlm-efficient
1. In the model $N(\theta, 1)$ let $T_n = \bar X + n^{-3/4}$. Is $T_n$ asymptotically efficient?
2. Let $I_{12} = 0$. What is the efficient score, and what does it cost not to know $\theta_2$?
3. $T_n$ is asymptotically efficient for $\theta$ at $\theta_0 = 0$, where $k = 1$. For which $\psi$ at $0$ is $\cos T_n$ asymptotically efficient, and what is $\Sigma$?
:::
