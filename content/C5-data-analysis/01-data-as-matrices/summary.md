---
title: Summary
---

- A data matrix $X \in \mathbb{R}^{n \times p}$ has one item in each row and one variable in each column. The 342 complete penguins give a $342 \times 4$ matrix.
- A categorical variable enters $X$ by one-hot encoding. With an intercept, a full set of $k$ indicators has rank $k$ and not $k + 1$ (@prop:dmx-one-hot-rank).
- Standardized data $Z = X_c D_s^{-1}$ has the correlation matrix $R = D_s^{-1} S D_s^{-1}$ as its covariance, and $R$ does not change with the units (@prop:dmx-correlation-scaling). Principal components do change: the raw penguin mass takes 99.99 percent of the variance, the standardized first component 68.84 percent.
- The Mahalanobis distance uses $S^{-1}$ and is invariant under invertible affine maps (@thm:dmx-mahalanobis-invariance). Whitening by the Cholesky factor of $S$ turns it into the Euclidean distance (@prop:dmx-whitening).
- The squared distances follow from the Gram matrix, $D = g \mathbf{1}^{\mathsf T} + \mathbf{1} g^{\mathsf T} - 2G$ (@thm:dmx-gram-distance). Some dissimilarity matrices, as the path lengths of a star, come from no points.
- Values can be missing completely at random, at random or not at random (@def:dmx-missing-mechanisms). Mean imputation shrinks the variance by the factor $(m - 1)/(n - 1)$ (@prop:dmx-mean-imputation).
- The ball fills a vanishing fraction of the cube (@prop:dmx-ball-volume), and for independent coordinates all distances from a point become nearly equal as $d$ grows (@thm:dmx-distance-concentration). Real data such as the digits concentrate far less.
- Scatterplot matrices, parallel coordinates and heat maps of $R$ show more than two columns, and each plot is a projection that can hide structure.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\bar{x}$ | the mean of the rows | @sec:dmx-opening |
| $X_c$ | the centred data $X - \mathbf{1} \bar{x}^{\mathsf T}$ | @sec:dmx-opening |
| $S$ | the sample covariance matrix | @sec:dmx-opening |
| $E$ | a one-hot encoding | @sec:dmx-variables |
| $D_s$ | the diagonal matrix of the standard deviations | @sec:dmx-scaling |
| $Z$ | the standardized data | @sec:dmx-scaling |
| $R$ | the sample correlation matrix | @sec:dmx-scaling |
| $d_M(x, y)$ | the Mahalanobis distance | @sec:dmx-distances |
| $G$ | the Gram matrix $X X^{\mathsf T}$ | @sec:dmx-distances |
| $D$ | the matrix of squared distances | @sec:dmx-distances |
| $J$ | the centring matrix $I - \frac1n \mathbf{1} \mathbf{1}^{\mathsf T}$ | @sec:dmx-distances |
| $V_d$ | the volume of the unit ball in $\mathbb{R}^d$ | @sec:dmx-dimension |
