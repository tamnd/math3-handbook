---
title: A hypothesis on the boundary
---

A variance between batches cannot be negative. The hypothesis that it is $0$ puts the true parameter on the edge of the parameter set, and @thm:dlth-wilks does not apply. P2 computed one case (@pit:hyt-wilks-boundary). Here is the general one.

Let $B$ be a ball around $\theta_0$, and let the model exist and satisfy the conditions of @cor:mzes-mle for all $\theta \in B$. But we allow only the parameters with $\theta_1 \ge 0$: the parameter set $\Theta$ has $\Theta \cap B = \{ \theta \in B : \theta_1 \ge 0 \}$. The hypothesis is $\theta_1 = 0$, so $\Theta_0 = \{ \theta \in \Theta : \theta_1 = 0 \}$. The other parameters are free near $\theta_0$.

::: theorem thm:dlth-boundary (One parameter on the boundary) {lean="none: rests on thm:dlth-wilks"}
Let $\theta_0 \in \Theta_0$ be the true parameter. Let $\hat\theta$ and $\hat\theta^0$ be consistent near maxima of $\ell_n$ over $\Theta$ and over $\Theta_0$, as in Section 6.6. Then $Q_n^L = 2 (\ell_n(\hat\theta) - \ell_n(\hat\theta^0)) \Rightarrow \max(Z, 0)^2$ with a standard normal $Z$. The distribution function of the limit is
$$ \tfrac12 + \tfrac12 P(\chi^2_1 \le x) \qquad (x \ge 0) . $$ {#eq:dlth-half-mass}
:::

::: proof
Let $\theta_0 = 0$. @lem:dlth-quadratic holds for the model on $B$. Near $0$ the sets $\Theta$ and $\Theta_0$ are the half space $C = \{ h_1 \ge 0 \}$ and the subspace $C_0 = \{ h_1 = 0 \}$. Step 2 of the last proof uses only that $0$ lies in both sets, so $\hat h$ and $\hat h^0$ are $O_P(1)$, and @eq:dlth-square holds for them. The points $\hat w$ and $\hat w^0$ lie in $I^{1/2} C$ and in $I^{1/2} C_0$ with a chance that goes to $1$. We compare each with the point of its set that is nearest to $Z_n$. Let $d$ be the distance of a point from a set. Then
$$ Q_n^L = d(Z_n, I^{1/2} C_0)^2 - d(Z_n, I^{1/2} C)^2 + o_P(1) . $$ {#eq:dlth-cones}
Let $\nu$ be the unit vector in the direction of $I^{-1/2} e_1$. Since $e_1^{\mathsf T} I^{-1/2} I^{1/2} h = h_1$, the two sets are $\{ w : \nu^{\mathsf T} w = 0 \}$ and $\{ w : \nu^{\mathsf T} w \ge 0 \}$. So the difference of the squares is $(\nu^{\mathsf T} Z_n)^2 - \min(\nu^{\mathsf T} Z_n, 0)^2 = \max(\nu^{\mathsf T} Z_n, 0)^2$. The variable $\nu^{\mathsf T} Z_n$ has the limit law $N(0, 1)$, and the map $z \mapsto \max(z, 0)^2$ is continuous.
:::

In half of all samples the best allowed value is $\theta_1 = 0$, and the statistic is about $0$. For a test with the level $5$ percent we need $\frac12 P(\chi^2_1 > c) = 0.05$. So $c = 1.645^2 = 2.706$ and not $3.841$ (@fig:dlth-boundary). The larger value gives the size $0.025$. The p-value of $\chi^2_1$ must be halved.

::: figure fig:dlth-boundary {fig=p7-dlth-boundary width=0.85}
The distribution function @eq:dlth-half-mass (solid) starts at the height $\frac12$. The one of $\chi^2_1$ (dashed) starts at $0$. At the height $0.95$ they have the values $2.706$ and $3.841$.
:::

::: example ex:dlth-batches (A variance between batches)
Let $y_{ij} = \mu + b_i + e_{ij}$ for batches $i = 1, \ldots, m$ with $K$ values each, with independent $b_i \sim N(0, \sigma_b^2)$ and $e_{ij} \sim N(0, \sigma^2)$. One observation is one batch, a normal vector with the covariance matrix $\sigma^2 \mathbf{1}_K + \sigma_b^2 \mathbf{J}$, where all entries of $\mathbf{J}$ are $1$. This is a covariance matrix also for slightly negative $\sigma_b^2$, namely above $-\sigma^2/K$. So the theorem holds for $\sigma_b^2 = 0$ and $m \to \infty$.

The share $\frac12$ is a limit. The estimate of $\sigma_b^2$ is $0$ if and only if the $F$ statistic between the batches is at most $\frac{m}{m - 1}$. For $m = 6$ and $K = 5$ this has the chance $P(F_{5, 24} \le 1.2) = 0.661$.
:::

::: example ex:dlth-mixture (Is there a second component?)
Let the density be $(1 - \theta) f + \theta g$ with two known densities and $\theta \ge 0$. The score at $\theta = 0$ is $\frac gf - 1$. For $\theta < 0$ this may not be a density. But the proof uses only the expansion @eq:dlth-quadratic for $\theta \ge 0$, and this holds if $\int g^2/f < \infty$. So the limit is again @eq:dlth-half-mass. If $g$ has free parameters, then the data under $\theta = 0$ say nothing about them. The limit law is then of another kind, and without a bounded set of parameters the statistic can go to infinity; see the survey [@brazzalemameli2024].
:::

*Several signs.* By @eq:dlth-cones the limit depends on the shape of the parameter set near $\theta_0$. Let two parameters satisfy $\theta_1, \theta_2 \ge 0$, and let the hypothesis be $\theta_1 = \theta_2 = 0$ with $k = 2$. Then $I^{1/2} C$ is a sector with an angle $\alpha$, where $\cos \alpha = I_{12}/\sqrt{I_{11} I_{22}}$. The limit is a mixture of $\chi^2_0$ (the point $0$), $\chi^2_1$ and $\chi^2_2$ with the weights
$$ \frac{\pi - \alpha}{2 \pi} , \qquad \frac12 , \qquad \frac{\alpha}{2 \pi} , $$ {#eq:dlth-weights}
by @exr:dlth-quarter. A mixture of laws $\chi^2_j$ with such weights is a **chi-bar-squared distribution**.

::: check chk:dlth-boundary
1. The statistic has the value $3.1$. Compute the p-value with the right and with the wrong law.
2. For which $\alpha$ are the weights $\frac14, \frac12, \frac14$? What does this say about $I$?
3. Why does Wald's statistic without the restriction $\theta_1 \ge 0$ not have this problem?
:::
