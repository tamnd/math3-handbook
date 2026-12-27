---
title: The convolution theorem
---

The limit law of a regular estimator is the law of a sum of two independent variables. One of the two is always the same normal variable.

## The theorem

From now on $I$ is invertible. The matrix
$$ \Sigma = \dot\psi \, I^{-1} \dot\psi^{\mathsf T} $$ {#eq:cvlm-sigma}
is the bound of Chapter 3 for unbiased estimators of $\psi$ from one observation. For two laws $L_1, L_2$ on $\mathbb{R}^m$ let $L_1 * L_2$ be the law of the sum of two independent vectors with these laws. The next result is the **Hájek-Le Cam convolution theorem**.

::: theorem thm:cvlm-convolution (Hájek and Le Cam) {lean="none: not in Mathlib"}
Let the model have local asymptotic normality at the inner point $\theta_0$ of $\Theta \subseteq \mathbb{R}^k$, with an invertible $I$. Let $\psi \colon \Theta \to \mathbb{R}^m$ be differentiable at $\theta_0$, and let $T_n$ be regular for $\psi$ at $\theta_0$ with the limit law $L$. Then there is exactly one law $M$ on $\mathbb{R}^m$ with
$$ L = N(0, \Sigma) * M , \qquad \Sigma = \dot\psi \, I^{-1} \dot\psi^{\mathsf T} . $$ {#eq:cvlm-convolution}
Moreover, under $\theta_0$
$$ \big( \sqrt n \, (T_n - \psi(\theta_0)) - \dot\psi I^{-1} \Delta_n , \; \Delta_n \big) \Rightarrow (R, \Delta) , $$ {#eq:cvlm-split}
where $R \sim M$ and $\Delta \sim N(0, I)$ are independent.
:::

*Plan of the proof.*

1. Take a subsequence along which $S_n = \sqrt n \, (T_n - \psi(\theta_0))$ and $\Delta_n$ have a joint limit law under $\theta_0$.
2. For each $h$ the third lemma gives the limit of $S_n$ under $\theta_0 + h/\sqrt n$. Regularity gives it a second time. This is an identity for all real $h$.
3. Both sides are power series in $h$, so the identity holds for complex $h$.
4. For suitable complex $h$ it says that $R$ and $\Delta$ are independent.

::: proof
*Step 1.* Under $\theta_0$ we have $S_n \Rightarrow L$ (take $h = 0$) and $\Delta_n \Rightarrow N(0, I)$. So the laws of $S_n$ are tight, those of $\Delta_n$ too, and hence those of the pairs (@thm:wconv-prokhorov). Take any subsequence. By the same theorem it has a further subsequence along which $(S_n, \Delta_n) \Rightarrow (S, \Delta)$ under $\theta_0$, with $S \sim L$ and $\Delta \sim N(0, I)$. We work along this one.

*Step 2.* Fix $h \in \mathbb{R}^k$. By @eq:cgla-lan, @thm:wconv-slutsky and the mapping theorem (@thm:wconv-mapping), under $\theta_0$,
$$ \Big( S_n, \frac{dP^n_{\theta_0 + h/\sqrt n}}{dP^n_{\theta_0}} \Big) \Rightarrow (S, V) , \qquad V = e^{h^{\mathsf T} \Delta - \frac12 h^{\mathsf T} I h} . $$
The laws are contiguous (@cor:cgla-linear). So by @thm:cgla-third-lemma $S_n$ has under $\theta_0 + h/\sqrt n$ the limit law $B \mapsto E [\mathbf{1}_B(S) V]$. By @eq:cvlm-shift this law is that of $S' + \dot\psi h$ with $S' \sim L$. Let $\varphi_L$ be the characteristic function of $L$ and $u \in \mathbb{R}^m$. The means of $e^{i u^{\mathsf T} x}$ under the two laws are equal, and so
$$ E \, e^{i u^{\mathsf T} S + h^{\mathsf T} \Delta} = e^{\frac12 h^{\mathsf T} I h + i u^{\mathsf T} \dot\psi h} \, \varphi_L(u) . $$ {#eq:cvlm-identity}

*Step 3.* Fix $u$. Both sides of @eq:cvlm-identity have a meaning for $h \in \mathbb{C}^k$, since $E e^{r \lvert \Delta \rvert} < \infty$ for every $r$. We claim that they agree there. Fix all coordinates of $h$ except $h_j$. On the left we expand $e^{h_j \Delta_j}$. The sum of the absolute values of all terms is at most $e^{r \lvert \Delta \rvert}$ for some $r$. So by dominated convergence the left side is a power series in $h_j$ that converges for each $h_j \in \mathbb{C}$. The right side is the exponential of a polynomial in $h_j$ of degree 2, so it is such a series too. Let the identity hold for complex $h_1, \ldots, h_{j-1}$ and real $h_j, \ldots, h_k$. Then the two power series in $h_j$ agree for real $h_j$, so they have the same coefficients (@cor:ps-uniqueness, for the real and the imaginary parts), and they agree for complex $h_j$. After $k$ such steps the claim is proved.

*Step 4.* Let $v \in \mathbb{R}^k$, $w = I^{-1} \dot\psi^{\mathsf T} u$ and $h = i (v - w)$. Put $R = S - \dot\psi I^{-1} \Delta$. Since $w^{\mathsf T} \Delta = u^{\mathsf T} \dot\psi I^{-1} \Delta$, the left side of @eq:cvlm-identity is $E \, e^{i u^{\mathsf T} R + i v^{\mathsf T} \Delta}$. Since $u^{\mathsf T} \dot\psi = w^{\mathsf T} I$, the exponent on the right side is
$$ - \tfrac12 (v - w)^{\mathsf T} I (v - w) - w^{\mathsf T} I (v - w) = - \tfrac12 v^{\mathsf T} I v + \tfrac12 w^{\mathsf T} I w , $$
and $w^{\mathsf T} I w = u^{\mathsf T} \Sigma u$. So for all $u$ and $v$
$$ E \, e^{i u^{\mathsf T} R + i v^{\mathsf T} \Delta} = e^{\frac12 u^{\mathsf T} \Sigma u} \varphi_L(u) \cdot e^{-\frac12 v^{\mathsf T} I v} . $$ {#eq:cvlm-product}
For $v = 0$ this gives $\varphi_R(u) = e^{\frac12 u^{\mathsf T} \Sigma u} \varphi_L(u)$. So the right side is $\varphi_R(u) \varphi_\Delta(v)$, and $R$ and $\Delta$ are independent by @prop:chf-vector-uniqueness.

*The end.* Let $M$ be the law of $R$. Now $S = \dot\psi I^{-1} \Delta + R$ is a sum of two independent vectors, and $\dot\psi I^{-1} \Delta \sim N(0, \Sigma)$. This is @eq:cvlm-convolution. It gives $\varphi_L(u) = e^{-\frac12 u^{\mathsf T} \Sigma u} \varphi_M(u)$, so $M$ is unique and does not depend on the subsequence. Every subsequence has a further subsequence with the limit @eq:cvlm-split, so the whole sequence has this limit.
:::

The proof used only @eq:cgla-delta and @eq:cgla-lan. So the theorem holds for each sequence of experiments with these two properties. The matrix $\dot\psi$ may have any rank.

@fig:cvlm-independence shows the two parts for the median.

::: figure fig:cvlm-independence {fig=p7-cvlm-independence width=0.98 panels=2}
$400$ samples of $n = 100$ values from $N(0, 1)$, with $T_n$ the median. (a) The error $S_n = \sqrt n \, T_n$ against $\Delta_n = \sqrt n \bar X$, with the line $S_n = \Delta_n$. (b) The rest $S_n - \Delta_n$ against $\Delta_n$: no dependence is left.
:::

## Examples

::: example ex:cvlm-convolution (A mean with an error, and the median)
Let $P_\theta = N(\theta, 1)$ and $\psi(\theta) = \theta$, so $\Sigma = 1$ at each $\theta_0$.

*An added error.* Let $W$ have any law $M$, independent of the data. The estimator $\bar X + W/\sqrt n$ is regular with $L = N(0, 1) * M$. So every $M$ occurs in @eq:cvlm-convolution.

*The median* is regular with $L = N(0, \frac\pi2)$. The variances of independent normal variables add, so
$$ N \big( 0, \tfrac\pi2 \big) = N(0, 1) * N \big( 0, \tfrac\pi2 - 1 \big) , \qquad \tfrac\pi2 - 1 = 0.571 . $$
Since $M$ is unique, it is $N(0, \frac\pi2 - 1)$ (@fig:cvlm-convolution). The median behaves like the mean with an independent error.
:::

::: figure fig:cvlm-convolution {fig=p7-cvlm-convolution width=0.8}
The limit law $N(0, 1)$ of the mean (solid), the law $M = N(0, 0.571)$ of the added error (dotted), and their convolution $N(0, \frac\pi2)$ (thick, colored), the limit law of the median.
:::

::: corollary cor:cvlm-covariance (The covariance bound) {lean="none: rests on thm:cvlm-convolution"}
Let $T_n$, $L$, $M$ and $\Sigma$ be as in @thm:cvlm-convolution.

1. If $L$ has finite second moments, then so has $M$, and
$$ \operatorname{Cov} L = \Sigma + \operatorname{Cov} M \ge \Sigma . $$ {#eq:cvlm-covariance}
Here $\operatorname{Cov} L = \Sigma$ if and only if $M$ is a point mass.
2. For every $u \in \mathbb{R}^m$
$$ \liminf_{n \to \infty} \, n E_{\theta_0} \big( u^{\mathsf T} (T_n - \psi(\theta_0)) \big)^2 \ge u^{\mathsf T} \Sigma \, u . $$ {#eq:cvlm-mse}
:::

::: proof
*Part 1.* Let $Y \sim N(0, \Sigma)$ and $R \sim M$ be independent, so $Y + R \sim L$. If $E \lvert Y + R \rvert^2 < \infty$, then $E \lvert y + R \rvert^2 < \infty$ for almost every value $y$ of $Y$ (@thm:fub-tonelli), so $E \lvert R \rvert^2 < \infty$. The covariances of independent vectors add. And $\operatorname{Cov} M = 0$ means that $R$ is constant.

*Part 2.* Let $S \sim L$. For each $K$ the function $\min \{(u^{\mathsf T} x)^2, K\}$ is bounded and continuous, so the lower limit is at least $E \min \{(u^{\mathsf T} S)^2, K\}$. Let $K \to \infty$. The lower limit is at least $E (u^{\mathsf T} S)^2$ (possibly $\infty$). With $S = Y + R$ and $E Y = 0$ this is $u^{\mathsf T} \Sigma u + E (u^{\mathsf T} R)^2$.
:::

The two parts are different statements. The variance of a limit law can be smaller than the limit of the variances, because rare large errors count in the second one only.

There is a second view. By @thm:cgla-representation the limit laws of $S_n$ for all $h$ are the laws of one randomized rule for one observation $X \sim N(h, I^{-1})$. For a regular $T_n$ this rule has for each $h$ the law of $\dot\psi X$ plus independent noise.

## Without regularity

Hodges's estimator is superefficient at one point only. The next theorem shows that this is no accident. We state it without proof [@vandervaart1997, Section 27.3; @vandervaart1998, Section 8.6], and @exr:cvlm-almost-all proves it for one parameter.

::: theorem thm:cvlm-almost-all (Almost all parameters) {lean="none: not in Mathlib"}
Let $\Theta \subseteq \mathbb{R}^k$ be open, let the densities $p_\theta(x)$ be jointly measurable, and let the model be differentiable in quadratic mean at every $\theta$ with an invertible $I(\theta)$. Let $\psi$ be differentiable on $\Theta$. For every $\theta \in \Theta$ let $\sqrt n \, (T_n - \psi(\theta)) \Rightarrow L_\theta$ under $\theta$. Then for almost every $\theta$ there is a law $M_\theta$ with $L_\theta = N(0, \Sigma_\theta) * M_\theta$, where $\Sigma_\theta$ is the matrix @eq:cvlm-sigma at $\theta$.
:::

::: check chk:cvlm-convolution
1. In the model $N(\theta, 1)$ a regular estimator has the limit law $L$ with the density $\frac12 e^{-\lvert x \rvert}$. Is this possible? Look at $e^{u^2/2} \varphi_L(u)$ with $\varphi_L(u) = \frac{1}{1 + u^2}$.
2. For which regular estimators is $\Delta_n$ independent of $S_n$ in the limit?
3. Where does the proof use regularity for vectors $h \ne 0$?
:::
