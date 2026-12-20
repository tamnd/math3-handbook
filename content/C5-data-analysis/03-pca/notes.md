---
title: Notes
---

## History

K. Pearson fitted lines and planes of closest fit to points in 1901 [@pearson1901], and H. Hotelling derived principal components from the covariance matrix in 1933 [@hotelling1933]. C. Eckart and G. Young proved the best approximation of lower rank in the Frobenius norm in 1936 [@eckart1936]. J. von Neumann characterized the unitarily invariant norms by symmetric gauge functions in 1937 [@vonneumann1937]. K. Fan found the maximum form of the sums of eigenvalues [@fan1951], and L. Mirsky extended the theorem of Eckart and Young to all unitarily invariant norms in 1960 [@mirsky1960].

The rules for the number of components came from psychology. H. Kaiser proposed his rule in 1960 [@kaiser1960], J. Horn proposed parallel analysis in 1965 [@horn1965], and R. Cattell named the scree plot in 1966 [@cattell1966]. C. Davis and W. Kahan proved the sin theta theorem in 1970 [@davis1970], and B. Efron introduced the bootstrap in 1979 [@efron1979].

I. Schoenberg characterized the Euclidean distance matrices in 1935 [@schoenberg1935], and G. Young and A. Householder gave the test with the double centred matrix in 1938 [@younghouseholder1938]. W. Torgerson made it a method of psychology in 1952 [@torgerson1952]. J. Gower showed in 1966 that it gives the principal components when the distances come from points, and he named it principal coordinate analysis [@gower1966]. K. Gabriel introduced the biplot in 1971 [@gabriel1971]. M. Tipping and C. Bishop gave the probabilistic model in 1999 [@tipping1999]. I. Jolliffe's book is the standard account of the whole subject [@jolliffe2002].

## Where it goes

Chapter 4 of this volume uses the principal directions to read ridge regression as shrinkage along them. Chapter 12 completes a matrix of low rank from a few of its entries, with the nuclear norm of @cor:eym-nuclear as the convex stand-in for the rank. It also splits a data matrix into a part of low rank and a sparse part of gross errors. C4, Chapter 12, studies the benign nonconvex problems of @sec:eym-choose in general. The volume C12 Mathematics of Machine Learning takes principal components further, for example with kernels, and C30 Topological Data Analysis meets classical scaling again.

## Other books

I. Jolliffe [@jolliffe2002] covers principal components in depth, with many applied examples, and I. Jolliffe and J. Cadima [@jolliffe2016] give a short modern review. T. Hastie, R. Tibshirani and J. Friedman [@hastie2009, Chapter 14] treat principal components, multidimensional scaling and independent component analysis together. R. Horn and C. Johnson [@hornjohnson2013] prove von Neumann's theorem on unitarily invariant norms. G. Stewart [@stewart1993] tells the early history of the SVD and of the approximation theorem of Schmidt, Eckart and Young.
