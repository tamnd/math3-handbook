---
title: Beyond principal components
---

This section shows three uses and limits of the method. The biplot draws rows and variables in one picture. The probabilistic model turns principal components into a statistical model with a likelihood. One outlier shows how far a single bad row can move the components.

## The biplot

Let $Z$ be the standardized penguins of Chapter 1 of this volume, a $342 \times 4$ matrix with columns of mean 0 and variance 1. Let $Z = U \Sigma V^{\mathsf T}$ be its thin SVD, with $\lambda_j = \sigma_j^2 / 341$. By @thm:eym-mirsky-approximation the best approximation of rank 2 is $U_2 \Sigma_2 V_2^{\mathsf T}$, and we split it into two factors:
$$ Z \approx G H^{\mathsf T} , \qquad G = \sqrt{n - 1} \, U_2 , \qquad H = V_2 \Lambda_2^{1/2} , $$ {#eq:eym-biplot}
with $\Lambda_2 = \operatorname{diag}(\lambda_1, \lambda_2)$. Row $i$ of $G$ is $g_i = (z_{i1} / \sqrt{\lambda_1}, z_{i2} / \sqrt{\lambda_2})$, the two scores scaled to variance 1. Row $j$ of $H$ is $h_j = (\sqrt{\lambda_1} v_{j1}, \sqrt{\lambda_2} v_{j2})$, the scaled loadings.

A **biplot** draws the $n$ points $g_i$ and the $p$ arrows $h_j$ in one plane. K. Gabriel introduced it in 1971 [@gabriel1971]. The inner product $g_i^{\mathsf T} h_j$ approximates the standardized value $z_{ij}$ of variable $j$ for row $i$. By @eq:eym-reconstruction-error the squared error of the whole picture is
$$ \lVert Z - G H^{\mathsf T} \rVert_F^2 = (n - 1)(\lambda_3 + \lambda_4) = 161.54 , $$
which is 11.84 percent of $\lVert Z \rVert_F^2 = 341 \cdot 4$.

Since $Z^{\mathsf T} Z / (n - 1)$ is the correlation matrix $R$, we have $H H^{\mathsf T} \approx R$. Each $h_j$ has length at most 1, and $h_j$ holds the correlations of variable $j$ with the two scores. In @fig:eym-penguins the arrows of flipper length and body mass almost coincide. Their inner product 0.870 is close to the correlation 0.871. For the bills the picture is worse: the inner product is $-0.134$ against the correlation $-0.235$, because much of their variation lies in the dropped components.

::: figure fig:eym-penguins {fig=c5-eym-penguins width=0.85}
The biplot of the 342 standardized penguins: each bird at $g_i$, with one mark for each species, and each variable as an arrow $h_j$. The loadings are $v_1 = (0.455, -0.400, 0.576, 0.548)$ and $v_2 = (0.597, 0.798, 0.002, 0.084)$ for bill length, bill depth, flipper length and body mass. The arrows are $(0.755, 0.525)$, $(-0.664, 0.701)$, $(0.956, 0.002)$ and $(0.910, 0.074)$. The two components hold 88.16 percent of the variance.
:::

The first axis is size: flipper, mass and bill length point right, and the large Gentoo birds sit there. The second axis is the bill. Bill length and depth both point up, and the Chinstrap birds, with long bills of large depth, sit at the top. So the second component, which Kaiser's rule and parallel analysis drop, separates a species. A rule for $k$ answers one question, and a biplot may answer another.

## Probabilistic principal components

Principal components are defined by geometry and not by a model. M. Tipping and C. Bishop gave a model whose maximum likelihood estimate is the SVD [@tipping1999].

::: definition def:eym-ppca (Probabilistic principal components)
Let $1 \le q < p$. The model of **probabilistic principal component analysis** with $q$ factors says that a row is
$$ x = \mu + W y + \varepsilon , $$ {#eq:eym-ppca}
with $\mu \in \mathbb{R}^p$, $W \in \mathbb{R}^{p \times q}$, $y \sim N(0, I_q)$ and $\varepsilon \sim N(0, \sigma^2 I_p)$ independent, and $\sigma^2 > 0$.
:::

::: lean def:eym-ppca
:::

The name is often shortened to probabilistic PCA. Under the model $x$ has the [[multivariate-normal-distribution|multivariate normal distribution]] $N(\mu, C)$ with $C = W W^{\mathsf T} + \sigma^2 I_p$. Here $C$ is the covariance matrix of the law of the rows, as in P2. The vector $y$ holds $q$ hidden factors, and the noise $\varepsilon$ has the same variance in every direction. Replacing $W$ by $W R$ for an orthogonal $R$ does not change $C$, so only the column space of $W$ can be estimated.

::: theorem thm:eym-ppca (Tipping and Bishop) {lean="none: Mathlib has no maximum likelihood theory for the normal model with the covariance W W^T + sigma^2 I"}
Let $x_1, \dots, x_n$ be independent draws from the model @eq:eym-ppca. Let $S_n = X_c^{\mathsf T} X_c / n$ have the eigenvalues $\lambda_1 \ge \dots \ge \lambda_p$ and orthonormal eigenvectors $v_1, \dots, v_p$, with $\lambda_q > \lambda_{q+1}$ and $\lambda_{q+1} + \dots + \lambda_p > 0$, so that $\hat \sigma^2 > 0$ below. Then a [[maximum-likelihood-estimator|maximum likelihood estimate]] of $(\mu, W, \sigma^2)$ is
$$ \hat \mu = \bar x , \qquad \hat \sigma^2 = \frac{\lambda_{q+1} + \dots + \lambda_p}{p - q} , \qquad \hat W = V_q \bigl( \Lambda_q - \hat \sigma^2 I_q \bigr)^{1/2} R , $$ {#eq:eym-ppca-mle}
with $\Lambda_q = \operatorname{diag}(\lambda_1, \dots, \lambda_q)$ and any orthogonal $R \in \mathbb{R}^{q \times q}$. Every maximum likelihood estimate has this form.
:::

We state the theorem without proof, and @exr:eym-ppca derives it. The estimate uses the divisor $n$ of maximum likelihood, so its eigenvalues are $(n - 1)/n$ times those of $S$. The noise variance $\hat \sigma^2$ is the mean of the variance in the dropped directions. The column $j$ of $\hat W$ is the loading $v_j$ scaled by the variance $\lambda_j - \hat \sigma^2$ above the noise. For the standardized penguins with $q = 2$, $\hat \sigma^2 = 0.2362$.

The model brings the tools of statistics. Two values of $q$ can be compared by their likelihoods. Missing entries can be handled by the EM algorithm, since the model gives the law of the missing part given the rest. As $\sigma^2 \to 0$ the mean of $y$ given $x$ tends to the first $q$ scores, each divided by $\sqrt{\lambda_j}$.

## One outlier

@thm:eym-mirsky-approximation measures the error by a sum of squares, or by another norm of the singular values. A point far from the others has a large squared distance, so it pulls the components toward itself. @fig:eym-outlier shows this on simulated data.

::: figure fig:eym-outlier {fig=c5-eym-outlier width=0.75}
Fifty simulated points from a normal law with the standard deviations 2 and 0.6 along the directions at 30 and 120 degrees (grey, seed 20260304), and one added point at $(2, -12)$ (accent). The first principal direction of the 50 points is at 32.8 degrees (solid line). With the outlier it turns to 55.6 degrees (dashed line), by 22.8 degrees.
:::

One point in 51 turns the first direction by 22.8 degrees. The second variance grows from 0.28 to 2.31, so the outlier also invents a second dimension. A single row can move the components as far as it likes, so the breakdown point of the method is $1/n$, which tends to 0.

Two families of methods address this. The first is robust principal component analysis. It replaces $S$ by an estimate of the covariance that outliers move little, or it splits the data matrix into a part of low rank and a sparse part of gross errors. The split uses the nuclear norm of @cor:eym-nuclear as a convex stand-in for the rank, and Chapter 12 of this volume states it. The second, independent component analysis, asks for more than uncorrelated scores. It seeks directions in which the scores are independent and far from normal, and it often starts from the whitened principal scores.

The volume C12 Mathematics of Machine Learning takes these ideas further, for example with kernels in place of the inner products of @prop:eym-gram-trick. The volume C30 Topological Data Analysis meets classical scaling again when it draws data whose shape matters more than its coordinates.

::: check chk:eym-beyond
1. In a biplot of standardized data, why is the length of each arrow $h_j$ at most 1?
2. Under the model @eq:eym-ppca with $p = 5$ and $q = 2$, the eigenvalues of $S_n$ are 6, 3, 1, 1 and 1. Find $\hat \sigma^2$ and the squared lengths of the columns of $\hat W$.
3. Why does one outlier move the components more than one row with a small error?
:::
