---
title: Summary
---

- The loadings are the right singular vectors of the centred data $X_c = U \Sigma V^{\mathsf T}$, the scores are $X_c V_k = U_k \Sigma_k$, and $\lambda_j = \sigma_j^2 / (n - 1)$ (@def:eym-scores, @eq:eym-s-from-svd).
- The reconstruction from $k$ components is the truncated SVD, with the squared error $(n - 1) \sum_{j > k} \lambda_j$ (@prop:eym-reconstruction-error).
- A program computes the SVD of $X_c$ and never forms $S$, which would square the ratio $\sigma_1 / \sigma_j$ (@alg:eym-pca). With more variables than rows it can use the Gram matrix $X_c X_c^{\mathsf T}$ (@prop:eym-gram-trick).
- The number of components comes from the share of variance, the scree plot (@def:eym-scree), Kaiser's rule or parallel analysis (@alg:eym-parallel). For the digits the share of 80 percent gives 13, Kaiser's rule 14 and parallel analysis 9, and the scree plot has no clear elbow.
- A unitarily invariant norm is a symmetric gauge function of the singular values (@def:eym-symmetric-gauge, @prop:eym-ui-gauge), and a gauge function is monotone in the absolute values (@prop:eym-gauge-monotone).
- The Eckart-Young-Mirsky theorem: in every unitarily invariant norm the truncated SVD $A_k$ is a best approximation of rank $k$. Its error is the norm of the tail of the singular values (@thm:eym-mirsky-approximation, @cor:eym-ky-fan, @cor:eym-nuclear). In the Frobenius norm it is the only one when $\sigma_k > \sigma_{k+1}$ (@thm:eym-frobenius-unique).
- The sample principal subspace is within $\lVert S - \Sigma \rVert_2 / \delta$ of the true one, in the sine of the largest canonical angle (@thm:eym-direction-stability).
- A matrix of squared distances comes from points exactly when its double centring is positive semidefinite (@def:eym-double-centring, @thm:eym-torgerson). Classical scaling keeps the top eigenvectors of $B$, is optimal in the Frobenius norm, and gives the principal scores when the distances come from points (@def:eym-classical-mds, @thm:eym-mds-optimal, @alg:eym-mds).
- The biplot draws scores and loadings in one plane. Probabilistic principal components have the SVD as maximum likelihood estimate (@def:eym-ppca, @thm:eym-ppca). One outlier can turn the components far.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $V_k$ | the $p$ by $k$ matrix of the first $k$ loadings | @sec:eym-svd |
| $A_k$ | the truncated SVD of rank $k$ of a matrix $A$ | @sec:eym-svd |
| $\Phi(x)$ | a symmetric gauge function, a norm on $\mathbb{R}^\nu$ that is invariant under permutations and changes of sign | @sec:eym-milestone |
| $\lVert A \rVert_*$ | the nuclear norm of a matrix, the sum of its singular values | @sec:eym-milestone |
| $B$ | the double centred matrix $-JDJ/2$ of a matrix $D$ of squared distances | @sec:eym-mds |
