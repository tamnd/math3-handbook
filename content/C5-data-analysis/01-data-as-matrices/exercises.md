---
title: Exercises
---

::: exercise exr:dmx-encode-three {level=1}
A column holds the colours red, green, blue, green, red, red. Write its one-hot encoding $E$. How many columns does a design matrix with an intercept and this variable need, and what is the rank of $[\mathbf{1} \ E]$?
:::

::: exercise exr:dmx-mahalanobis-2x2 {level=1}
Let $S = \begin{bmatrix} 4 & 2 \\ 2 & 3 \end{bmatrix}$, $x = (2, 1)$ and $y = (0, 0)$. Compute $d_M(x, y)$ and compare it with $\lVert x - y \rVert_2$. Why is the Mahalanobis distance smaller?
:::

::: exercise exr:dmx-rescaled-copy {level=1}
Let $u \in \mathbb{R}^n$ be a column with positive variance, and let $v = a u + b \mathbf{1}$ with $a \ne 0$. Show that the sample correlation of $u$ and $v$ is the sign of $a$.
:::

::: exercise exr:dmx-one-hot-rank {level=2}
Prove @prop:dmx-one-hot-rank again from the Gram matrix of $[\mathbf{1} \ E]$. Then let $E$ and $F$ be one-hot encodings of two variables with $k$ and $l$ levels, where all $kl$ pairs of levels occur. Show that $[\mathbf{1} \ E \ F]$ has rank $k + l - 1$.
:::

::: exercise exr:dmx-mahalanobis-invariance {level=2}
Prove @thm:dmx-mahalanobis-invariance a second way. Whiten $X$ and $Y$ by Cholesky factors $L_X$ and $L_Y$, and show that $Q = L_Y^{-1} A L_X$ is orthogonal.
:::

::: exercise exr:dmx-gram-distance {level=2}
Prove @thm:dmx-gram-distance from $d_{ij} = (e_i - e_j)^{\mathsf T} G (e_i - e_j)$, with the standard basis vectors $e_i$ of $\mathbb{R}^n$. Then show that $J \mathbf{1} = 0$ and deduce $-\frac12 J D J = J G J = X_c X_c^{\mathsf T}$.
:::

::: exercise exr:dmx-mean-imputation {level=2}
In @prop:dmx-mean-imputation, fill the $n - m$ holes with a constant $c$ instead of $\bar{x}_m$. Show that the sum of squared deviations of the filled column from its mean is $(m - 1) s_m^2 + \frac{m(n - m)}{n} (\bar{x}_m - c)^2$. Which $c$ gives the least variance?
:::

::: exercise exr:dmx-distance-concentration {level=3}
In @thm:dmx-distance-concentration let $n = n_d$ grow with $d$. Show that the conclusion holds when $n_d / d \to 0$. If $\xi$ is bounded, use Hoeffding's inequality to show that $\log(n_d)/d \to 0$ suffices.
:::

::: exercise exr:dmx-whitening {level=3}
Prove @prop:dmx-whitening. Show also that the PCA whitening $\Lambda^{-1/2} V^{\mathsf T}(x_i - \bar{x})$ differs from the Cholesky whitening by an orthogonal matrix.
:::

::: exercise exr:dmx-ball-volume {level=3}
Prove @prop:dmx-ball-volume. Show that $V_d = V_{d-2} \cdot 2\pi/d$ by integrating over the first two coordinates in polar form, and check the formula for $d = 1$ and $d = 2$. Deduce $V_d \to 0$ and $V_d/2^d \to 0$ from Stirling's formula.
:::

::: exercise exr:dmx-star {level=3}
Let the star have centre $c$ and leaves $a_1, a_2, a_3$, with path distances 1 from the centre to a leaf and 2 between leaves. Show that these distances satisfy the triangle inequality. Show that no points of a Euclidean space have them, using the case of equality in the triangle inequality.
:::

::: exercise exr:dmx-schoenberg {level=4 source=schoenberg1935}
Let $D$ be a dissimilarity matrix of size $n$. Prove Schoenberg's theorem: there are points $x_1, \ldots, x_n \in \mathbb{R}^k$ with $d_{ij} = \lVert x_i - x_j \rVert_2^2$ if and only if $-\frac12 J D J$ is positive semidefinite with rank at most $k$.
:::

::: exercise exr:dmx-rubin {level=4 source=rubin1976}
Let the law of the data have a parameter $\theta$ and the law of $R$ given the data have a separate parameter $\phi$. Show that under MAR the likelihood of $\theta$ from $X_{\mathrm{obs}}$ and $R$ is proportional to the likelihood from $X_{\mathrm{obs}}$ with $R$ ignored. Give an MNAR example where ignoring $R$ biases the estimate of a mean.
:::

::: exercise exr:dmx-compute-shares {level=2 compute=true}
Use `examples/C5/describe` to compute the shares of variance of the four penguin measurements for the raw data, for the standardized data and for the data with the mass in kilograms. Explain each first principal direction.
:::

::: exercise exr:dmx-lean {level=2 lean=true}
Prove in Lean, with Mathlib, that $X^{\mathsf T} X$ is positive semidefinite for every real matrix $X$. Use `Matrix.posSemidef_conjTranspose_mul_self`.
:::

::: lean exr:dmx-lean
:::

::: exercise exr:dmx-iris-correlation {level=1 compute=true}
Compute the sample correlation matrix of the four iris measurements. Which pair has the largest correlation? Compute it again within each species and compare.
:::

::: exercise exr:dmx-penguin-mahalanobis {level=2 compute=true}
For each penguin species, compute the Mahalanobis distance of each bird to its species mean, with the covariance of that species. Which bird of each species is farthest, and is it an error or a real bird?
:::

::: exercise exr:dmx-digits-ratio {level=2 compute=true}
@sec:dmx-dimension finds a median ratio of 4.12 between the largest and the smallest distance for the digit images. Take 1797 points with $d$ independent uniform coordinates on $[0, 1]$. Find the smallest $d$ for which the median ratio falls below 4.12, and explain what this $d$ tells us about the digits.
:::

## Talk about it

- A colleague standardizes every column before every analysis. When would you ask them to stop?
- Mean imputation is the default of many programs. What would you check before you accept it?
- The data cannot tell MAR from MNAR. How would you argue for one of them in a report?
