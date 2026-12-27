---
title: A hypothesis on the boundary
---

A variance between batches cannot be negative. The hypothesis that it is $0$ puts the true parameter on the edge of the parameter set, and @thm:dlth-wilks does not apply. P2 computed one case (@pit:hyt-wilks-boundary).

Let the model exist on a ball $B$ around $\theta_0$ and satisfy the conditions of @cor:mzes-mle there. But we allow only the parameters with $\theta_1 \ge 0$: the parameter set $\Theta$ has $\Theta \cap B = \{ \theta \in B : \theta_1 \ge 0 \}$. The hypothesis is $\theta_1 = 0$, so $\Theta_0 = \{ \theta \in \Theta : \theta_1 = 0 \}$.

::: theorem thm:dlth-boundary (One parameter on the boundary) {lean="none: not in Mathlib"}
Let $\theta_0 \in \Theta_0$ be the true parameter. Let $\hat\theta$ and $\hat\theta^0$ be consistent near maxima of $\ell_n$ over $\Theta$ and over $\Theta_0$, as in Section 6.6. Then $Q_n^L \Rightarrow \max(Z, 0)^2$ with a standard normal $Z$. The distribution function of the limit is
$$ \tfrac12 + \tfrac12 P(\chi^2_1 \le x) \qquad (x \ge 0) . $$ {#eq:dlth-half-mass}
:::

::: proof
Let $\theta_0 = 0$. @lem:dlth-quadratic holds for the model on $B$. Near $0$ the sets $\Theta$ and $\Theta_0$ are the half space $C = \{ h_1 \ge 0 \}$ and the subspace $C_0 = \{ h_1 = 0 \}$. Step 2 of the last proof uses only that $0$ lies in both sets, so $\hat h$ and $\hat h^0$ are $O_P(1)$, and @eq:dlth-square holds for them. The points $\hat w$ and $\hat w^0$ lie in $I^{1/2} C$ and in $I^{1/2} C_0$ with a chance that goes to $1$. We compare each with the point of its set that is nearest to $Z_n$. These points belong to parameters in $B \cap \Theta$ and in $B \cap \Theta_0$ with a chance that goes to $1$. With the distance $d$ of a point from a set we get
$$ Q_n^L = d(Z_n, I^{1/2} C_0)^2 - d(Z_n, I^{1/2} C)^2 + o_P(1) . $$ {#eq:dlth-cones}
Let $\nu$ be the unit vector in the direction of $I^{-1/2} e_1$. Since $e_1^{\mathsf T} I^{-1/2} I^{1/2} h = h_1$, the two sets are $\{ w : \nu^{\mathsf T} w = 0 \}$ and $\{ w : \nu^{\mathsf T} w \ge 0 \}$. So the difference of the squares is $(\nu^{\mathsf T} Z_n)^2 - \min(\nu^{\mathsf T} Z_n, 0)^2 = \max(\nu^{\mathsf T} Z_n, 0)^2$. The variable $\nu^{\mathsf T} Z_n$ has the limit law $N(0, 1)$, and the map $z \mapsto \max(z, 0)^2$ is continuous.
:::

In about half of all samples the statistic is nearly $0$. For a test with the level $5$ percent we need $\frac12 P(\chi^2_1 > c) = 0.05$. So $c = 1.645^2 = 2.706$ and not $3.841$ (@fig:dlth-boundary). For a positive value of the statistic the p-value of $\chi^2_1$ must be halved. For the value $0$ the p-value is $1$.

::: figure fig:dlth-boundary {fig=p7-dlth-boundary width=0.85}
The distribution function @eq:dlth-half-mass (solid) starts at the height $\frac12$. The one of $\chi^2_1$ (dashed) starts at $0$. At the height $0.95$ they have the values $2.706$ and $3.841$.
:::

::: example ex:dlth-batches (A variance between batches)
Let $y_{ij} = \mu + b_i + e_{ij}$ for $m$ batches with $K$ values each, with independent $b_i \sim N(0, \sigma_b^2)$ and $e_{ij} \sim N(0, \sigma^2)$. One observation is one batch, a normal vector. Its covariance matrix has the entries $\sigma_b^2$, plus $\sigma^2$ on the diagonal. This is a covariance matrix for all $\sigma_b^2 > -\sigma^2/K$. So the theorem holds for $\sigma_b^2 = 0$ and $m \to \infty$.

The share $\frac12$ is a limit. The estimate of $\sigma_b^2$ is $0$ if and only if the $F$ statistic between the batches is at most $\frac{m}{m - 1}$. If the true $\sigma_b^2$ is $0$, then for $m = 6$ and $K = 5$ this has the chance $P(F_{5, 24} \le 1.2) = 0.661$.
:::

::: example ex:dlth-mixture (Is there a second component?)
Let the density be $(1 - \theta) f + \theta g$ with two different known densities $f$ and $g$ and $\theta \ge 0$. The score at $\theta = 0$ is $\frac gf - 1$. For $\theta < 0$ this may not be a density. But the proof uses only the expansion @eq:dlth-quadratic for $\theta \ge 0$, and this holds if $\int g^2/f < \infty$. So the limit is again @eq:dlth-half-mass. If $g$ has free parameters, then the data under $\theta = 0$ say nothing about them, and the limit law is of another kind; see the survey [@brazzalemameli2024].
:::

*Several signs.* By @eq:dlth-cones the limit depends on the shape of the parameter set near $\theta_0$. Let two parameters satisfy $\theta_1, \theta_2 \ge 0$, and let the hypothesis be $\theta_1 = \theta_2 = 0$ with $k = 2$. Then $I^{1/2} C$ is a sector with an angle $\alpha$, where $\cos \alpha = I_{12}/\sqrt{I_{11} I_{22}}$. By @exr:dlth-quarter the limit is a mixture of $\chi^2_0$ (the point $0$), $\chi^2_1$ and $\chi^2_2$ with the weights
$$ \frac{\pi - \alpha}{2 \pi} , \qquad \frac12 , \qquad \frac{\alpha}{2 \pi} . $$ {#eq:dlth-weights}
Here $\pi$ is the number $3.14\ldots$, not a vector of chances. A mixture of laws $\chi^2_j$ with such weights is a **chi-bar-squared distribution**.

::: check chk:dlth-boundary
1. The statistic has the value $3.1$. Compute the p-value with the right and with the wrong law.
2. For which $\alpha$ are the weights $\frac14, \frac12, \frac14$? What does this say about $I$?
3. Why does the test without the restriction $\theta_1 \ge 0$ not have this problem?
:::
