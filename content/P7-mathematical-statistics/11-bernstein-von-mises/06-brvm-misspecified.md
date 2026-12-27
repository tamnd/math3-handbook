---
title: A wrong model
---

What does the posterior law do if the data come from no law of the model?

Let the $X_i$ have the law $P$, and let $\theta^*$ be the [[pseudo-true-parameter|pseudo-true parameter]] of Section 5.5: the point with the largest value of $\theta \mapsto P \ln p_\theta$. We need the two matrices of that section at $\theta^*$, $V = - P \dot s_{\theta^*}$ and $S = P s_{\theta^*} s_{\theta^*}^{\mathsf T}$.

::: example ex:brvm-wrong-variance (The wrong variance)
The model is $N(\theta, 1)$ with a flat prior, and the data come from $N(\theta^*, 4)$. The posterior law is $N(\bar X, \frac1n)$, but $\bar X$ has the variance $\frac4n$. So the interval $\bar X \pm 1.96/\sqrt n$ contains $\theta^*$ with the chance $2 \Phi(\frac{1.96}{2}) - 1 = 0.6729$ for each $n$ (@fig:brvm-wrong-model). Here $V = 1$ and $S = 4$.
:::

::: figure fig:brvm-wrong-model {fig=p7-brvm-wrong-model width=0.98 panels=2}
Twenty samples of $n = 25$ values from $N(0, 4)$. (a) The $95$ percent credible intervals $\bar X \pm 1.96/5$ from the model $N(\theta, 1)$ with a flat prior. (b) The intervals $\bar X \pm 2 \cdot 1.96/5$ for the same samples, with the true standard error. The intervals that do not contain $0$ are dashed.
:::

The general theorem says the same: the center is right, and the width is that of the model. We state it for independent data and do not use it later.

::: theorem thm:brvm-misspecified (Kleijn and van der Vaart, stated) {lean="none: not in Mathlib"}
Let the inner point $\theta^*$ of $\Theta$ minimize $D(P \Vert P_\theta)$, with a finite least value. Let the prior density be continuous and positive near $\theta^*$, and suppose:

1. $\theta \mapsto \ln p_\theta(X_1)$ is differentiable at $\theta^*$ in $P$-probability with the derivative $s(X_1)$, and near $\theta^*$ we have $\lvert \ln p_{\theta_1} - \ln p_{\theta_2} \rvert \le m \lvert \theta_1 - \theta_2 \rvert$ with $P m^2 < \infty$;
2. $P \ln \frac{p_{\theta^*}}{p_\theta} = \frac12 (\theta - \theta^*)^{\mathsf T} V (\theta - \theta^*) + o(\lvert \theta - \theta^* \rvert^2)$ as $\theta \to \theta^*$, with a positive definite matrix $V$;
3. $\Pi_n \{ \lvert \theta - \theta^* \rvert > M_n/\sqrt n \} \to 0$ in $P$-probability for each $M_n \to \infty$.

Then the total variation distance between the law of $\sqrt n \, (\theta - \theta^*)$ under $\Pi_n$ and $N(V^{-1} G_n s, V^{-1})$ goes to $0$ in $P$-probability.
:::

The proof is in [@kleijnvandervaart2012, Theorem 2.1 and Lemma 2.1]. The paper also derives condition 3 from tests. The center $V^{-1} G_n s$ has the covariance $V^{-1} S V^{-1}$, but the posterior covariance is near $\frac1n V^{-1}$. If $V^{-1} S V^{-1}$ has larger diagonal entries, the credible intervals are too short. If it has smaller ones, they are too long.

*Two repairs.* The first one replaces the posterior law by $N(\hat\theta_n, \frac1n \hat V^{-1} \hat S \hat V^{-1})$ with the estimates of @prop:mzes-sandwich-consistent. This has the right width, but it is no longer the posterior law of a prior and a model. The second one replaces $L_n$ by a power $L_n^\eta$. This changes $V$ to $\eta V$ and leaves the center alone. In @ex:brvm-wrong-variance $\eta = \frac14$ makes the interval right. But one number $\eta$ can turn $V^{-1}$ into $V^{-1} S V^{-1}$ only if $S = \frac1\eta V$. Both repairs give intervals for $\theta^*$. If $\theta^*$ is not the number that we want to know, no width helps.

::: check chk:brvm-misspecified
1. In @ex:brvm-wrong-variance let the data have the variance $\frac14$. What is the coverage of the interval?
2. Let $k = 2$, $V = \mathbf{1}_2$, and let $S$ be diagonal with the entries $1$ and $4$. Which coverage do the intervals of the two coordinates have for $\eta = 1$ and for $\eta = \frac14$?
:::
