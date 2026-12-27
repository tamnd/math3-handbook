---
title: The delta method
---

An estimate goes through a smooth function. What is the limit law of the result? We first make the language of errors precise.

## Small and bounded in probability

::: definition def:dlth-stochastic-symbols (The symbols o_P and O_P)
Let $X_1, X_2, \ldots$ be random vectors and $R_1, R_2, \ldots$ random variables with $R_n \ge 0$.

1. $X_n = o_P(1)$ means that $X_n \to 0$ in probability.
2. $X_n = O_P(1)$ means that for each $\varepsilon > 0$ there is an $M$ with $P(\lvert X_n \rvert > M) \le \varepsilon$ for all $n$.
3. $X_n = o_P(R_n)$ means $X_n = R_n Y_n$ with $Y_n = o_P(1)$, and $X_n = O_P(R_n)$ means $X_n = R_n Y_n$ with $Y_n = O_P(1)$.
:::

A formula with these symbols is read from left to right: $o_P(1) = O_P(1)$ is true, and the reverse is not.

::: lemma lem:dlth-rules (Rules for the symbols) {lean="none: Mathlib has convergence in probability, but not this calculus of errors"}
1. The sum of two terms $o_P(1)$ is $o_P(1)$, and the sum of two terms $O_P(1)$ is $O_P(1)$. A product $O_P(1) \cdot O_P(1)$ is $O_P(1)$, and a product $O_P(1) \cdot o_P(1)$ is $o_P(1)$.
2. If $X_n \Rightarrow X$, then $X_n = O_P(1)$.
3. Let $X_n \Rightarrow X$ in $\mathbb{R}^k$, let the random $m \times k$ matrices $A_n$ converge to a constant matrix $A$ in probability, and let $b_n = o_P(1)$ in $\mathbb{R}^m$. Then $A_n X_n + b_n \Rightarrow A X$.
4. Let $R \colon D \to \mathbb{R}^m$ be measurable with $0 \in D \subseteq \mathbb{R}^k$, $R(0) = 0$, and $R(h)/\lvert h \rvert^p \to 0$ for $h \to 0$ in $D \setminus \{0\}$, where $p > 0$. If $X_n \in D$ and $X_n = o_P(1)$, then $R(X_n) = o_P(\lvert X_n \rvert^p)$.
:::

::: proof
1. If a sum is larger than $M$ in norm, then one term is larger than $\frac M2$. If a product is larger than $M \varepsilon$, then the first factor is larger than $M$ or the second one is larger than $\varepsilon$. Choose $M$ first.
2. Choose $M$ with $P(\lvert X \rvert > M) < \varepsilon$ and $P(\lvert X \rvert = M) = 0$. Then $P(\lvert X_n \rvert > M) < \varepsilon$ for all $n \ge n_0$. For the finitely many other $n$ we enlarge $M$.
3. We have $A_n X_n + b_n = A X_n + e_n$ with $e_n = (A_n - A) X_n + b_n = o_P(1)$ by rules 1 and 2. For each $t \in \mathbb{R}^m$ @thm:wconv-mapping and @thm:wconv-slutsky give $t^{\mathsf T} A X_n + t^{\mathsf T} e_n \Rightarrow t^{\mathsf T} A X$. The rest is @thm:chf-cramer-wold.
4. Let $g(h) = R(h)/\lvert h \rvert^p$ and $g(0) = 0$. For $\varepsilon > 0$ there is a $\delta > 0$ with $\lvert g(h) \rvert \le \varepsilon$ for $h \in D$, $\lvert h \rvert \le \delta$. So $P(\lvert g(X_n) \rvert > \varepsilon) \le P(\lvert X_n \rvert > \delta) \to 0$.
:::

## The theorem

::: theorem thm:dlth-delta (The multivariate delta method) {lean="none: Mathlib has no delta method for vectors"}
Let $\theta \in D \subseteq \mathbb{R}^k$, and let $\varphi \colon D \to \mathbb{R}^m$ be measurable. Let there be an $m \times k$ matrix $\dot\varphi_\theta$ with
$$ \varphi(\theta + h) = \varphi(\theta) + \dot\varphi_\theta h + o(\lvert h \rvert) \qquad (h \to 0 , \; \theta + h \in D) . $$ {#eq:dlth-derivative}
Let $T_n$ be random vectors in $D$, let $r_n \to \infty$, and let $r_n (T_n - \theta) \Rightarrow T$. Then
$$ r_n \big( \varphi(T_n) - \varphi(\theta) \big) = \dot\varphi_\theta \, r_n (T_n - \theta) + o_P(1) \Rightarrow \dot\varphi_\theta T . $$ {#eq:dlth-delta}
:::

::: proof
By rule 2 $r_n (T_n - \theta) = O_P(1)$, so $T_n - \theta = o_P(1)$. Let $R(h) = \varphi(\theta + h) - \varphi(\theta) - \dot\varphi_\theta h$. By @eq:dlth-derivative and rule 4 with $p = 1$ we get $R(T_n - \theta) = o_P(\lvert T_n - \theta \rvert)$. Hence $r_n R(T_n - \theta) = o_P(1) \cdot \lvert r_n (T_n - \theta) \rvert = o_P(1)$. This is the equality in @eq:dlth-delta, and rule 3 gives the limit.
:::

This is the **multivariate delta method**. For one variable, the rate $\sqrt n$ and a normal limit it is @prop:sdist-delta-method. New are the vectors, any rate $r_n$ and any limit law. The derivative is needed at the one point $\theta$ only. If $\theta$ is an inner point of $D$, then $\dot\varphi_\theta$ is the usual matrix of partial derivatives. If $T$ has the law $N(0, \Sigma)$, then the limit law is $N(0, \dot\varphi_\theta \Sigma \dot\varphi_\theta^{\mathsf T})$.

::: figure fig:dlth-delta {fig=p7-dlth-delta width=0.85}
The normal law with the mean $1$ and the standard deviation $0.2$ (below) goes through the curve $\varphi(t) = 1/t$. The law of $\varphi(T)$ is the solid density at the left. The tangent at $1$ (dashed line) gives the dashed normal density instead. For a smaller standard deviation the two are closer.
:::

## Moments: the correlation coefficient


::: example ex:dlth-correlation (The sample correlation)
Let $(X_1, Y_1), (X_2, Y_2), \ldots$ be independent pairs with one law, finite fourth moments, positive variances and the correlation $\rho$. The sample correlation $r$ does not change if $X$ or $Y$ is shifted or multiplied by a positive number. So let the means be $0$ and the variances $1$. Then $r = \varphi(P_n X, P_n Y, P_n X^2, P_n Y^2, P_n XY)$ with
$$ \varphi(m) = \frac{m_5 - m_1 m_2}{\sqrt{(m_3 - m_1^2)(m_4 - m_2^2)}} . $$
At the true means $(0, 0, 1, 1, \rho)$ the derivative is $(0, 0, -\frac\rho2, -\frac\rho2, 1)$. By @thm:lind-multivariate and @thm:dlth-delta
$$ \sqrt n \, (r - \rho) = G_n \big( XY - \tfrac\rho2 (X^2 + Y^2) \big) + o_P(1) \Rightarrow N(0, \tau^2) , $$ {#eq:dlth-correlation}
where $\tau^2 = E \big( XY - \frac\rho2 (X^2 + Y^2) \big)^2$.

*Normal pairs.* Here $E X^2 Y^2 = 1 + 2 \rho^2$, $E X^3 Y = E X Y^3 = 3 \rho$ and $E X^4 = E Y^4 = 3$. So
$$ \tau^2 = 1 + 2 \rho^2 - 6 \rho^2 + \tfrac{\rho^2}{4} (8 + 4 \rho^2) = (1 - \rho^2)^2 . $$

*Fisher's logarithm.* The variance depends on the unknown $\rho$. Fisher used the function $z(r) = \frac12 \ln \frac{1 + r}{1 - r}$ [@fisher1915]. Its derivative is $1/(1 - r^2)$, so for normal pairs $\sqrt n \, (z(r) - z(\rho)) \Rightarrow N(0, 1)$. The limit has no unknown, and for finite $n$ the law of $z(r)$ is closer to a normal law (@fig:dlth-correlation).

*Numbers.* Let $r = 0.6$ for $50$ normal pairs. Then $z(r) = 0.6931$. In small samples the standard error $1/\sqrt{n - 3}$ is better than $1/\sqrt n$. We use this without a proof. It gives $0.6931 \pm 1.96/\sqrt{47}$, which is $(0.407, 0.979)$. The inverse function of $z$ is the hyperbolic tangent. So the interval for $\rho$ is $(0.386, 0.753)$.
:::

::: figure fig:dlth-correlation {fig=p7-dlth-correlation width=0.95 panels=2}
Exact laws for $20$ normal pairs with $\rho = 0.8$ (solid), and the normal laws of the delta method (dashed). (a) The density of $r$, against $N(\rho, (1 - \rho^2)^2/20)$. (b) The density of $z(r)$, against $N(z(\rho), 1/17)$.
:::

::: pitfall pit:dlth-correlation-normal (Fisher's interval needs normal pairs)
Let $X$ be standard normal, let $S = \pm 1$ with equal chances and independent of $X$, and let $Y = SX$. Both are standard normal and $\rho = 0$. But the pair is not normal, and $\tau^2 = E X^4 = 3$. So Fisher's interval contains the true $\rho$ with a chance that goes to $2 \Phi(1.96/\sqrt3) - 1 = 0.742$. An estimate of $\tau^2$ from fourth moments repairs this.
:::

## When the derivative is 0

If $\dot\varphi_\theta = 0$, then the limit in @thm:dlth-delta is the point $0$. The next term of Taylor's formula decides.

::: theorem thm:dlth-second-order (The second-order delta method) {lean="none: rests on thm:dlth-delta"}
Let $\theta \in D \subseteq \mathbb{R}^k$, and let $\varphi \colon D \to \mathbb{R}$ be measurable. Let there be a symmetric matrix $H$ with
$$ \varphi(\theta + h) = \varphi(\theta) + \tfrac12 h^{\mathsf T} H h + o(\lvert h \rvert^2) \qquad (h \to 0 , \; \theta + h \in D) . $$
Let $T_n$ be random vectors in $D$ and $r_n (T_n - \theta) \Rightarrow T$ with $r_n \to \infty$. Then
$$ r_n^2 \big( \varphi(T_n) - \varphi(\theta) \big) \Rightarrow \tfrac12 T^{\mathsf T} H T . $$
:::

::: proof
Let $X_n = r_n (T_n - \theta)$. As before $T_n - \theta = o_P(1)$. Rule 4 with $p = 2$ gives
$$ r_n^2 \big( \varphi(T_n) - \varphi(\theta) \big) = \tfrac12 X_n^{\mathsf T} H X_n + o_P(1) \cdot \lvert X_n \rvert^2 = \tfrac12 X_n^{\mathsf T} H X_n + o_P(1) . $$
The map $x \mapsto \frac12 x^{\mathsf T} H x$ is continuous, so @thm:wconv-mapping and rule 3 finish the proof.
:::

This is the **second-order delta method**. If $\varphi$ is twice continuously differentiable near an inner point $\theta$ with $\dot\varphi_\theta = 0$, then $H$ is the matrix of the second derivatives. Let $T = \Sigma^{1/2} Z$ with a standard normal $Z$, and let $\lambda_1, \ldots, \lambda_k$ be the eigenvalues of $\frac12 \Sigma^{1/2} H \Sigma^{1/2}$. In a basis of eigenvectors we see that the limit has the law of $\sum_j \lambda_j Z_j^2$.

::: example ex:dlth-half (The variance of a fair coin)
Let $\hat p$ be the share of successes in $n$ trials. The function $p(1 - p)$ has the derivative $1 - 2p$. So for $p \ne \frac12$ the limit law of $\sqrt n \, (\hat p(1 - \hat p) - p(1 - p))$ is $N(0, (1 - 2p)^2 p (1 - p))$. For $p = \frac12$ the derivative is $0$, and $H = -2$. So $n (\frac14 - \hat p(1 - \hat p)) \Rightarrow T^2$ with $T \sim N(0, \frac14)$. This is the law of $\frac14 Z^2$ with a standard normal $Z$.
:::

## The variance of the limit

::: pitfall pit:dlth-variance (The variance of the limit law need not be the limit of the variances)
Let $\bar X$ be the mean of $n$ values from $N(1, 1)$. By @thm:dlth-delta $\sqrt n \, (1/\bar X - 1) \Rightarrow N(0, 1)$. But the density of $\bar X$ is positive and continuous at $0$, and $\int_0^1 \frac{dx}{x} = \infty$. So $E \lvert 1/\bar X \rvert = \infty$ for every $n$: the estimate has no mean and no variance. The number $1/n$ is the variance of a normal law that is close to the law of $1/\bar X$, and not an approximation of $\operatorname{Var}(1/\bar X)$.
:::

## Estimators that are nearly means

::: definition def:dlth-asymptotically-linear (Asymptotically linear estimator)
Let $X_1, X_2, \ldots$ be independent with the law $P$, and let $\theta \in \mathbb{R}^k$. The sequence $T_n$ is an **asymptotically linear estimator** of $\theta$ if there is a function $f$ with $P f = 0$, $P \lvert f \rvert^2 < \infty$ and
$$ \sqrt n \, (T_n - \theta) = G_n f + o_P(1) . $$ {#eq:dlth-linear}
:::

Then $\sqrt n \, (T_n - \theta) \Rightarrow N(0, P f f^{\mathsf T})$. The estimators of @thm:mzes-asymptotic-normal have this form with $f = V^{-1} \psi_{\theta_0}$, and the sample correlation has it by @eq:dlth-correlation. By @thm:dlth-delta $\varphi(T_n)$ is asymptotically linear with the function $\dot\varphi_\theta f$. If two estimators have the functions $f$ and $g$, then the pair has the function $(f, g)$. So the two errors have a joint normal limit with the covariance $P f g^{\mathsf T}$. Two limit laws alone do not give a joint one.

::: check chk:dlth-delta
1. Let $\sqrt n \, (T_n - 3) \Rightarrow N(0, 4)$. Find the limit laws of $\sqrt n \, (T_n^2 - 9)$ and of $\sqrt n \, (e^{T_n} - e^3)$.
2. Is $X_n = O_P(1)$ if $P(X_n = n) = \frac1n$ and $X_n = 0$ otherwise? What is $E X_n$?
3. Let $\sqrt n \, T_n \Rightarrow N(0, 1)$. Find the limit law of $n^{1/4} \lvert T_n \rvert^{1/2}$. Why does @thm:dlth-delta not apply?
:::
