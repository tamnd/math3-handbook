---
title: The Cramér-Rao bound for several parameters
---

Let $E_\theta T = \psi(\theta)$ for all $\theta$. The derivative of this equation says how strongly $T$ must be correlated with the score. A strong correlation needs a large variance.

## The bound

::: theorem thm:unbi-cramer-rao (Cramér-Rao bound) {lean="none: Mathlib has no Fisher information"}
Let the model satisfy the information conditions. Let $T$ be a statistic in $\mathbb{R}^m$ such that each $\theta_0 \in \Theta$ has a neighborhood where $E_\theta \lvert T \rvert^2$ is bounded, and let $\psi(\theta) = E_\theta T$. Then $\psi$ is continuously differentiable with $\dot\psi(\theta) = E_\theta(T s_\theta^{\mathsf T})$. At each $\theta$ where $I = I(\theta)$ is invertible
$$ \operatorname{Cov}_\theta T \ge \dot\psi(\theta) \, I^{-1} \, \dot\psi(\theta)^{\mathsf T} . $$ {#eq:unbi-cramer-rao}
Equality holds at $\theta$ if and only if $T = \psi(\theta) + \dot\psi(\theta) I^{-1} s_\theta$ $P_\theta$-almost surely.
:::

::: proof
Apply @lem:unbi-interchange, part 3, to each coordinate of $T$. This gives the first claim. Fix $\theta$ with $I$ invertible. We leave out $\theta$, and let $W = T - \psi - \dot\psi I^{-1} s$. Since $E s = 0$, we have $E W = 0$ and $E(W s^{\mathsf T}) = \dot\psi - \dot\psi I^{-1} I = 0$. So $T - \psi$ is the sum of the uncorrelated vectors $W$ and $\dot\psi I^{-1} s$, and
$$ \operatorname{Cov} T = E \, W W^{\mathsf T} + \dot\psi \, I^{-1} \dot\psi^{\mathsf T} . $$ {#eq:unbi-pythagoras}
The first matrix is positive semidefinite. It is $0$ exactly if its trace $E \lvert W \rvert^2$ is $0$, that is, if $W = 0$ almost surely.
:::

This is the theorem of Pythagoras in $L^2(P_\theta)$. The coordinates of the score span a space of dimension $k$, and $\dot\psi I^{-1} s_\theta$ is the projection of $T - \psi(\theta)$ onto it (@thm:lsp-projection).

For $n$ independent observations the matrix is $n I(\theta)$. For $\psi(\theta) = \theta$ the bound is $\frac1n I(\theta)^{-1}$. For a real $\theta$ it is the bound of @thm:mle-cramer-rao, but here the derivative of $E_\theta T$ is proved to exist and not assumed. An estimator of a real $\theta$ with the bias $b(\theta)$ has $\psi(\theta) = \theta + b(\theta)$. So a bias with a negative slope makes the bound smaller.

::: example ex:unbi-equality (When the bound is reached)
In the exponential family of @ex:unbi-expfam-information the statistic $T$ is an unbiased estimator of $\psi(\eta) = \nabla A(\eta)$. Here $\dot\psi = \nabla^2 A = I$ and $s_\eta = T - \psi(\eta)$. So $T = \psi + \dot\psi I^{-1} s_\eta$, and the bound is reached for every $\eta$. Examples are the sample mean for a Poisson rate or a normal mean, and the share for a proportion.

On an interval of parameters the converse is true, by @exr:unbi-equality-family: if a real $T$ reaches the bound for each $\theta$, then the model is an exponential family with the statistic $T$.
:::

## The cost of a nuisance parameter

Often only a part $\theta_1$ of the parameter is of interest, but the rest $\theta_2$ is unknown too. Then $\theta_2$ is called a **nuisance parameter**. How much does it cost?

Let $\theta = (\theta_1, \theta_2)$ with $\theta_1 \in \mathbb{R}^{l}$, $1 \le l < k$. Divide the score in the same way into $s_1$ and $s_2$, and let $I_{ij} = E_\theta \, s_i s_j^{\mathsf T}$ be the blocks of $I(\theta)$. Let $I(\theta)$ be invertible. Then it is positive definite, and so are $I_{11}$ and $I_{22}$. The part of $s_1$ that is not explained by $s_2$ is the *efficient score*
$$ \tilde s_1 = s_1 - I_{12} I_{22}^{-1} s_2 . $$ {#eq:unbi-efficient-score}
Its covariance matrix is the **efficient information** for $\theta_1$,
$$ I_{11 \cdot 2} = I_{11} - I_{12} I_{22}^{-1} I_{21} . $$ {#eq:unbi-efficient-information}

::: proposition prop:unbi-nuisance (Efficient information) {lean="none: Mathlib has no Fisher information"}
Let the model satisfy the information conditions, and let $I(\theta)$ be invertible.

1. $E_\theta \, \tilde s_1 s_2^{\mathsf T} = 0$. For every matrix $B$ we have $E_\theta (s_1 - B s_2)(s_1 - B s_2)^{\mathsf T} \ge I_{11 \cdot 2}$, with equality only for $B = I_{12} I_{22}^{-1}$.
2. $I_{11 \cdot 2}$ is invertible, and its inverse is the block of $I(\theta)^{-1}$ that belongs to $\theta_1$. So @eq:unbi-cramer-rao for $\psi(\theta) = \theta_1$ is $\operatorname{Cov}_\theta T \ge I_{11 \cdot 2}^{-1}$.
3. $I_{11 \cdot 2}^{-1} \ge I_{11}^{-1}$, and the two are equal if and only if $I_{12} = 0$.
:::

::: proof
Let $B_0 = I_{12} I_{22}^{-1}$.

1. $E_\theta \, \tilde s_1 s_2^{\mathsf T} = I_{12} - B_0 I_{22} = 0$. Since $s_1 - B s_2 = \tilde s_1 + (B_0 - B) s_2$, the matrix is $I_{11 \cdot 2} + (B_0 - B) I_{22} (B_0 - B)^{\mathsf T}$. The last term is positive semidefinite, and it is $0$ only for $B = B_0$, because $I_{22}$ is positive definite.
2. Let $C = \begin{pmatrix} 1 & -B_0 \\ 0 & 1 \end{pmatrix}$ in blocks. Then $C s_\theta = (\tilde s_1, s_2)$, so part 1 gives $C \, I \, C^{\mathsf T} = \operatorname{diag}(I_{11 \cdot 2}, I_{22})$. All matrices on the left are invertible, so $I_{11 \cdot 2}$ is invertible. Hence $I^{-1} = C^{\mathsf T} \operatorname{diag}(I_{11 \cdot 2}^{-1}, I_{22}^{-1}) \, C$, and its first block is $I_{11 \cdot 2}^{-1}$. The derivative of $\theta \mapsto \theta_1$ is $(1, 0)$ in blocks, so the bound is this block.
3. By @eq:unbi-efficient-information $I_{11 \cdot 2} \le I_{11}$. For positive definite matrices $A \le D$ implies $D^{-1} \le A^{-1}$. Equality means $B_0 I_{22} B_0^{\mathsf T} = 0$, so $B_0 = 0$ and $I_{12} = 0$.
:::

If $\theta_2$ is known, the bound for $\theta_1$ is $I_{11}^{-1}$. In linear algebra $I_{11 \cdot 2}$ is the Schur complement of $I_{22}$.

For the normal law $N(\mu, \sigma^2)$ the score in $\mu$ is an odd function of $x - \mu$, and the score in $\sigma$ is an even one. The mean of their product is $0$. So the location and the scale cost each other nothing.

::: example ex:unbi-gamma (Shape and scale of a gamma law)
The gamma law with the shape $a > 0$ and the scale $b > 0$ has the density $\frac{x^{a - 1} e^{-x/b}}{\Gamma(a) \, b^a}$ for $x > 0$. The model is an exponential family in the parameters $a$ and $-\frac1b$, so it satisfies the information conditions (@ex:unbi-expfam-information and @prop:unbi-information-rules). The scores are $s_a = \ln \frac xb - (\ln \Gamma)'(a)$ and $s_b = \frac{x}{b^2} - \frac ab$. With $v = (\ln \Gamma)''$, the trigamma function,
$$ I(a, b) = \begin{pmatrix} v(a) & \frac1b \\ \frac1b & \frac{a}{b^2} \end{pmatrix} , \qquad I_{11 \cdot 2} = v(a) - \frac{1}{b} \cdot \frac{b^2}{a} \cdot \frac1b = v(a) - \frac1a . $$ {#eq:unbi-gamma}
Here $\operatorname{Var} s_a$ is the second derivative of $A$ in $a$, and $\operatorname{Var} s_b = \frac{ab^2}{b^4}$. By @lem:unbi-interchange the derivative $b$ of $E \, X = ab$ in $a$ is $E(X s_a)$, so $E \, s_a s_b = \frac{b}{b^2}$.

| $a$ | $v(a)$ | $v(a) - \frac1a$ | factor for the variance |
| --- | --- | --- | --- |
| $1$ | $1.6449$ | $0.6449$ | $2.55$ |
| $2$ | $0.6449$ | $0.1449$ | $4.45$ |
| $5$ | $0.2213$ | $0.0213$ | $10.4$ |

For $a = 5$ and an unknown scale we need about ten times as many values for the same bound. A change of the shape looks almost like a change of the scale (@fig:unbi-score-projection, @fig:unbi-ellipses).
:::

::: figure fig:unbi-score-projection {fig=p7-unbi-score-projection width=0.7}
The scores of the gamma law with $a = 2$ and $b = 1$ as vectors in $L^2$. Lengths are standard deviations. The score $s_a$ has the length $0.803$ and the angle $28.3°$ with $s_b$. Its part orthogonal to $s_b$ is the efficient score $\tilde s_a$, of the length $0.381$.
:::

::: figure fig:unbi-ellipses {fig=p7-unbi-ellipses width=1.0 panels=3}
The ellipses $\{z : z^{\mathsf T} I(a, b) z \le 1\}$ for the gamma law with $b = 1$ and (a) $a = 1$, (b) $a = 2$, (c) $a = 5$. The dashed lines are at $\pm I_{11 \cdot 2}^{-1/2}$, the smallest standard deviation for $a$ from one value if $b$ is unknown. The thick segment on the horizontal axis has the half-length $I_{11}^{-1/2}$, for a known $b$.
:::

::: check chk:unbi-cramer-rao
1. For $\theta \in \mathbb{R}^2$ let $I = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$. What are the bounds for the variance of an unbiased estimator of $\theta_1$, with $\theta_2$ known and unknown?
2. For the same matrix find the bound for $\theta_1 - \theta_2$.
3. Let $X$ have the law $N(\theta, 1)$, and let $0 < c < 1$. The variance of $cX$ is below $\frac{1}{I} = 1$. Why does this not contradict @thm:unbi-cramer-rao?
:::
