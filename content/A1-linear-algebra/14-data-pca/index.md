---
title: Data and principal components
---

In the early 1930s the botanist Edgar Anderson measured 150 iris flowers of three species [@anderson1935]. For each flower he wrote down four lengths in centimetres: the length and the width of a sepal, and the length and the width of a petal. The result is a table with 150 rows and 4 columns, a $150 \times 4$ matrix. @fig:pca-opening plots two of its columns against each other. The cloud of points is long and thin, and it leans to one side.

::: figure fig:pca-opening {fig=a1-pca-opening width=0.8}
The 150 iris flowers of Anderson, with the petal length on the horizontal axis and the sepal length on the vertical axis, both in cm. The coloured arrow is the first principal direction and the black arrow the second, drawn from the mean point; each has the length of two standard deviations of the data along it. The ellipse is the set of points at two standard deviations from the mean.
:::

Two numbers describe the long axis of such a cloud: a direction and the spread of the points along it. A second direction, perpendicular to the first, describes the short axis. This chapter finds these directions for a cloud in any number of dimensions. They are the eigenvectors of a symmetric matrix built from the data, the covariance matrix, so the spectral theorem of Chapter 12 applies. They are also the right singular vectors of the data matrix itself, so the SVD of Chapter 13 computes them. The method is principal component analysis, or PCA.

PCA answers three questions about a table of numbers. Which combinations of the columns vary most? How many numbers for each row do you need to keep most of the information? Which line, plane or subspace lies nearest to the rows? The three questions have one answer, and the Eckart-Young theorem of Chapter 13 proves it. At the end of the chapter we apply PCA to all four columns of the iris table, in Go, and we look at the cases where PCA gives a wrong picture.

## Goals

After this chapter you can:

- write a data set as a matrix, centre it, and standardize it;
- compute the sample covariance matrix and explain why it is positive semidefinite;
- find the principal directions, the variances along them and the scores, by hand for two or three features;
- compute PCA from the SVD of the centred data, and say why this is better than an eigenvalue program applied to the covariance matrix;
- prove that the first $k$ principal directions span the subspace nearest to the data, and compare the best line with the regression line;
- run PCA in Go on the iris data, read the result, and recognize data where PCA misleads.

## Prerequisites

You need the [[transpose]], the [[trace]] and the [[rank-of-matrix|rank]], and from Chapter 10 the [[orthogonal-projection|orthogonal projection]] with its best approximation property. From Chapter 11 you need the [[regression-line|regression line]]. Chapter 12 gives the [[spectral-decomposition|spectral theorem]], [[positive-semidefinite|positive semidefinite]] matrices and the [[rayleigh-quotient|Rayleigh quotient]]. Chapter 13 gives the [[svd|singular value decomposition]] and the Eckart-Young theorem on [[frobenius-norm|the Frobenius norm]] of the error of a matrix of lower rank. The Go listings use the package of Chapter 13.
