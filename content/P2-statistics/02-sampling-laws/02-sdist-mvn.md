---
title: The multivariate normal law
---

A sample $X_1, \ldots, X_n$ is a random vector $\mathbf{X}$ in $\mathbb{R}^n$. To study $\overline{X}$ and $S^2$ together, we need the joint law of the whole vector and of the vectors that linear maps make from it. For normal samples there is one family of laws that contains all of these: the multivariate normal laws. P1 met the case of two variables (@def:bivariate-normal). This section builds the general case from independent standard normal variables, in the way that P1 built the normal law $\mathcal{N}(\mu, \sigma^2)$ as $\mu + \sigma Z$.

## Mean vectors and covariance matrices

Vectors are columns, written in bold, and $\mathbf{a}^{\mathsf T}$ is the transpose. Let $\mathbf{X} = (X_1, \ldots, X_p)^{\mathsf T}$ be a random vector whose components have finite variances. Its mean is the vector $\mathbb{E}[\mathbf{X}]$ with the components $\mathbb{E}[X_i]$. Its **covariance matrix** is the $p \times p$ matrix
$$ \operatorname{Cov}(\mathbf{X}) = \mathbb{E}\big[(\mathbf{X} - \mathbb{E}\mathbf{X})(\mathbf{X} - \mathbb{E}\mathbf{X})^{\mathsf T}\big] , $$
whose entry $(i, j)$ is $\operatorname{Cov}(X_i, X_j)$ (@def:covariance). The diagonal holds the variances. The matrix is symmetric, since $\operatorname{Cov}(X_i, X_j) = \operatorname{Cov}(X_j, X_i)$.

Let $B$ be a $q \times p$ matrix and $\mathbf{c}$ a vector in $\mathbb{R}^q$. The mean is linear, so $\mathbb{E}[B\mathbf{X} + \mathbf{c}] = B \, \mathbb{E}[\mathbf{X}] + \mathbf{c}$. The vector $B\mathbf{X} + \mathbf{c}$ minus its mean is $B(\mathbf{X} - \mathbb{E}\mathbf{X})$, so
$$ \operatorname{Cov}(B\mathbf{X} + \mathbf{c}) = \mathbb{E}\big[B(\mathbf{X} - \mathbb{E}\mathbf{X})(\mathbf{X} - \mathbb{E}\mathbf{X})^{\mathsf T} B^{\mathsf T}\big] = B \operatorname{Cov}(\mathbf{X}) \, B^{\mathsf T} . $$ {#eq:sdist-cov-rule}
With $B = \mathbf{a}^{\mathsf T}$, a single row, the rule gives $\operatorname{Var}(\mathbf{a}^{\mathsf T}\mathbf{X}) = \mathbf{a}^{\mathsf T} \operatorname{Cov}(\mathbf{X}) \, \mathbf{a}$. A variance is never negative, so a covariance matrix is positive semidefinite (@def:positive-semidefinite), as the sample covariance matrix of A1 is (@thm:covariance-psd). It is singular when some combination $\mathbf{a}^{\mathsf T}\mathbf{X}$ has the variance 0, that is, when $\mathbf{X}$ lies in a hyperplane with the probability 1.

## The definition

A standard normal vector in $\mathbb{R}^k$ is a vector $\mathbf{Z} = (Z_1, \ldots, Z_k)^{\mathsf T}$ of independent standard normal variables. Its mean is $\mathbf{0}$ and its covariance matrix is the identity $I_k$.

::: definition def:sdist-mvn (Multivariate normal law)
A random vector $\mathbf{X}$ in $\mathbb{R}^p$ has a **multivariate normal distribution** if $\mathbf{X} = \boldsymbol{\mu} + A\mathbf{Z}$ for a vector $\boldsymbol{\mu}$ in $\mathbb{R}^p$, a $p \times k$ matrix $A$ and a standard normal vector $\mathbf{Z}$ in $\mathbb{R}^k$. With $\Sigma = AA^{\mathsf T}$, we write $\mathbf{X} \sim \mathcal{N}_p(\boldsymbol{\mu}, \Sigma)$.
:::

By @eq:sdist-cov-rule, $\boldsymbol{\mu}$ is the mean of $\mathbf{X}$ and $\Sigma = A I_k A^{\mathsf T}$ is its covariance matrix. Two questions come at once. Many matrices $A$ give one $\Sigma$: does the law depend on the choice? And which matrices $\Sigma$ occur? The moment generating function answers the first. For a random vector, it is $M_{\mathbf{X}}(\mathbf{t}) = \mathbb{E}[e^{\mathbf{t}^{\mathsf T}\mathbf{X}}]$ for $\mathbf{t}$ in $\mathbb{R}^p$. Put $\mathbf{s} = A^{\mathsf T}\mathbf{t}$, so that $\mathbf{t}^{\mathsf T} A \mathbf{Z} = \mathbf{s}^{\mathsf T}\mathbf{Z} = \sum_j s_j Z_j$. The $Z_j$ are independent, and $\mathbb{E}[e^{sZ_j}] = e^{s^2/2}$ (@prop:mgf-normal), so
$$ M_{\mathbf{X}}(\mathbf{t}) = e^{\mathbf{t}^{\mathsf T}\boldsymbol{\mu}} \prod_{j=1}^k e^{s_j^2 / 2} = \exp\Big(\mathbf{t}^{\mathsf T}\boldsymbol{\mu} + \frac12 \mathbf{t}^{\mathsf T}\Sigma\mathbf{t}\Big) , $$ {#eq:sdist-mvn-mgf}
because $\sum_j s_j^2 = \mathbf{s}^{\mathsf T}\mathbf{s} = \mathbf{t}^{\mathsf T}AA^{\mathsf T}\mathbf{t}$. The mgf depends on $\boldsymbol{\mu}$ and $\Sigma$ only. The uniqueness theorem (@thm:mgf-uniqueness) holds for random vectors: two vectors whose mgfs are finite and equal near $\mathbf{0}$ have the same law. We use it without proof; the proof goes through characteristic functions in $\mathbb{R}^p$ [@billingsley1995]. So the law $\mathcal{N}_p(\boldsymbol{\mu}, \Sigma)$ is well defined.

For the second question, every positive semidefinite $\Sigma$ occurs. The spectral theorem (@thm:spectral-real) writes $\Sigma = Q\Lambda Q^{\mathsf T}$ with $Q$ orthogonal and $\Lambda$ diagonal with entries $\lambda_i \ge 0$. The matrix $A = Q\Lambda^{1/2}$, with the entries $\sqrt{\lambda_i}$ on the diagonal of $\Lambda^{1/2}$, has $AA^{\mathsf T} = \Sigma$. When $\Sigma$ is positive definite, the Cholesky factor (@thm:cholesky) is another choice, and it is the one that programs use to simulate normal vectors.

## Affine maps

::: theorem thm:sdist-mvn-affine (Affine images of normal vectors)
Let $\mathbf{X} \sim \mathcal{N}_p(\boldsymbol{\mu}, \Sigma)$, let $B$ be a $q \times p$ matrix and let $\mathbf{c}$ be a vector in $\mathbb{R}^q$. Then
$$ B\mathbf{X} + \mathbf{c} \sim \mathcal{N}_q(B\boldsymbol{\mu} + \mathbf{c}, \, B\Sigma B^{\mathsf T}) . $$
In particular, each component $X_i$ is $\mathcal{N}(\mu_i, \Sigma_{ii})$, and each combination $\mathbf{a}^{\mathsf T}\mathbf{X}$ is $\mathcal{N}(\mathbf{a}^{\mathsf T}\boldsymbol{\mu}, \mathbf{a}^{\mathsf T}\Sigma\mathbf{a})$.
:::

::: proof
Write $\mathbf{X} = \boldsymbol{\mu} + A\mathbf{Z}$ with $AA^{\mathsf T} = \Sigma$. Then $B\mathbf{X} + \mathbf{c} = (B\boldsymbol{\mu} + \mathbf{c}) + (BA)\mathbf{Z}$, which has the form of @def:sdist-mvn with the matrix $BA$. Its covariance matrix is $BA(BA)^{\mathsf T} = BAA^{\mathsf T}B^{\mathsf T} = B\Sigma B^{\mathsf T}$. For the special cases, take for $B$ the row $\mathbf{e}_i^{\mathsf T}$ or the row $\mathbf{a}^{\mathsf T}$, with $\mathbf{c} = \mathbf{0}$.
:::

The theorem says that the family is closed under affine maps, and that the parameters move by the rules of @eq:sdist-cov-rule. For $p = 1$ it is the rule that $a X + b$ is normal (@thm:normal-affine). @fig:sdist-affine shows the map at work on a cloud of points.

::: figure fig:sdist-affine {fig=p2-sdist-affine width=1}
Left: 1500 draws of a standard normal vector $\mathbf{Z}$ in the plane, with the circle $\lVert \mathbf{z} \rVert = 2$. Right: the image $\boldsymbol{\mu} + A\mathbf{Z}$ of the same points, with $\boldsymbol{\mu} = (1, 2)^{\mathsf T}$ and the rows $(1.5, 0)$ and $(0.9, 0.6)$ of $A$, and the image of the circle. The covariance matrix is $\Sigma = AA^{\mathsf T}$ with the rows $(2.25, 1.35)$ and $(1.35, 1.17)$. The sample covariance matrix of the 1500 image points is within 0.12 of $\Sigma$ in each entry.
:::

::: example ex:sdist-two-tests (Which test is higher?)
The scores of a student on two tests are $(X_1, X_2) \sim \mathcal{N}_2(\boldsymbol{\mu}, \Sigma)$ with $\boldsymbol{\mu} = (60, 65)^{\mathsf T}$, the standard deviations 10 and 12, and the correlation 0.6. So $\Sigma$ has the rows $(100, 72)$ and $(72, 144)$. What is the probability that Minh, a student taken at random, scores higher on the second test? The difference is $X_2 - X_1 = \mathbf{a}^{\mathsf T}\mathbf{X}$ with $\mathbf{a} = (-1, 1)^{\mathsf T}$. By @thm:sdist-mvn-affine it is normal with the mean $65 - 60 = 5$ and the variance
$$ \mathbf{a}^{\mathsf T}\Sigma\mathbf{a} = 100 - 2 \cdot 72 + 144 = 100 . $$
So $\mathbb{P}(X_2 > X_1) = \mathbb{P}(\mathcal{N}(5, 100) > 0) = \Phi(0.5) \approx 0.691$. The correlation helps: with independent tests the variance would be 244, and the probability $\Phi(5/\sqrt{244}) \approx 0.626$.
:::

## The density

When $\Sigma$ is singular, $\mathbf{X}$ lives on a proper affine subspace of $\mathbb{R}^p$, and it has no density. When $\Sigma$ is positive definite, it has one.

::: proposition prop:sdist-mvn-density (The density of a normal vector)
Let $\mathbf{X} \sim \mathcal{N}_p(\boldsymbol{\mu}, \Sigma)$ with $\Sigma$ positive definite. Then $\mathbf{X}$ has the density
$$ f(\mathbf{x}) = \frac{1}{(2\pi)^{p/2} \sqrt{\det \Sigma}} \exp\Big(-\frac12 (\mathbf{x} - \boldsymbol{\mu})^{\mathsf T}\Sigma^{-1}(\mathbf{x} - \boldsymbol{\mu})\Big) , \qquad \mathbf{x} \in \mathbb{R}^p . $$ {#eq:sdist-mvn-density}
:::

::: proof
Since the law depends only on $\boldsymbol{\mu}$ and $\Sigma$, we may take $\mathbf{X} = \boldsymbol{\mu} + A\mathbf{Z}$ with a square invertible $A$, for example the Cholesky factor, so that $k = p$. The vector $\mathbf{Z}$ has the density $\prod_j \frac{1}{\sqrt{2\pi}} e^{-z_j^2/2} = (2\pi)^{-p/2} e^{-\mathbf{z}^{\mathsf T}\mathbf{z}/2}$, a product because the $Z_j$ are independent. The map $\mathbf{z} \mapsto \boldsymbol{\mu} + A\mathbf{z}$ is a bijection of $\mathbb{R}^p$ with the inverse $\mathbf{x} \mapsto A^{-1}(\mathbf{x} - \boldsymbol{\mu})$, whose Jacobian matrix is $A^{-1}$. By the change of variables (@thm:change-of-variables), in the form of @thm:jd-change-of-variables for $p$ variables, $\mathbf{X}$ has the density
$$ f(\mathbf{x}) = (2\pi)^{-p/2} \exp\Big(-\frac12 \lVert A^{-1}(\mathbf{x} - \boldsymbol{\mu}) \rVert^2\Big) \, |\det A^{-1}| . $$
Now $\lVert A^{-1}\mathbf{y} \rVert^2 = \mathbf{y}^{\mathsf T}(A^{-1})^{\mathsf T}A^{-1}\mathbf{y} = \mathbf{y}^{\mathsf T}(AA^{\mathsf T})^{-1}\mathbf{y} = \mathbf{y}^{\mathsf T}\Sigma^{-1}\mathbf{y}$, and $\det \Sigma = (\det A)^2$, so $|\det A^{-1}| = (\det \Sigma)^{-1/2}$.
:::

For $p = 2$, @eq:sdist-mvn-density is the bivariate normal density of P1 (@def:bivariate-normal). The density is constant on the sets where the quadratic form $(\mathbf{x} - \boldsymbol{\mu})^{\mathsf T}\Sigma^{-1}(\mathbf{x} - \boldsymbol{\mu})$ is constant. With $\Sigma = Q\Lambda Q^{\mathsf T}$, these sets are ellipsoids centred at $\boldsymbol{\mu}$ whose axes point along the eigenvectors of $\Sigma$, with half-lengths proportional to $\sqrt{\lambda_i}$. @fig:sdist-mvn-contours draws them in the plane.

::: figure fig:sdist-mvn-contours {fig=p2-sdist-mvn-contours width=1}
Contours of three normal densities in the plane, each at the levels where $(\mathbf{x} - \boldsymbol{\mu})^{\mathsf T}\Sigma^{-1}(\mathbf{x} - \boldsymbol{\mu}) = 1, 4, 9$. The segments are the axes of the ellipses: the eigenvectors of $\Sigma$ scaled by $\sqrt{\lambda_i}$. Left: $\Sigma = I$, circles. Middle: $\Sigma$ diagonal with the entries 2 and 0.5. Right: $\Sigma$ with the variances 1 and the correlation 0.8, with the eigenvalues 1.8 and 0.2 and the axes along the diagonals.
:::

## Uncorrelated components are independent

For any random variables, independence implies zero covariance, and the converse fails. For the components of a normal vector the converse holds.

::: theorem thm:sdist-mvn-independence (Uncorrelated blocks of a normal vector are independent)
Let $\mathbf{X} \sim \mathcal{N}_p(\boldsymbol{\mu}, \Sigma)$, and split $\mathbf{X}$ into two blocks $\mathbf{X}_1$ in $\mathbb{R}^{p_1}$ and $\mathbf{X}_2$ in $\mathbb{R}^{p_2}$, with $\Sigma$ split in the same way into the blocks $\Sigma_{11}$, $\Sigma_{12}$, $\Sigma_{21}$ and $\Sigma_{22}$. Then $\mathbf{X}_1$ and $\mathbf{X}_2$ are independent if and only if $\Sigma_{12} = 0$, that is, if each component of $\mathbf{X}_1$ is uncorrelated with each component of $\mathbf{X}_2$. The same holds for more than two blocks.
:::

::: proof
If the blocks are independent, the covariance of a component of one block with a component of the other is 0 (@thm:expectation-product-independent). Conversely, let $\Sigma_{12} = 0$; then $\Sigma_{21} = \Sigma_{12}^{\mathsf T} = 0$. Split $\mathbf{t}$ into $\mathbf{t}_1$ and $\mathbf{t}_2$. The quadratic form in @eq:sdist-mvn-mgf has no cross terms: $\mathbf{t}^{\mathsf T}\Sigma\mathbf{t} = \mathbf{t}_1^{\mathsf T}\Sigma_{11}\mathbf{t}_1 + \mathbf{t}_2^{\mathsf T}\Sigma_{22}\mathbf{t}_2$. So
$$ M_{\mathbf{X}}(\mathbf{t}) = \exp\Big(\mathbf{t}_1^{\mathsf T}\boldsymbol{\mu}_1 + \frac12 \mathbf{t}_1^{\mathsf T}\Sigma_{11}\mathbf{t}_1\Big) \exp\Big(\mathbf{t}_2^{\mathsf T}\boldsymbol{\mu}_2 + \frac12 \mathbf{t}_2^{\mathsf T}\Sigma_{22}\mathbf{t}_2\Big) . $$
By @thm:sdist-mvn-affine, $\mathbf{X}_1 \sim \mathcal{N}_{p_1}(\boldsymbol{\mu}_1, \Sigma_{11})$ and $\mathbf{X}_2 \sim \mathcal{N}_{p_2}(\boldsymbol{\mu}_2, \Sigma_{22})$. Let $\mathbf{Y}_1$ and $\mathbf{Y}_2$ be independent vectors with these two laws. The mgf of the pair $(\mathbf{Y}_1, \mathbf{Y}_2)$ is the product of their mgfs, which is the right side above. By the uniqueness theorem, $\mathbf{X}$ has the law of $(\mathbf{Y}_1, \mathbf{Y}_2)$, so its two blocks are independent. For more blocks, the same argument factors the mgf into one factor for each block.
:::

With blocks of size 1: the components of a normal vector with a diagonal $\Sigma$ are independent. P1 proved this for two components from the density (@thm:jd-bivariate-normal-independence). The theorem needs the joint law to be normal, as the next pitfall shows.

::: pitfall pit:sdist-normal-margins (Normal components are not a normal vector)
Let $Z$ be standard normal and let $\varepsilon = \pm 1$ with the probabilities $\frac12$, independent of $Z$. Put $W = \varepsilon Z$. Then $W$ is standard normal, and $\operatorname{Cov}(Z, W) = \mathbb{E}[\varepsilon] \, \mathbb{E}[Z^2] = 0$. But $Z$ and $W$ are not independent, since $|W| = |Z|$. The vector $(Z, W)$ is not normal: the combination $Z + W$ is 0 with the probability $\frac12$, so it is not a normal variable, against @thm:sdist-mvn-affine. Each component being normal is not enough: P1 made the same point in @pit:jd-normal-marginals. In a sample, the joint normality comes from the independence of normal $X_i$.
:::

::: check chk:sdist-mvn
1. Let $\mathbf{X} \sim \mathcal{N}_3(\mathbf{0}, I_3)$. Give the law of $X_1 + X_2 + X_3$ and the law of the pair $(X_1 + X_2, X_1 - X_2)$. Are the two components of the pair independent?
2. Can the matrix with the rows $(1, 2)$ and $(2, 1)$ be the covariance matrix of a random vector?
3. Let $\mathbf{X} \sim \mathcal{N}_2(\mathbf{0}, \Sigma)$ with the variances 4 and 9 and the covariance 3. Find the number $b$ for which $X_2 - bX_1$ is independent of $X_1$.
:::
