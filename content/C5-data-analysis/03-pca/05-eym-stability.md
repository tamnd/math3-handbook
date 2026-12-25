---
title: Stability of principal components
---

The 342 penguins are a sample of a larger population, and so are the 1797 digits. Another sample would give other loadings. This section asks how far the sample directions can lie from the directions of the population.

Let the rows $x_1, \dots, x_n$ be independent draws from a law on $\mathbb{R}^p$ with mean $\mu$ and covariance matrix $\Sigma$. In this section $\Sigma$ is the covariance matrix of the law of the rows, as in P2, and not a matrix of singular values. We assume that the law has finite fourth moments. The sample covariance $S$ estimates $\Sigma$, and $S \to \Sigma$ as $n \to \infty$ by the law of large numbers. So we treat $S$ as a perturbation of $\Sigma$:
$$ S = \Sigma + E , \qquad E = S - \Sigma . $$
Let $\lambda_j(\Sigma)$ and $\lambda_j(S)$ be the eigenvalues in decreasing order. Let $\Gamma_k$ hold the first $k$ orthonormal eigenvectors of $\Sigma$, the true principal directions, and $V_k$ the first $k$ loadings of the sample.

## Eigenvalues and subspaces

The eigenvalues are stable. By Weyl's theorem (@cor:man-weyl), $\lvert \lambda_j(S) - \lambda_j(\Sigma) \rvert \le \lVert E \rVert_2$ for each $j$. The directions are a different matter, as C3 showed. If $\lambda_1(\Sigma) = \lambda_2(\Sigma)$, every unit vector in the plane of $\gamma_1$ and $\gamma_2$ is a first direction. Then a small $E$ can turn $v_1$ anywhere in that plane. What a perturbation keeps is a subspace whose eigenvalues are separated from the rest.

C3 measures the distance between two subspaces of the same dimension by their [[canonical-angles|canonical angles]] $\theta_1, \dots, \theta_k$ (@def:ept-canonical-angles). The matrix $\sin \Theta$ is diagonal with the entries $\sin \theta_i$, and $\lVert \sin \Theta(\Gamma_k, V_k) \rVert_2 = \sin \theta_{\max}$ (@eq:ept-sin-theta). For $k = 1$ the angle is the angle between the lines of $\gamma_1$ and $v_1$, in $[0, \pi/2]$. Lines and not vectors are compared, since the sign of a loading is arbitrary.

::: theorem thm:eym-direction-stability (Stability of the principal subspace) {lean="none: Mathlib has the eigenvalues of a Hermitian matrix, but not the canonical angles between two subspaces or the Davis-Kahan bound"}
Let $\Sigma$ and $S$ be symmetric $p \times p$ matrices, $1 \le k < p$, and
$$ \delta = \lambda_k(S) - \lambda_{k+1}(\Sigma) > 0 . $$
Then
$$ \lVert \sin \Theta(\Gamma_k, V_k) \rVert_2 \le \frac{\lVert S - \Sigma \rVert_2}{\delta} . $$ {#eq:eym-stability}
If $g = \lambda_k(\Sigma) - \lambda_{k+1}(\Sigma) > 0$ and $\lVert S - \Sigma \rVert_2 \le g / 2$, then $\delta \ge g / 2$ and $\lVert \sin \Theta(\Gamma_k, V_k) \rVert_2 \le 2 \lVert S - \Sigma \rVert_2 / g$.
:::

::: proof
We apply the theorem of Davis and Kahan in the form of C3 (@thm:ept-davis-kahan) with $A = \Sigma$, $E = S - \Sigma$ and $A + E = S$. Take $\hat X = V_k$, so $S V_k = V_k \hat \Lambda_1$ with $\hat \Lambda_1 = \operatorname{diag}(\lambda_1(S), \dots, \lambda_k(S))$. Its entries lie in $[a, b]$ with $a = \lambda_k(S)$ and $b = \lambda_1(S)$. Split $\Sigma = [\Gamma_k, \Gamma'] \operatorname{diag}(\Lambda_1, \Lambda_2) [\Gamma_k, \Gamma']^{\mathsf T}$ with $\Lambda_2 = \operatorname{diag}(\lambda_{k+1}(\Sigma), \dots, \lambda_p(\Sigma))$. Every eigenvalue in $\Lambda_2$ is at most $\lambda_{k+1}(\Sigma) = a - \delta$, so it lies outside $(a - \delta, b + \delta)$. The theorem gives $\lVert \sin \Theta(\Gamma_k, V_k) \rVert_2 \le \lVert E V_k \rVert_2 / \delta \le \lVert E \rVert_2 / \delta$.

The second claim uses Weyl's theorem, and @exr:eym-direction-stability asks for it.
:::

The bound @eq:eym-stability has the sample eigenvalue $\lambda_k(S)$ in its gap $\delta$. The second form has the true gap $g$. With these fourth moments, the central limit theorem of P2 makes the entries of $S - \Sigma$ of order $1 / \sqrt n$. Then the angle is of order $1 / (g \sqrt n)$: it falls slowly with the size of the sample and fast with the gap. For a cluster of close eigenvalues the single directions are unstable, but the subspace of the whole cluster is stable when the cluster is separated from the rest.

## Simulated samples

@fig:eym-stability shows the effect of the gap on simulated data. Each panel draws 200 samples of size $n = 50$ from a normal law on $\mathbb{R}^2$ with mean 0 (seed 20260302). On the left $\Sigma = \operatorname{diag}(4, 1)$, with the gap $g = 3$, and on the right $\Sigma = \operatorname{diag}(1.2, 1)$, with $g = 0.2$. The true first direction is $e_1$ in both.

::: figure fig:eym-stability {fig=c5-eym-stability width=0.95}
The first principal directions of 200 simulated samples of size $n = 50$ from a normal law with mean 0 and covariance $\operatorname{diag}(4, 1)$ (left) and $\operatorname{diag}(1.2, 1)$ (right), each drawn as a segment through the origin (seed 20260302). The true first direction is the horizontal axis. The median angle to it is 3.8 degrees on the left and 28.3 degrees on the right, and the largest angles are 14.6 and 89.8 degrees.
:::

With the large gap every sample direction lies within 15 degrees of $e_1$. With the small gap the directions wander over the whole half circle, with the median angle 28.3 degrees and the largest 89.8 degrees. The program checks @eq:eym-stability for each sample with $\delta > 0$: all 200 samples on the left and 194 on the right. On the right the bound is often larger than 1 and says nothing, which is the honest answer when the gap is small.

## The bootstrap of the penguins

For real data $\Sigma$ is unknown, and the bootstrap of P2 [@efron1979] estimates the spread of the directions instead. Draw 342 birds with replacement from the 342 penguins, standardize the resample again, and compute its first loading. Then record the angle between its line and the line of $v_1$. With 1000 resamples (seed 20260303) the median angle is 1.8 degrees and the 95th percentile is 4.3 degrees.

So the first loading $v_1 = (0.455, -0.400, 0.576, 0.548)$ of the penguins is well determined. This agrees with @thm:eym-direction-stability: the gap $\lambda_1 - \lambda_2 = 2.754 - 0.773$ is large against the sampling error of a correlation matrix of 342 birds. For the digits the gaps between neighbours such as $\lambda_9 = 40.31$ and $\lambda_{10} = 37.01$ are small. The single loadings past the first few are fragile, and only the spans of several of them can be trusted.

::: check chk:eym-stability
1. Why do we measure the angle between the lines of two loadings and not between the vectors?
2. Let $g = 1$ and $\lVert S - \Sigma \rVert_2 = 0.1$. What bound does @thm:eym-direction-stability give for $\sin \theta_{\max}$?
3. If $\lambda_1(\Sigma) = \lambda_2(\Sigma) > \lambda_3(\Sigma)$, which object computed from $S$ is stable?
:::
