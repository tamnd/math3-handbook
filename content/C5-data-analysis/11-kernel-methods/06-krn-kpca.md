---
title: Kernel principal components
---

Chapter 3 found the principal components of centred data from the Gram matrix $X_c X_c^{\mathsf T}$ (@prop:eym-gram-trick). The kernel trick gives principal components in a feature space, with no labels.

## Centring in the feature space

Let $\varphi$ be a feature map of the kernel $k$ into an inner product space, for instance $\varphi(x) = k(\cdot, x)$ into $\mathcal{H}_k$. Let $\bar\varphi = \frac1n \sum_i \varphi(x_i)$ be the mean feature and $\tilde\varphi_i = \varphi(x_i) - \bar\varphi$ the centred features. Let $J = I - \frac1n \mathbf{1} \mathbf{1}^{\mathsf T}$, the centring matrix of Chapter 1.

::: definition def:krn-kpca (Kernel principal components)
Let $K$ be the Gram matrix of $x_1, \dots, x_n$, and let $K_c = J K J$. Let $K_c = \sum_j \mu_j u_j u_j^{\mathsf T}$ with $\mu_1 \ge \mu_2 \ge \dots \ge 0$ and orthonormal $u_j$. **Kernel principal component analysis** gives point $i$ the score $t_{ij} = \sqrt{\mu_j} \, u_{ij}$ on component $j$, for each $j$ with $\mu_j > 0$.
:::

::: lean def:krn-kpca
:::

::: proposition prop:krn-centring (Principal components in the feature space)
1. $(K_c)_{il} = \langle \tilde\varphi_i, \tilde\varphi_l \rangle$, so $K_c$ is positive semidefinite.
2. For $\mu_j > 0$ let $v_j = \mu_j^{-1/2} \sum_i u_{ij} \tilde\varphi_i$. The $v_j$ are orthonormal, $\sum_i \langle \tilde\varphi_i, v_j \rangle \tilde\varphi_i = \mu_j v_j$, and $\langle \tilde\varphi_i, v_j \rangle = t_{ij}$.
:::

::: proof
For part 1, expand $\langle \varphi(x_i) - \bar\varphi, \varphi(x_l) - \bar\varphi \rangle$. It is $K_{il} - r_i - r_l + r$, with the row means $r_i = \frac1n \sum_s K_{is}$ and their mean $r$, and this is the entry $(J K J)_{il}$. A Gram matrix of vectors is positive semidefinite by part 1 of @prop:krn-closure.

For part 2, let $T c = \sum_i c_i \tilde\varphi_i$ for $c \in \mathbb{R}^n$, and let $T^{\mathsf T} v$ be the vector with the entries $\langle \tilde\varphi_i, v \rangle$. Part 1 says $T^{\mathsf T} T = K_c$, and $v_j = \mu_j^{-1/2} T u_j$. Then $\langle v_j, v_l \rangle = (\mu_j \mu_l)^{-1/2} u_j^{\mathsf T} K_c u_l$, which is 1 if $j = l$ and 0 otherwise. Next, $T^{\mathsf T} v_j = \mu_j^{-1/2} K_c u_j = \sqrt{\mu_j} \, u_j$, which is the vector of scores. Finally $\sum_i \langle \tilde\varphi_i, v_j \rangle \tilde\varphi_i = T T^{\mathsf T} v_j = \sqrt{\mu_j} \, T u_j = \mu_j v_j$.
:::

::: lean prop:krn-centring
:::

So $v_j$ is an eigenvector of the map $v \mapsto \sum_i \langle \tilde\varphi_i, v \rangle \tilde\varphi_i$, which is $n$ times the covariance of the centred features, with eigenvalue $\mu_j$. This is principal component analysis in the feature space, as in @alg:eym-pca, computed without the features. The sum of the variances is $\operatorname{tr} K_c / n$, and component $j$ explains the share $\mu_j / \operatorname{tr} K_c$. A new point $x$ gets the score $\langle \varphi(x) - \bar\varphi, v_j \rangle$, a combination of the numbers $k(x, x_i)$.

::: algorithm alg:krn-kpca (Kernel principal components)
Input: the Gram matrix $K$, the number $q$ of components.
1. $r_i \leftarrow \frac1n \sum_l K_{il}$, $\; r \leftarrow \frac1n \sum_i r_i$, $\; (K_c)_{il} \leftarrow K_{il} - r_i - r_l + r$
2. $(\mu_j, u_j) \leftarrow$ the $q$ largest eigenpairs of $K_c$, each $u_j$ with its entry of largest size positive
3. return $\mu_1, \dots, \mu_q$ and the scores $t_{ij} = \sqrt{\mu_j} \, u_{ij}$
:::

The function `KPCA` of the package `kernel` follows the algorithm with the Jacobi eigensolver of Chapter 1.

## The rings unfolded

@fig:krn-kpca applies the algorithm to the 300 points of the rings without their labels. With the Gaussian kernel of width 1, the largest eigenvalues are $\mu_1 = 41.64$, $\mu_2 = 34.55$ and $\mu_3 = 28.66$, and the first component explains 16.7 percent of $\operatorname{tr} K_c$. The first score lies in $[0.036, 0.588]$ on the inner ring and in $[-0.441, -0.279]$ on the outer ring. So the sign of one score separates the rings, which ordinary principal components cannot do: they are a rotation of the plane. With width 3 the kernel sees the rings at a coarser scale, and the first two scores draw them again as two circles.

::: figure fig:krn-kpca {fig=c5-krn-kpca width=0.95}
The 300 points of the simulated rings on their first two kernel principal components, with the inner ring filled and the outer ring hollow. The labels were not used. (a) Gaussian kernel of width 1: the first component is positive on the whole inner ring and negative on the whole outer ring, which forms a thin loop. (b) Width 3: the outer ring forms a large circle and the inner ring a small circle inside it.
:::

A combination of features need not be the feature of any point. Finding a point $z$ with $\varphi(z)$ near it is the preimage problem, which arises when kernel principal components remove noise.

::: check chk:krn-kpca
1. Show that $K_c \mathbf{1} = 0$. What does this say about the mean of the scores of each component?
2. For the linear kernel, how do the kernel principal components compare with those of Chapter 3?
3. The first two eigenvalues for width 1 are 41.64 and 34.55. What share of $\operatorname{tr} K_c$ do they explain together, if the first explains 16.7 percent?
:::
