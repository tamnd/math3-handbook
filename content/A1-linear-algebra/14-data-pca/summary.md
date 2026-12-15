---
title: Summary
---

- A data set with $N$ samples and $d$ features is an $N \times d$ matrix $X$. Centring takes the mean $\mathbf{m}$ from each row and gives $X_c = X - \mathbf{1}\mathbf{m}^{\mathsf T}$, whose columns add up to 0 (@def:centred-data).
- The sample covariance matrix $S = X_c^{\mathsf T}X_c/(N - 1)$ holds the variances on its diagonal and the covariances off it. It is symmetric and positive semidefinite, and its trace is the total variance (@thm:covariance-psd).
- The variance of the data along a unit vector $\mathbf{w}$ is $\mathbf{w}^{\mathsf T}S\mathbf{w}$. Its maximum is the largest eigenvalue of $S$, at the first principal direction; each next direction gives the largest variance perpendicular to the ones before (@thm:pca-variance).
- The scores $Z = X_cW$ are the coordinates of the centred points along the principal directions. Scores on different directions are uncorrelated, and their variances are the eigenvalues of $S$.
- If $X_c = U\Sigma W^{\mathsf T}$, the principal directions are the columns of $W$, the variances are $\sigma_k^2/(N - 1)$, and the scores are $U\Sigma$ (@thm:pca-svd). Good programs compute PCA from this SVD and never form $S$.
- The span of the first $k$ principal directions is the subspace of dimension $k$ nearest to the centred data in the sum of squared distances, with the sum $(N - 1)(\lambda_{k+1} + \dots + \lambda_d)$ (@thm:best-subspace). The best flat passes through the mean.
- The best line of PCA measures perpendicular distances, the regression line vertical ones. The slope of PCA lies between the slopes of the two regression lines.
- PCA depends on the units, it gives no answer when the variances are equal, it finds flat structure only, and one far point can turn its directions.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $X_c$ | the centred data matrix, the data with the mean taken from each row | @sec:data-matrix |
| $S$ | the sample covariance matrix of a data matrix | @sec:covariance |
