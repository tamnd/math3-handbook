---
title: Beyond the bound
---

The bound @eq:cgm-bound sees only the ends of the spectrum. CG sees all of it, through @eq:cgm-minmax. Other polynomials in @eq:cgm-minmax give better bounds when the eigenvalues are not spread evenly over $[\lambda_1, \lambda_n]$.

## Outliers

A large outlier costs at most one step. C1 (@exr:itm-cg-cluster) met this count; here we prove it.

::: theorem thm:cgm-outlier (One large outlier) {lean="none: the bound needs the optimality of CG over polynomials in the A-norm, and the CG iteration is not modelled in Lean"}
Let the eigenvalues of $A$ be $\lambda_n$ and others in $[a, b]$, with $0 < a < b < \lambda_n$. Then for $k \ge 1$
$$ \frac{\lVert e_k \rVert_A}{\lVert e_0 \rVert_A} \le \frac{1}{T_{k - 1}\bigl( (b + a)/(b - a) \bigr)} \le 2 \sigma_{b/a}^{k - 1} , $$
where $\sigma_{b/a}$ is $\sigma$ of @eq:cgm-sigma for $\kappa = b/a$.
:::

::: proof
Take $q(x) = (1 - x/\lambda_n) \, p^{*}_{k - 1}(x)$ with $p^{*}_{k - 1}$ of @eq:cgm-pstar for $[a, b]$. Then $q \in \mathcal{P}_k^0$ and $q(\lambda_n) = 0$. For $a \le x \le b$, $0 < 1 - x/\lambda_n < 1$, so $\lvert q(x) \rvert \le 1/T_{k - 1}(\gamma)$. Apply @eq:cgm-minmax and @eq:cgm-minmax-value.
:::

So one large outlier costs at most one step, however large it is. A small outlier is different. With $q(x) = (1 - x/\lambda_1) p^{*}_{k - 1}(x)$ and the other eigenvalues in $[a, b]$, the factor $\lvert 1 - x/\lambda_1 \rvert$ is as large as $(b - \lambda_1)/\lambda_1$ on $[a, b]$. The bound is multiplied by this factor.

@fig:cgm-outliers shows both. To 100 eigenvalues evenly spaced in $[1, 10]$, CG needs 29 steps for $10^{-8}$. Replacing the largest by 1000 leaves 29 steps, and the curve stays under the bound of @thm:cgm-outlier. Replacing the smallest by 0.01 gives the factor $999$, which costs the bound about 11 steps, and CG takes 35 steps.

::: figure fig:cgm-outliers {fig=c3-cgm-outliers width=0.85}
CG with full reorthogonalization on four diagonal matrices of order 100. The eigenvalues are evenly spaced in $[1, 10]$, the same with the largest replaced by 1000 or the smallest by 0.01, or in four clusters of width 2 percent about 1, 2, 5 and 10. The steps to $10^{-8}$ are 29, 29, 35 and 16. The dashed line is @eq:cgm-bound for $\kappa = 10$.
:::

## Clusters

::: proposition prop:cgm-cluster (Clustered eigenvalues) {lean="none: the bound needs the optimality of CG over polynomials in the A-norm, and the CG iteration is not modelled in Lean"}
Let each eigenvalue of $A$ satisfy $\lvert \lambda - c_i \rvert \le \delta c_i$ for one of the centres $c_1, \dots, c_m > 0$, with $0 < \delta < 1$. Let $C$ be the largest value of $\prod_{j \ne i} \lvert 1 - \lambda / c_j \rvert$ over the eigenvalues $\lambda$ near $c_i$ and all $i$. Then $\lVert e_m \rVert_A \le C \delta \lVert e_0 \rVert_A$.
:::

::: proof
Take $q(\lambda) = \prod_{i = 1}^{m} (1 - \lambda / c_i) \in \mathcal{P}_m^0$. At an eigenvalue near $c_i$ the factor $i$ is at most $\delta$ in size, and the others give at most $C$. Apply @eq:cgm-minmax.
:::

Each tight cluster acts almost like one eigenvalue, so $m$ clusters cost about $m$ steps per reduction by the factor $C\delta$. In @fig:cgm-outliers the four clusters need 16 steps, while a single interval of about the same $\kappa$ needs 29.

## Superlinear convergence

The model problem of @fig:cgm-opening has no outliers, yet CG speeds up. The reason is @eq:cgm-ritz-poly. The extreme Ritz values converge first (@thm:arn-kaniel-paige, applied to $-A$ at the lower end). Once a Ritz value $\theta$ is close to $\lambda_1$, the factor $1 - \lambda/\theta$ of $p_k$ nearly removes $\lambda_1$ from @eq:cgm-weighted. From then on CG behaves as if the smallest eigenvalue were $\lambda_2$.

A. van der Sluis and H. A. van der Vorst made this precise [@vandersluisvandervorst1986]. Their result, stated in words, begins at a step $k$ at which the smallest Ritz value is close to $\lambda_1$. From there the error decreases at least about as fast as the error of CG for a matrix without $\lambda_1$, started from $e_k$. The factor between the two tends to 1 as the Ritz value tends to $\lambda_1$. The same holds for several eigenvalues at either end. So the rate improves as the effective condition number $\lambda_n / \lambda_{j + 1}$ drops, step by step.

@fig:cgm-superlinear shows this. The matrix has the eigenvalues 1, 2 and 4, and 397 more in $[10, 1000]$, so $\kappa = 1000$. Up to step 50 the error falls at about the rate $\sigma = 0.9387$ for $\kappa = 1000$. At step 68 the three smallest Ritz values are within 1 percent of 1, 2 and 4. From step 70 to 110 the error falls faster than the rate $0.8182$ for $\kappa = 100$, which belongs to $[10, 1000]$. CG reaches $10^{-10}$ at step 133, while the bound needs 375 steps.

::: figure fig:cgm-superlinear {fig=c3-cgm-superlinear width=0.85}
CG on a diagonal matrix with the eigenvalues 1, 2, 4 and 397 points in $[10, 1000]$. The mark at $k = 68$ is the step where the three smallest Ritz values are within 1 percent of 1, 2 and 4. The dashed lines have the slopes of $\sigma$ for $\kappa = 1000$ and for $\kappa = 100$.
:::

::: check chk:cgm-superlinear
1. Why does a large outlier cost one step and not more?
2. Find the factor of a small outlier $\lambda_1 = 0.1$ when the other eigenvalues lie in $[1, 10]$.
3. Why do the smallest eigenvalues, and not the largest, decide the speed-up of the model problem?
:::
