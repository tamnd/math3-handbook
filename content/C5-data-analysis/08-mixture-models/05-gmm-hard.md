---
title: Soft and hard clusters
---

This section proves the remark of Chapter 7 that Lloyd's algorithm is a limit of EM, and compares soft and hard clusters on the penguins.

## Lloyd's algorithm as a limit

Fix $\sigma > 0$ and take the mixture with the equal weights $\pi_j = 1/k$ and the covariances $\Sigma_j = \sigma^2 I$, so that only the means are free. The normal densities then share their constant, and @eq:gmm-responsibility becomes
$$ \gamma_{ij} = \frac{\exp\big( -\lVert x_i - \mu_j \rVert^2 / (2\sigma^2) \big)}{\sum_{l=1}^{k} \exp\big( -\lVert x_i - \mu_l \rVert^2 / (2\sigma^2) \big)} . $$ {#eq:gmm-spherical}
The M step for the means is the middle part of @eq:gmm-m-step. Write $E_\sigma(M)$ for the means after one step of EM from the means $M = (\mu_1, \dots, \mu_k)$. Write $L(M)$ for the means after one round of Lloyd's algorithm (@def:kmc-lloyd): assign each point to its nearest centre in $M$, and move each centre to the mean of its cluster.

::: theorem thm:gmm-hard-limit (Lloyd's algorithm is the limit of EM)
1. Let $x_i$ have a unique nearest centre $\mu_c$ in $M$. Then $\gamma_{ij} \to [j = c]$ as $\sigma \to 0$.
2. Let $M^0$ be a start, and let $M^{t+1} = L(M^t)$ be the run of Lloyd's algorithm. Assume that for $t < T$, each point has a unique nearest centre in $M^t$ and no cluster is empty. Let $M_\sigma^0 = M^0$ and $M_\sigma^{t+1} = E_\sigma(M_\sigma^t)$. Then $M_\sigma^t \to M^t$ as $\sigma \to 0$, for each $t \le T$.
:::

::: proof
Write $d_{il} = \lVert x_i - \mu_l \rVert^2$. Divide the numerator and the denominator of @eq:gmm-spherical by $\exp(-d_{ic}/(2\sigma^2))$:
$$ \gamma_{ij} = \frac{\exp\big( -(d_{ij} - d_{ic}) / (2\sigma^2) \big)}{1 + \sum_{l \ne c} \exp\big( -(d_{il} - d_{ic}) / (2\sigma^2) \big)} . $$
For $l \ne c$ the difference $d_{il} - d_{ic}$ is positive, so its term tends to 0. This gives part 1.

For part 2 we prove a little more: if $M_\sigma \to M$ as $\sigma \to 0$, and the points have unique nearest centres in $M$ and no empty clusters, then $E_\sigma(M_\sigma) \to L(M)$. Let $\delta > 0$ be the least gap $d_{il} - d_{ic}$ over all $i$ and all $l \ne c$, computed for $M$. The gaps are continuous in the centres, so for $\sigma$ small they are at least $\delta / 2$ for $M_\sigma$, with the same nearest centres. Each term with $l \ne c$ is then at most $\exp(-\delta / (4\sigma^2))$, so the responsibilities for $M_\sigma$ tend to the indicators of the clusters $C_j$ of $M$. So $N_j \to \lvert C_j \rvert > 0$, and $\sum_i \gamma_{ij} x_i \to \sum_{i \in C_j} x_i$. The quotient tends to the mean of $C_j$, which is the $j$th centre of $L(M)$. Part 2 follows by induction on $t$.
:::

The assumptions matter. With a tie and $M$ fixed, the limit of part 1 splits the point between the nearest centres. In part 2 a tie can make the limit differ from Lloyd's algorithm with its tie-break. @fig:gmm-hard shows the limit on simulated data, from the same start for all $\sigma$.

::: figure fig:gmm-hard {fig=c5-gmm-hard width=0.95}
Simulated data: 60 points from $\mathcal{N}((0, 0), I)$ and 60 from $\mathcal{N}((3, 0), I)$, seed 20261222. EM with $\pi_j = \frac12$ and $\Sigma_j = \sigma^2 I$ from the first two points as means, for $\sigma = 2$, $0.5$ and $0.1$. Each run stops when no hard label changes, and each point is shaded by its responsibility. For $\sigma = 2$ all 120 points have responsibilities between 0.1 and 0.9, for $\sigma = 0.5$ there are 7 such points, and for $\sigma = 0.1$ there are none.
:::

For $\sigma = 2$ every point is shared, and the means are pulled together, to $(1.60, 0.22)$ and $(1.03, 0.18)$. Lloyd's algorithm ends at $(2.87, 0.30)$ and $(-0.35, 0.09)$. For $\sigma = 0.1$ the final clusters are those of Lloyd's algorithm from the same start, which stops after 6 steps.

So k-means is EM for round components of equal size and weight, with the responsibilities rounded to 0 or 1. The full Gaussian mixture drops the first two assumptions.

## Soft clusters of the penguins

We fit $k = 3$ full Gaussian components to the four [[standardized-data|standardized]] measurements of the 342 penguins, the best of 20 runs. The table compares the hard clusters with the species.

| cluster | weight | Adelie | Chinstrap | Gentoo |
| --- | --- | --- | --- | --- |
| 1 | 0.4457 | 149 | 3 | 0 |
| 2 | 0.1946 | 2 | 65 | 0 |
| 3 | 0.3596 | 0 | 0 | 123 |

The mixture misplaces 5 birds (@fig:gmm-penguins), and its adjusted Rand index with the species is 0.960 (@def:kmc-ari). k-means on the same data misplaces 29 birds, with the index 0.793. Within a species the bill length and the flipper length grow together, so the clusters are tilted ellipsoids, and k-means cuts them with flat walls.

::: figure fig:gmm-penguins {fig=c5-gmm-penguins width=0.95}
The 342 penguins by bill length and bill depth in mm, with the clusters of the Gaussian mixture with $k = 3$ fitted to the four standardized measurements. Each bird has the mark of the species that its cluster matches, as in Chapter 7. A ring marks the 5 birds whose cluster does not match their species, and a square marks the 8 birds whose largest responsibility is below 0.9. The dashed ellipses are the fitted laws for the two bill measurements, in mm, at Mahalanobis distance 2.
:::

The responsibilities also measure doubt: the 8 uncertain birds of @fig:gmm-penguins all lie between the Adelie and the Chinstrap clusters. A biologist would check these birds first.

::: check chk:gmm-hard
1. In @eq:gmm-spherical with $k = 2$, a point is at squared distance 1 from $\mu_1$ and 3 from $\mu_2$. What is $\gamma_{i1}$ for $\sigma = 1$?
2. Which assumption of @thm:gmm-hard-limit fails when a point is at the same distance from two centres?
3. Why can k-means not give a measure of doubt for a single bird?
:::
