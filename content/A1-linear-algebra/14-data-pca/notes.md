---
title: Notes
---

## History

Karl Pearson posed the problem of @sec:best-subspace in 1901, in a paper on the lines and planes of closest fit to points in space [@pearson1901]. He wanted a line that treats all the coordinates alike, in contrast to the regression lines of his time. He found it through the axes of the ellipsoid built from the second moments of the points. Thirty years later Harold Hotelling, who worked on the scores of school tests, asked for the combinations of many variables that carry most of their variance [@hotelling1933]. He named them principal components, worked with the correlation matrix, and gave an iterative method to compute them, close to the power method of @sec:power-method. The two problems, the nearest subspace and the largest variance, have one answer, as @eq:pca-distance shows.

In 1936, in the first volume of the journal Psychometrika, Carl Eckart and Gale Young proved that the truncated SVD is the best approximation of lower rank [@eckart1936]. Their aim was the same as Hotelling's: to explain a table of test scores by a few factors. In the same year Fisher published the iris measurements of Edgar Anderson [@anderson1935] in a paper on discriminant analysis [@fisher1936]. He did not use principal components there; he used the species labels to find the best separating combination. The table became one of the most used data sets in statistics and in machine learning, and the small errors that crept into its electronic copies are recorded in [@bezdek1999].

PCA spread with the computer. Since the 1970s the SVD of the centred data, computed in a stable way, has been the standard route. In 1991 Matthew Turk and Alex Pentland applied PCA to pictures of faces, with one feature for each pixel, and used the first scores to recognize people [@turk1991]. Their principal directions, drawn as pictures, are the eigenfaces of @exr:pca-eigenfaces.

## Where it goes

The statistics of PCA belong to the volumes on probability and statistics. There the data are a sample from a random vector, $S$ estimates its covariance matrix, and the question becomes how far the computed directions are from the true ones. The factor $1/(N - 1)$ of @def:sample-covariance gets its reason there.

The volume on numerical linear algebra treats the SVD of large data matrices. It gives the method of Golub and Kahan, methods for sparse matrices, and the randomized methods of Chapter 13 that compute only the first $k$ directions. Many methods of machine learning start from PCA, or change one of its parts. Kernel PCA replaces the dot products of the samples by another function, and so finds some of the curved structure of @fig:pca-fails. Principal component pursuit splits the data into a matrix of low rank and a few large errors, against the outliers of the same figure. Factor analysis, a relative from psychology, adds a separate error to each feature.

## Other books

The standard monograph is Jolliffe [@jolliffe2002]. Its first chapters give the properties of the principal components, and later chapters treat the choice of $k$, outliers and many applications. Jolliffe and Cadima wrote a short survey that is free to read [@jolliffe2016]. Strang presents PCA and the SVD together, with the linear algebra of data science around them [@strang2019].
