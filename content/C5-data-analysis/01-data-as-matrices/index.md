---
title: Data as matrices
---

Can the measurements of a bird tell its species? @fig:dmx-opening plots 342 penguins of three species by the length of the bill and the length of the flipper. Three groups appear, and two numbers per bird almost separate them. To use all four measurements, and to use them well, we must first turn the birds into a matrix and decide how to compare its rows.

::: figure fig:dmx-opening {fig=c5-dmx-opening width=0.85}
The 342 Palmer penguins with all four body measurements, in the plane of bill length and flipper length. Adelie birds (151, filled dots) have short bills, Chinstrap birds (68, hollow dots) long bills and short flippers, and Gentoo birds (123, crosses) long bills and long flippers.
:::

This chapter prepares a table of data for the methods of the book. A row is one item and a column is one variable. We recall the data matrix, centred data and the sample covariance from A1, and meet the nine data sets of the volume. Categorical variables become columns of indicators, and too many indicators make a design matrix rank deficient. Scaling changes the principal components, and the correlation matrix does not see it. Distances between rows come next: the Euclidean, the Manhattan and the Mahalanobis distance, and the matrix of squared distances, which the Gram matrix $X X^{\mathsf T}$ gives. Then we treat missing values, the strange geometry of many dimensions, and three ways to look at a table. The programs are in `examples/C5/dataset` and `examples/C5/describe`.

## Goals

After this chapter you can:

- load the nine data sets of the volume, and say what a row and a column of each mean;
- encode categorical variables by indicators, and prove when a design matrix with an intercept loses rank;
- standardize data, compute the sample correlation matrix, and say when scaling changes the principal components;
- compute Euclidean, Manhattan, cosine and Mahalanobis distances, whiten data, and get all squared distances from the Gram matrix;
- name the mechanisms of missing data, and compute the effect of mean imputation on the variance;
- prove that distances concentrate in high dimension, and read a scatterplot matrix, a parallel coordinate plot and a correlation heat map.

## Prerequisites

From A1 Chapter 14: the [[data-matrix|data matrix]], [[centred-data|centred data]] and the [[sample-covariance|sample covariance]] (@def:centred-data, @def:sample-covariance). Also from there: the theorem that $S$ is positive semidefinite (@thm:covariance-psd), and principal components (@thm:pca-variance). From P1: [[correlation]] and Chebyshev's inequality (@thm:chebyshev-inequality). From P2 Chapter 1: the [[median-absolute-deviation|median absolute deviation]] (@def:desc-mad) and the sample correlation $r$. From P2 Chapter 2: the [[covariance-matrix|covariance matrix]] of a random vector (@def:sdist-mvn). From P2 Chapter 10: the [[design-matrix|design matrix]] (@def:ols-design-matrix) and the trap of one indicator too many (@pit:ols-dummy-trap).
