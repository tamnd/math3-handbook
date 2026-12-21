---
title: Solutions
---

## Check yourself

::: answer chk:gmm-opening
1. The long kind has the weight 0.6924, so about 69 percent of the eruptions.
2. A normal density has one hump, at its mean. The mean 72.31 lies in the valley between the two humps of the waits, where few waits fall, and the curve is too low at both humps.
3. No. The long kind also has a positive density at 54. The responsibility is $0.3076 f(54; 54.20, 4.95^2) / f(54) = 0.997$, close to 1 but below it.
:::

::: answer chk:gmm-mixtures
1. $d = 2 + 3 \cdot 2 + 3 \cdot 3 = 17$.
2. All terms of the inner sum are at least 0, so the sum is at least any one of them, and the logarithm is increasing.
3. The density is largest at $x = \mu_j$, where it equals $(2\pi)^{-1} \det(\varepsilon I)^{-1/2} = (2\pi\varepsilon)^{-1}$. So the part is at most $1 / (4\pi\varepsilon)$.
:::

::: answer chk:gmm-em
1. $\mathcal{Z}$ has $2^{299}$ elements, and the E step computes $299 \cdot 2 = 598$ responsibilities.
2. Gibbs' inequality (@thm:mle-gibbs): the Kullback-Leibler divergence is at least 0.
3. $F(q, \theta_t) = \ell(\theta_t)$, by the case of equality in @prop:gmm-elbo.
:::

::: answer chk:gmm-gaussian
1. $N_1 = 1 + 0.5 + 0 = 1.5$ and $\hat\mu_1 = (1 \cdot 0 + 0.5 \cdot 2 + 0 \cdot 4) / 1.5 = \frac23$.
2. For a point far from all components every $a_{ij}$ is a large negative number, and $e^{a_{ij}}$ rounds to 0, so the logarithm of the sum would be $-\infty$. With the largest $a_{ij}$ taken out, the largest term is $e^0 = 1$, and the sum lies between 1 and $k$.
3. $B = S^{1/2} \Sigma^{-1} S^{1/2}$, which is $I$ when $\Sigma = S$.
:::

::: answer chk:gmm-hard
1. $\gamma_{i1} = e^{-1/2} / (e^{-1/2} + e^{-3/2}) = 1 / (1 + e^{-1}) = 0.731$.
2. The point needs a unique nearest centre. With a tie, the two responsibilities tend to $\frac12$ each.
3. k-means gives each bird one label and has no probability model. The distances to the centres do not say how likely each cluster is.
:::

::: answer chk:gmm-convergence
1. A fit with $k$ components is also a fit with $k + 1$, with an added component of weight 0. So the largest likelihood over the larger family is at least as large.
2. By $\frac12 \log 221 = 2.70$.
3. That the components overlap and the likelihood is flat in some direction, so the parameters are poorly determined.
:::

::: answer chk:gmm-missing
1. All $x_i$ are observed, so every M step computes the mean and the variance of the same numbers.
2. EM adds $m \tau^2 = 6 \cdot 373.25 = 2239.5$ at the limit, because $E(y_i^2 \mid x_i) = \hat y_i^2 + \tau^2$: a fill is a guess with the spread $\tau^2$.
3. By the factor $m / n = 0.4$, once the line has converged.
:::

## Exercises

::: solution exr:gmm-resp-hand
The two normal densities share their constant, so
$$ \gamma_1(x) = \frac{e^{-x^2/2}}{e^{-x^2/2} + e^{-(x - 2)^2/2}} = \frac{1}{1 + e^{(x^2 - (x - 2)^2)/2}} = \frac{1}{1 + e^{2x - 2}} . $$
At $x = 1.5$ this is $1 / (1 + e) = 0.269$, and $\gamma_2 = 0.731$.
:::

::: solution exr:gmm-density-hand
With $\varphi(1) = 0.24197$ for the standard normal density, the second component has the density $\frac12 \varphi\big(\frac{1 - 3}{2}\big) = 0.12099$ at 1. So $f(1) = 0.3 \cdot 0.24197 + 0.7 \cdot 0.12099 = 0.07259 + 0.08469 = 0.1573$. The second component has the larger responsibility, $0.08469 / 0.1573 = 0.538$, though its mean is farther, because it has the larger weight and spread.
:::

::: solution exr:gmm-params-hand
All four have $k - 1$ weights and $kp$ means. The covariances add (a) $kp(p+1)/2$, (b) $kp$, (c) $k$ and (d) $p(p+1)/2$. For $k = 3$ and $p = 4$ the totals are 44, 26, 17 and 24.
:::

::: solution exr:gmm-one-normal-bounded
1. With $k = 1$ every responsibility is 1, so $Q(\theta \mid \theta') = \ell(\theta)$, and @thm:gmm-m-step says that $\ell$ is largest at $\mu = \bar x$ and $\Sigma = S$. There the quadratic forms add to $\sum_i (x_i - \bar x)^{\mathsf T} S^{-1} (x_i - \bar x) = n \operatorname{tr}(S^{-1} S) = np$, so $\ell = -\frac n2 \log\det(2\pi S) - \frac{np}{2}$.
2. Let all points satisfy $v^{\mathsf T} x_i = c$ with $\lVert v \rVert = 1$. Take $\mu = \bar x$ and $\Sigma_s = (I - v v^{\mathsf T}) + s^2 v v^{\mathsf T}$. Then $\det\Sigma_s = s^2$ and $\Sigma_s^{-1} = (I - v v^{\mathsf T}) + s^{-2} v v^{\mathsf T}$. Since $v^{\mathsf T}(x_i - \bar x) = 0$, the quadratic forms do not depend on $s$, and $\ell = c' - n \log s \to \infty$ as $s \to 0$.
:::

::: solution exr:gmm-elbo-kl
Here $F(q, \theta) = E \log Y$ and
$$ E \, Y = \sum_{z} q(z) \frac{f(x, z; \theta)}{q(z)} = f(x; \theta) . $$
The logarithm is concave, so Jensen's inequality gives $E \log Y \le \log E \, Y = \ell(\theta)$. For the case of equality this route needs the strict form of Jensen's inequality, from part 3 of @exr:exp-jensen-cases: for a strictly concave function, equality holds only when $Y$ is constant. Then $f(x, z; \theta) = c \, q(z)$ for all $z$, adding over $z$ gives $c = f(x; \theta)$, and $q = f(\cdot \mid x; \theta)$.
:::

::: solution exr:gmm-label-switching
1. $\pi f(x; \mu, \sigma^2) + (1 - \pi) f(x; \mu, \sigma^2) = f(x; \mu, \sigma^2)$ for every $\pi$. So a whole segment of parameters gives one density, and the model is not identifiable there, even up to the order of the components. The data cannot estimate $\pi$ at such a point.
2. The average has the weights $\frac12, \frac12$, both means $\frac12(\mu_1 + \mu_2)$ and both variances $\frac12(\sigma_1^2 + \sigma_2^2)$. Its two components are equal, so it is one normal law. For the waits this is $\mathcal{N}(67.28, 40.44)$, with one hump in the valley of the data. Runs that return $\theta$ and $\theta^\sigma$ describe the same fit, so components must be matched, for example by sorting the means, before any average.
:::

::: solution exr:gmm-weights-lagrange
Put $L = \sum_j N_j \log \pi_j - \lambda (\sum_j \pi_j - 1)$. Then $\partial L / \partial \pi_j = N_j / \pi_j - \lambda = 0$ gives $\pi_j = N_j / \lambda$, and the constraint gives $\lambda = \sum_j N_j = n$. So $\pi_j = N_j / n > 0$, and the constraints $\pi_j \ge 0$ hold. The Lagrange condition gives only a critical point. Here it is a maximum because $\sum_j N_j \log \pi_j$ is a [[concave-function|concave function]] on the convex set of weights. The proof by $\log u \le u - 1$ compares $\hat\pi$ with every other point directly, so it needs neither derivatives nor a second-order check.
:::

::: solution exr:gmm-fisher
1. $\nabla \ell(\theta') = \sum_z \nabla_\theta f(x, z; \theta') / f(x; \theta')$, a finite sum of derivatives. The gradient of $Q(\cdot \mid \theta')$ at $\theta'$ is
$$ \sum_z f(z \mid x; \theta') \frac{\nabla_\theta f(x, z; \theta')}{f(x, z; \theta')} = \sum_z \frac{\nabla_\theta f(x, z; \theta')}{f(x; \theta')} , $$
the same sum.
2. At an interior maximizer the gradient of $Q(\cdot \mid \theta')$ is 0, so $\nabla \ell(\theta') = 0$ by part 1.
3. By part 1 the step is $\theta_{t+1} = \theta_t + s \nabla \ell(\theta_t)$, gradient ascent on $\ell$.
:::

::: solution exr:gmm-m-step-calculus
1. With $P = \Sigma^{-1}$, the part of $Q_j$ that depends on $\mu$ and $P$ is $\frac12 \sum_i \gamma_{ij} \big( \log\det P - (x_i - \mu)^{\mathsf T} P (x_i - \mu) \big)$. The gradient in $\mu$ is $\sum_i \gamma_{ij} P (x_i - \mu)$, which is 0 at $\mu = \hat\mu_j$. With $\partial \log\det P / \partial P = P^{-1}$ and $\partial \operatorname{tr}(P A) / \partial P = A$, the gradient in $P$ is $\frac12 \big( N_j P^{-1} - \sum_i \gamma_{ij} (x_i - \mu)(x_i - \mu)^{\mathsf T} \big)$, which is 0 at $P^{-1} = \hat\Sigma_j$. The weights follow from @exr:gmm-weights-lagrange.
2. Write $\phi(P) = -\log\det P + \operatorname{tr}(P S)$. Along a line $P + tA$, $-\log\det(P + tA) = -\log\det P - \sum_l \log(1 + t \nu_l)$, where $\nu_l$ are the eigenvalues of $P^{-1/2} A P^{-1/2}$, and this is convex in $t$. So $\phi$ is convex, and for any $P^*$ and $P$ in the set, $\phi(P) \ge \phi(P^*) + \operatorname{tr}\big( \nabla\phi(P^*) (P - P^*) \big)$. Take $P^* = \Sigma_\varepsilon^{-1}$. Then $\nabla\phi(P^*) = S - \Sigma_\varepsilon = -K$ with $K = U \operatorname{diag}(\max(\lambda_l, \varepsilon) - \lambda_l) U^{\mathsf T}$, which is positive semidefinite. Each diagonal entry of $K$ is 0 unless $\max(\lambda_l, \varepsilon) = \varepsilon$, so $K (P^* - \varepsilon^{-1} I) = 0$. Hence
$$ \phi(P) - \phi(P^*) \ge \operatorname{tr}\big( K (P^* - P) \big) = \operatorname{tr}\big( K (\varepsilon^{-1} I - P) \big) \ge 0 , $$
since the trace of a product of two positive semidefinite matrices is at least 0, and $\varepsilon^{-1} I - P$ is positive semidefinite for every $P$ in the set. As $g(\Sigma) = \phi(\Sigma^{-1})$, the matrix $\Sigma_\varepsilon$ minimizes $g$ over the set.
:::

::: solution exr:gmm-hard-unequal
1. Divide the numerator and the denominator of $\gamma_{ij}$ by $\pi_c \exp(-d_{ic} / (2\sigma^2))$. Each term with $l \ne c$ becomes $(\pi_l / \pi_c) \exp(-(d_{il} - d_{ic}) / (2\sigma^2))$, which still tends to 0, since a fixed factor does not change the limit.
2. $\gamma_1(x) = \frac12$ when $\pi_1 e^{-\lVert x - \mu_1 \rVert^2 / (2\sigma^2)} = \pi_2 e^{-\lVert x - \mu_2 \rVert^2 / (2\sigma^2)}$, that is $\lVert x - \mu_1 \rVert^2 - \lVert x - \mu_2 \rVert^2 = 2\sigma^2 \log(\pi_1 / \pi_2)$. With the midpoint $c = \frac12(\mu_1 + \mu_2)$, the left side is $2 (x - c)^{\mathsf T} (\mu_2 - \mu_1)$. So the set is the hyperplane $(x - c)^{\mathsf T} u = \sigma^2 \log(\pi_1 / \pi_2) / \lVert \mu_2 - \mu_1 \rVert$, with $u$ the unit vector from $\mu_1$ toward $\mu_2$. When $\pi_1 > \pi_2$ it moves toward $\mu_2$, so the heavier component claims more space. The shift tends to 0 with $\sigma$.
:::

::: solution exr:gmm-missing-factor
1. For $i \in \mathcal{M}$ the observed density is $\int f(x_i) f(y \mid x_i) \, dy = f(x_i)$. So the likelihood is $\prod_i f(x_i; \mu_x, \sigma_{xx}) \prod_{i \in O} f(y_i \mid x_i; \alpha, \beta, \tau^2)$. The map from $(\mu_x, \sigma_{xx}, \alpha, \beta, \tau^2)$ to the five moments, with $\mu_y = \alpha + \beta \mu_x$, $\sigma_{xy} = \beta \sigma_{xx}$ and $\sigma_{yy} = \tau^2 + \beta^2 \sigma_{xx}$, is one-to-one, and the two factors have no parameter in common. The first factor is a normal sample, maximized by $\bar x$ and $\frac1n \sum_i d_i^2$. The second is a normal linear model on the $n - m$ indices of $O$, maximized by the least squares line and $\tau^2 = \mathrm{RSS}_O / (n - m)$.
2. These are the values in the limit of @thm:gmm-missing-normal, so EM converges to the maximum likelihood estimate.
3. $\hat\mu_y = 104.19$ and the correlation $\hat\sigma_{xy} / (\hat\sigma_{xx} \hat\sigma_{yy})^{1/2} = 0.8639$.
:::

::: solution exr:gmm-dlr-rate
Since $M(\theta')$ maximizes $Q(\cdot \mid \theta')$, $\nabla_1 Q(M(\theta'), \theta') = 0$ for $\theta'$ near $\theta^*$, where $\nabla_1$ is the gradient in the first argument. Differentiate at $\theta^*$, with $M(\theta^*) = \theta^*$: $\nabla_{11} Q \, J + \nabla_{12} Q = 0$, so $J = I_c^{-1} \nabla_{12} Q(\theta^* \mid \theta^*)$. Write $Q(\theta \mid \theta') = \ell(\theta) + H(\theta \mid \theta')$ as in the proof of @thm:gmm-em-ascent. Then $\nabla_{12} Q = \nabla_{12} H$. By @exr:gmm-fisher with $H$ in place of $Q$, $\nabla_1 H(\theta' \mid \theta') = \sum_z \nabla_\theta f(z \mid x; \theta') = 0$ for all $\theta'$, and the derivative of this identity gives $\nabla_{11} H + \nabla_{12} H = 0$ at $(\theta^*, \theta^*)$. So $\nabla_{12} Q = I_m$ with $I_m = -\nabla_{11} H(\theta^* \mid \theta^*)$, which is positive semidefinite because $H(\cdot \mid \theta^*)$ is largest at $\theta^*$ by Gibbs' inequality. Also $I_c = I_o + I_m$. So $J = I_c^{-1} I_m = I - I_c^{-1} I_o$. The matrix $J$ has the same eigenvalues as the symmetric matrix $I_c^{-1/2} I_m I_c^{-1/2} = I - I_c^{-1/2} I_o I_c^{-1/2}$. The first form is positive semidefinite, so the eigenvalues are at least 0. The second form is $I$ minus a positive definite matrix, so they are below 1. The matrix $I_m$ is the Fisher information of the latent variables given the data: the information that a complete sample would add.
:::

::: solution exr:gmm-wu
The M step has a maximizer at every $\theta_t$, so the sequence exists. All $\theta_t$ lie in the compact set $K = \{\ell \ge \ell(\theta_0)\}$, by @thm:gmm-em-ascent, and $\ell(\theta_t)$ increases to a limit $\ell^*$, finite because $\ell$ is continuous on $K$. Let $\theta_{t_s} \to \bar\theta$. Passing to a further subsequence, $\theta_{t_s + 1} \to \tilde\theta$ in $K$. For every $\theta$, $Q(\theta_{t_s + 1} \mid \theta_{t_s}) \ge Q(\theta \mid \theta_{t_s})$, and continuity gives $Q(\tilde\theta \mid \bar\theta) \ge Q(\theta \mid \bar\theta)$: the M step map is closed. By continuity $\ell(\tilde\theta) = \ell(\bar\theta) = \ell^*$. Apply @thm:gmm-em-ascent to the step from $\bar\theta$ to $\tilde\theta$: $0 = \ell(\tilde\theta) - \ell(\bar\theta) \ge Q(\tilde\theta \mid \bar\theta) - Q(\bar\theta \mid \bar\theta) \ge 0$. So $\bar\theta$ also maximizes $Q(\cdot \mid \bar\theta)$, and since $\Theta$ is open and $f(x, z; \theta)$ is differentiable in $\theta$, part 2 of @exr:gmm-fisher shows that $\bar\theta$ is a critical point of $\ell$, with $\ell(\bar\theta) = \ell^*$.
:::

::: solution exr:gmm-bic-faithful
The program prints the values of the table in @sec:gmm-convergence. For $k = 3$ the weights and means, by the mean wait, are 0.362 at $(55.18, 4.56)$, 0.324 at $(79.19, 3.84)$ and 0.314 at $(84.49, 1.89)$. For $k = 4$ they are 0.240 at $(52.10, 4.52)$, 0.327 at $(72.48, 4.40)$, 0.133 at $(79.50, 2.98)$ and 0.300 at $(84.63, 1.89)$. The component of the long eruptions, wide in the wait at $k = 2$, splits into eruptions after short waits and after long waits. The short eruptions stay together.
:::

::: solution exr:gmm-waits-bic
The log-likelihoods are $-1210.49$, $-1157.54$, $-1156.28$ and $-1150.34$, and the BIC values are 2432.38, 2343.59, 2358.17 and 2363.39, so $k = 2$ has the least BIC. At $k = 4$ the rule discards 3 of the 20 runs. Each ends at $\ell = -1141.51$, with the weights 0.0636, 0.2594, 0.6736 and 0.0033 and the means 49.52, 55.96, 80.59 and 108.00. The variances are 1.04, 27.27, 48.06 and $10^{-6}$. The last component sits on the longest wait, 108 minutes, which occurs once. Its weight is $1/299 < 2/299$ and its variance is at the floor: it is the spike of part 1 of @thm:gmm-unbounded. Its BIC is 2345.72. With the floor $10^{-7}$ the variance falls to $10^{-7}$. The spike holds one point and has one eigenvalue, so $\ell$ rises by $\frac12 \log 10 = 1.15$ and BIC falls by $\log 10 = 2.30$ to 2343.41, below the value for $k = 2$. Without the rule, the choice of $k$ would depend on the floor.
:::

::: solution exr:gmm-penguins-doubt
Number the 342 complete birds from 0, in the order of the data file. The birds 72 and 130 are Adelie, with the largest responsibilities 0.711 and 0.797. The birds 277, 282, 304, 306, 328 and 338 are Chinstrap, with 0.881, 0.662, 0.832, 0.553, 0.621 and 0.898. Their responsibility for the Gentoo cluster is 0 to three digits, so the doubt is between Adelie and Chinstrap. The adjusted Rand index of the mixture and k-means is 0.8242.
:::

::: solution exr:gmm-auto-rate
The program finds
$$ J = \begin{pmatrix} 0.015075 & -7.0516 \\ -9.858 \cdot 10^{-6} & 0.009077 \end{pmatrix} , $$
with the eigenvalues 0.020937 and 0.003216, against $m / n = 0.015075$. The errors of $\beta$ are $-3.58 \cdot 10^{-4}$ at the start and $-6.02 \cdot 10^{-6}$, $-1.21 \cdot 10^{-7}$, $-2.52 \cdot 10^{-9}$, $-5.28 \cdot 10^{-11}$ and $-1.11 \cdot 10^{-12}$ after the five steps. The ratios are 0.0168, 0.0201, 0.0208, 0.0209 and 0.0209, and they tend to the largest eigenvalue. It exceeds $m / n$ because the cars with holes are light: their $d_i$ have the sum $-2807$, so $C$ couples the intercept and the slope.
:::

::: solution exr:gmm-lean-log
```lean
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith

theorem gmm_log_le_sub_one (x : ℝ) (hx : 0 < x) : Real.log x ≤ x - 1 :=
  Real.log_le_sub_one_of_pos hx

theorem gmm_log_le_sub_one' (x : ℝ) (hx : 0 < x) : Real.log x ≤ x - 1 := by
  have h := Real.add_one_le_exp (Real.log x)
  rw [Real.exp_log hx] at h
  linarith
```
The second proof applies $y + 1 \le e^y$ at $y = \log x$, which gives $\log x + 1 \le e^{\log x} = x$, and `linarith` moves the 1 across. With $x = \pi_j / \hat\pi_j$ this inequality gives the weights of @thm:gmm-m-step, and with $x = Y$ it gives the step from Jensen to Gibbs.
:::
