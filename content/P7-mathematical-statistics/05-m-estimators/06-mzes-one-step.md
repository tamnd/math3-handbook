---
title: One step is enough
---

By @prop:mzes-roots there is a good zero, but the equation may have others. A start with an error of the order $1/\sqrt n$ finds the good one, and one step of Newton's method is enough.

Let $\tilde\theta_n$ be measurable estimators. The **one-step estimator** from the start $\tilde\theta_n$ is
$$ \hat\theta_n = \tilde\theta_n + \tilde V_n^{-1} P_n \psi_{\tilde\theta_n} , \qquad \tilde V_n = - P_n \dot\psi_{\tilde\theta_n} . $$ {#eq:mzes-one-step}
If the matrix does not exist or is not invertible, let $\hat\theta_n = \tilde\theta_n$.

::: theorem thm:mzes-one-step (One step of Newton's method) {lean="none: Mathlib has no asymptotic theory of estimators"}
Let $\psi_\theta$ satisfy the classical conditions at $\theta_0$, and let $\sqrt n \, (\tilde\theta_n - \theta_0) = O_P(1)$. Then the one-step estimator satisfies
$$ \sqrt n \, (\hat\theta_n - \theta_0) = V^{-1} G_n \psi_{\theta_0} + o_P(1) \Rightarrow N \big( 0, V^{-1} S V^{-\mathsf T} \big) . $$ {#eq:mzes-one-step-law}
:::

::: proof
The start converges to $\theta_0$ in probability. By @eq:mzes-local-lln $\tilde V_n \to V$, so $\tilde V_n$ is invertible with a chance that goes to $1$. As in @eq:mzes-segment we have $P_n \psi_{\tilde\theta_n} = P_n \psi_{\theta_0} - W_n (\tilde\theta_n - \theta_0)$ with $W_n \to V$ in probability. So
$$ \hat\theta_n - \theta_0 = \big( \mathbf{1}_k - \tilde V_n^{-1} W_n \big) (\tilde\theta_n - \theta_0) + \tilde V_n^{-1} P_n \psi_{\theta_0} . $$ {#eq:mzes-one-step-error}
We multiply by $\sqrt n$. The first term is $o_P(1) \cdot O_P(1) = o_P(1)$. The second one is $\tilde V_n^{-1} G_n \psi_{\theta_0} = V^{-1} G_n \psi_{\theta_0} + o_P(1)$.
:::

The start may be inefficient. Its error enters @eq:mzes-one-step-error only with a factor that goes to $0$. The same proof allows any other matrix $\tilde V_n$ that converges to $V$ in probability, for example the information $I(\tilde\theta_n)$ in a right model. A further step changes the estimator only by $o_P(1/\sqrt n)$, but for finite data it can help.

::: example ex:mzes-cauchy-step (From the median to full efficiency)
For the Cauchy law with the center $\theta$ the likelihood equation has several zeros, and the median has none of this trouble. Its limit law is $N(0, \frac{\pi^2}{4})$, with the variance $2.467$ (@ex:mzes-quantiles). The likelihood gives the variance $2$ by @ex:mzes-cauchy-law. So the efficiency of the median is $\frac{8}{\pi^2} = 0.811$. With the information $\frac12$ in place of $\tilde V_n$ the step from the median $\tilde\theta$ is
$$ \hat\theta = \tilde\theta + \frac2n \sum_{i = 1}^n \frac{2 (x_i - \tilde\theta)}{1 + (x_i - \tilde\theta)^2} . $$ {#eq:mzes-cauchy-step}
After the step the variance of the limit law is $2$, and the efficiency is $1$. For the six values of @pit:mzes-several-zeros the median is $0.55$, and the step leads to CAUCHYSTEP. The middle zero is $0.51$.
:::

::: figure fig:mzes-one-step {fig=p7-mzes-one-step width=0.8}
FIGSTEP
:::

::: check chk:mzes-one-step
1. Let $\psi_\theta(x) = x - \theta$. What is the one-step estimator, whatever the start is?
2. The start has an error of the order $n^{-1/3}$. Which term of @eq:mzes-one-step-error is no longer under control?
3. The efficiency of the median is $0.811$. How many data does the median need for the same precision as one step with $1000$ data?
:::
