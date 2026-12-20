---
title: Principal components and the Eckart-Young-Mirsky theorem
---

@fig:eym-opening shows 1797 images of handwritten digits, each image a vector of 64 grey levels, drawn as points in the plane. Two numbers for each image place the zeros at the bottom, the fours at the right and the ones and sevens at the top.

::: figure fig:eym-opening {fig=c5-eym-opening width=0.9}
The 1797 digits of @sec:eym-opening on their first two principal scores $z_1$ and $z_2$, one colour and mark for each digit, with the numeral at the mean of its scores. The two components hold 14.89 and 13.62 percent of the variance, 28.51 percent together. The zeros have the mean scores $(2.0, -21.1)$ and the fours $(22.3, 0.6)$. On these two scores, 61.77 percent of the images lie nearest to the mean of their own class. On 13 scores the share is 89.26 percent, and on all 64 it is 90.48 percent.
:::

The two numbers are the first two principal scores of A1 Chapter 14. This chapter takes principal components from a tool of linear algebra to a method of data analysis. It computes them by the SVD of the centred data, asks how many to keep, and proves that they give the best approximation of low rank in every unitarily invariant norm. This last result is the Eckart-Young-Mirsky theorem, the milestone of the chapter.

The proof uses three steps. First, a unitarily invariant norm is a symmetric gauge function of the singular values. Next, a gauge function grows with the absolute values of its entries. Last, Weyl's inequality compares the singular values of $A - B$ with those of $A$. The chapter then asks how far the sample directions can lie from the true ones. It also places points when only a table of their distances is known, and it ends with the biplot, a probabilistic model and the failure of principal components under one outlier.

The programs are in `examples/C5/pca/`.

## Goals

After this chapter you can:

- compute the scores and loadings of a data matrix by the thin SVD of the centred data, and say why a program does not form the sample covariance;
- choose the number of components by the share of variance, the scree plot, Kaiser's rule and parallel analysis;
- state and prove the Eckart-Young-Mirsky theorem in every unitarily invariant norm, and the uniqueness of the best approximation in the Frobenius norm;
- bound the angle between sample and true principal subspaces by the eigenvalue gap;
- decide whether a matrix of distances comes from points, and place the points by classical scaling;
- draw and read a biplot, state the probabilistic model of principal components, and show the effect of one outlier.

## Prerequisites

From A1 you need the [[data-matrix|data matrix]], the [[centred-data|centred data]] and the [[sample-covariance|sample covariance]], the [[principal-direction|principal directions]] and [[principal-score|scores]] (@def:principal-direction, @def:principal-score), the [[explained-variance|explained variance]] (@def:explained-variance) and the three theorems of Chapter 14 (@thm:pca-variance, @thm:pca-svd, @thm:best-subspace). You also need the [[svd|SVD]], the norms from the singular values (@thm:norm-sigma), the theorem of Eckart and Young (@thm:eckart-young) and Weyl's inequality (@lem:weyl-singular). From A2 you need the theorem of Courant and Fischer (@thm:man-courant-fischer) and Weyl's theorem for symmetric matrices (@cor:man-weyl). From C3 you need the [[unitarily-invariant-norm|unitarily invariant norms]] (@def:cond-unitarily-invariant), the [[schatten-norm|Schatten]] and [[ky-fan-norm|Ky Fan norms]] (@def:cond-schatten), the [[truncated-svd|truncated SVD]] (@eq:svdc-ak), Mirsky's theorem (@thm:svdc-mirsky) and the theorem of Davis and Kahan (@thm:ept-davis-kahan). From P2 you need the [[multivariate-normal-distribution|multivariate normal distribution]], the [[maximum-likelihood-estimator|maximum likelihood estimator]] and the [[bootstrap|bootstrap]]. Chapter 1 of this volume gives the data sets, standardized data and the centring matrix $J$.
