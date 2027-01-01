---
title: Two blocks and data augmentation
---

Often the target $\pi_X$ of interest is hard to sample, but it is the marginal of a joint law that has simple conditional laws. In a model with missing data, $x$ is the parameter and $y$ is the missing part. The Gibbs sampler on the pair then gives a chain for $x$, and this chain has a structure that a general Metropolis-Hastings chain does not have.

## The marginal chain

Let $\pi(x, y)$ be a probability density on $E_X \times E_Y$ with respect to $\lambda_X \otimes \lambda_Y$, both σ-finite. Let $\pi_X$ and $\pi_Y$ be its marginal densities, and let $\pi(y \mid x)$ and $\pi(x \mid y)$ be its conditional densities as in @eq:mhgs-conditional.

::: definition def:mhgs-data-augmentation (Data augmentation) {lean="none: Mathlib has no Gibbs sampler"}
The **data augmentation** chain for $\pi_X$ with the augmentation $\pi$ has the kernel
$$ P(x, dx') = \Bigl( \int \pi(y \mid x) \, \pi(x' \mid y) \, \lambda_Y(dy) \Bigr) \lambda_X(dx') . $$ {#eq:mhgs-da-kernel}
One step from $x$ draws $Y$ from $\pi(\cdot \mid x)$ and then $X'$ from $\pi(\cdot \mid Y)$.
:::

The pairs of the two-block systematic scan form a Gibbs sampler on $E_X \times E_Y$, and its $x$-coordinates form the data augmentation chain. Indeed, $X_{k+1}$ is drawn from $\pi(\cdot \mid Y_k)$, and $Y_k$ was drawn from $\pi(\cdot \mid X_k)$. Given $X_k$, this pair of draws does not depend on the earlier states. So $(X_k)$ is a Markov chain with the kernel @eq:mhgs-da-kernel.

For a function $\varphi$ on $E_X$, let $(E\varphi)(y) = \int \varphi(x) \, \pi(x \mid y) \, \lambda_X(dx)$, the conditional mean of $\varphi(X)$ given $Y = y$ when $(X, Y)$ has the law $\pi$. We write $\langle \varphi, \psi \rangle_{\pi_X} = \int \varphi \psi \, \pi_X \, d\lambda_X$ and $L^2(\pi_X)$ for the functions with $\langle \varphi, \varphi \rangle_{\pi_X} < \infty$.

::: theorem thm:mhgs-two-block (The two-block chain is positive) {lean="none: Mathlib has no Gibbs sampler"}
The data augmentation kernel $P$ is reversible with respect to $\pi_X$. For all $\varphi, \psi \in L^2(\pi_X)$,
$$ \langle \varphi, P\psi \rangle_{\pi_X} = \int (E\varphi)(y) \, (E\psi)(y) \, \pi_Y(y) \, \lambda_Y(dy) , $$ {#eq:mhgs-two-block}
and in particular $\langle \varphi, P\varphi \rangle_{\pi_X} \ge 0$.
:::

::: proof
First let $\varphi, \psi \ge 0$. We claim that $\pi_X(x) \pi(y \mid x) = \pi_Y(y) \pi(x \mid y)$ for almost every $(x, y)$. Both sides equal $\pi(x, y)$ when $\pi_X(x)$ and $\pi_Y(y)$ are positive and finite, by @eq:mhgs-conditional. When $\pi_X(x) = 0$, the left side is $0$, and $\pi(x, \cdot) = 0$ almost everywhere, so the right side is $0$ for almost every $y$. The case $\pi_Y(y) = 0$ is the same with the roles exchanged, and the points where $\pi_X$ or $\pi_Y$ is infinite form a null set. By @eq:mhgs-da-kernel and Tonelli's theorem,
$$ \begin{aligned} \langle \varphi, P\psi \rangle_{\pi_X} &= \int \varphi(x) \, \pi_X(x) \int \pi(y \mid x) \, (E\psi)(y) \, \lambda_Y(dy) \, \lambda_X(dx) \\ &= \int \pi_Y(y) \, (E\psi)(y) \int \varphi(x) \, \pi(x \mid y) \, \lambda_X(dx) \, \lambda_Y(dy) , \end{aligned} $$
and the inner integral is $(E\varphi)(y)$. This is @eq:mhgs-two-block for nonnegative functions.

For general $\varphi, \psi \in L^2(\pi_X)$, the Cauchy-Schwarz inequality for the probability $\pi(x \mid y) \lambda_X(dx)$ gives $(E|\varphi|)(y)^2 \le (E\varphi^2)(y)$, and the case above with $\varphi^2$ and $\psi = 1$ gives $\int (E\varphi^2) \pi_Y \, d\lambda_Y = \langle \varphi, \varphi \rangle_{\pi_X}$. So $E|\varphi|$ and $E|\psi|$ lie in $L^2(\pi_Y)$. Then the case above, applied to $|\varphi|$ and $|\psi|$, shows that all the integrals converge absolutely, and the computation holds by Fubini's theorem.

The right side of @eq:mhgs-two-block is symmetric in $\varphi$ and $\psi$. With $\varphi = \mathbf{1}_A$ and $\psi = \mathbf{1}_B$, this is the reversibility of $P$. With $\psi = \varphi$, the right side is $\int (E\varphi)^2 \pi_Y \, d\lambda_Y \ge 0$.
:::

Positivity has a direct consequence for the autocovariances. Let $\varphi \in L^2(\pi_X)$ with $\pi_X(\varphi) = 0$, and let $X_0$ have the law $\pi_X$. Then $\operatorname{Cov}(\varphi(X_0), \varphi(X_k)) = \langle \varphi, P^k \varphi \rangle_{\pi_X}$. Reversibility makes $P$ self-adjoint on $L^2(\pi_X)$. So for $k = 2m$ this is $\langle P^m \varphi, P^m \varphi \rangle_{\pi_X} \ge 0$, and for $k = 2m + 1$ it is $\langle P^m \varphi, P P^m \varphi \rangle_{\pi_X} \ge 0$. All autocovariances of a stationary data augmentation chain are nonnegative.

## The Gaussian example

Take the bivariate normal law @eq:mhgs-bivariate. By @eq:mhgs-gibbs-normal, one step of the marginal chain from $x$ is
$$ x' = \rho y + \sqrt{1 - \rho^2} \, \xi_1 = \rho^2 x + \rho \sqrt{1 - \rho^2} \, \xi_2 + \sqrt{1 - \rho^2} \, \xi_1 , $$
where $y = \rho x + \sqrt{1 - \rho^2} \, \xi_2$. The noise is normal with the mean $0$ and the variance $\rho^2 (1 - \rho^2) + (1 - \rho^2) = 1 - \rho^4$. So the marginal chain is the AR(1) chain $X_{k+1} = \rho^2 X_k + \sqrt{1 - \rho^4} \, \zeta_{k+1}$ with independent standard normal $\zeta_k$. The standard normal law is invariant, as it must be. If $X_0$ is standard normal, then $\operatorname{Cov}(X_0, X_k) = \rho^{2k}$, which is nonnegative, as the theorem predicts.

How many independent draws is a path of $n$ sweeps worth? For $f(x) = x$ and $X_0$ standard normal,
$$ \begin{aligned} n \operatorname{Var}\Bigl( \frac{1}{n} \sum_{k=0}^{n-1} X_k \Bigr) &= 1 + 2 \sum_{k=1}^{n-1} \Bigl( 1 - \frac{k}{n} \Bigr) \rho^{2k} \\ &\to 1 + 2 \sum_{k \ge 1} \rho^{2k} = \frac{1 + \rho^2}{1 - \rho^2} , \end{aligned} $$ {#eq:mhgs-gibbs-variance}
where the limit holds by dominated convergence, since $\sum_k \rho^{2k} < \infty$. The limit is the *asymptotic variance* of $f$. Chapter 8 defines it for general chains in Section 8.8 and proves the central limit theorem behind it; here we only need the series. For $\rho = 0.9$ it is $1.81/0.19 \approx 9.53$. So the mean of $n$ sweeps has the variance of the mean of about $n/9.53$ independent draws. For $\rho = 0.99$ the factor is $99.50$.

The program runs $10^6$ sweeps from $(0, 0)$ with the seed $(2026, 75)$ and estimates the asymptotic variance by batch means with $100$ batches. Let $s^2$ be the sample variance of the $b$ batch means. If they were independent and normal with the variance $v$, then $(b - 1) s^2 / v$ would have a chi-squared law with $b - 1$ degrees of freedom, whose variance is $2(b - 1)$. The estimate of the asymptotic variance is proportional to $s^2$, so its relative standard error is about $\sqrt{2/(b - 1)}$. For $b = 100$ this is $0.14$.

The program gets $10.26$ for $\rho = 0.9$ and $108.6$ for $\rho = 0.99$, with the standard errors $1.5$ and $15$ by this rule. For a sample autocorrelation $r_k = c_k / c_0$ of a path $x_0, \ldots, x_{n-1}$ with the mean $m$, the error of $r_k$ is to first order the mean of the terms $((x_i - m)(x_{i+k} - m) - r_k (x_i - m)^2) / c_0$. Batch means of these terms give a standard error of $r_k$. The sample autocorrelations at the lags $1$ and $2$ for $\rho = 0.9$ are $0.810$ and $0.657$, with the standard errors $0.0006$ and $0.0010$, against $\rho^2 = 0.81$ and $\rho^4 = 0.6561$.

The random scan with $p_1 = p_2 = 1/2$ has an exact asymptotic variance too. Let $Z_k = (X_k, Y_k)$ after $k$ single updates. One update draws $x$ or $y$ from its conditional law, each with the probability $1/2$. By @eq:mhgs-gibbs-normal, the conditional mean of the new $x$ is $\rho Y_k$, and that of the new $y$ is $\rho X_k$. So
$$ \mathbb{E}[Z_{k+1} \mid Z_k] = A Z_k , \qquad A = \frac{1}{2} \begin{pmatrix} 1 & \rho \\ \rho & 1 \end{pmatrix} , $$
and $\mathbb{E}[Z_k \mid Z_0] = A^k Z_0$. Let $Z_0$ have the law $\pi$, with the covariance matrix $S = 2A$, and let $e_1 = (1, 0)^\top$. Then $\operatorname{Cov}(X_0, X_k) = \mathbb{E}[X_0 \, e_1^\top A^k Z_0] = e_1^\top A^k S e_1$. The matrix $A$ has the eigenvalues $\lambda_\pm = (1 \pm \rho)/2$ with the eigenvectors $(1, \pm 1)^\top$, and $S e_1 = (1, \rho)^\top = \frac{1 + \rho}{2} (1, 1)^\top + \frac{1 - \rho}{2} (1, -1)^\top$. Hence
$$ \operatorname{Cov}(X_0, X_k) = \frac{1 + \rho}{2} \lambda_+^k + \frac{1 - \rho}{2} \lambda_-^k . $$
The sum over all $k \in \mathbb{Z}$, as in @eq:mhgs-gibbs-variance, is the asymptotic variance per single update:
$$ \frac{1 + \rho}{2} \cdot \frac{1 + \lambda_+}{1 - \lambda_+} + \frac{1 - \rho}{2} \cdot \frac{1 + \lambda_-}{1 - \lambda_-} = \frac{(1 + \rho)^2 (3 + \rho) + (1 - \rho)^2 (3 - \rho)}{2 (1 - \rho^2)} = \frac{3 + 5 \rho^2}{1 - \rho^2} . $$ {#eq:mhgs-random-scan-variance}
For $\rho = 0.9$ this is $7.05/0.19 = 705/19 \approx 37.1$ per single update, or about $18.6$ per two updates, against $9.53$ for one sweep of the systematic scan. So the random scan is worse than the systematic scan at the same cost. With the seed $(2026, 75)$ and $100$ batches, the program estimates $28.97$ per single update, with a standard error of about $4.1$. Over the $30$ seeds $(2026, 75)$ to $(2026, 104)$, the estimates have the mean $38.4$ and the standard deviation $5.7$, so the mean has the standard error $1.0$.

::: check chk:mhgs-data-augmentation

1. For the Gaussian example with $\rho = 0.5$, what is the asymptotic variance of $f(x) = x$?
2. Why does @thm:mhgs-two-block exclude a data augmentation chain whose $X_1 = -X_0$ for all $X_0$?
3. Let $Y$ be independent of $X$ under $\pi$. What is the data augmentation kernel?
:::
