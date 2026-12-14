---
title: Notes
---

## History

The singular value decomposition was found twice in two years. Eugenio Beltrami, an Italian geometer, published it in 1873 for square real matrices with distinct singular values, in a paper on bilinear forms written for students [@beltrami1873]. He asked how to choose orthogonal changes of variables in $\mathbf{x}$ and $\mathbf{y}$ that turn the form $\mathbf{y}^{\mathsf T}A\mathbf{x}$ into a sum $\sigma_1x_1y_1 + \dots + \sigma_nx_ny_n$, and he found the $\sigma_i^2$ as the roots of $\det(A^{\mathsf T}A - \lambda I)$, as we did. Camille Jordan reached the same result in 1874 by another route, close to the maximum of @prop:ellipse, and he also treated repeated values [@jordan1874]. Sylvester came back to the question in 1889, and Erhard Schmidt in 1907 extended it to integral equations, where it gives the best approximation of @thm:eckart-young [@schmidt1907]. Gilbert Stewart tells this early history [@stewart1993].

The name singular value comes from the theory of integral equations, and the decomposition stayed in pure mathematics for half a century. In 1936 Carl Eckart and Gale Young, working on psychological test data, proved again that the truncated sum is the best approximation of lower rank [@eckart1936]. The pseudoinverse has two parents: E. H. Moore described it in 1920 in a long paper that few people read, and Roger Penrose found it again in 1955 with his four equations [@penrose1955].

For computers the decomposition became useful only when it could be computed in a stable way. Magnus Hestenes proposed the one-sided Jacobi method of @alg:svd-jacobi in 1958 [@hestenes1958]. Gene Golub and William Kahan published the method through bidiagonal matrices in 1965 [@golub1965]. The program of Golub and Christian Reinsch of 1970 is the ancestor of the SVD routines of LAPACK and of most libraries. The randomized methods at the end of @sec:image-compression date from the 2000s [@halko2011].

## Where it goes

Chapter 14 applies the SVD to a table of data. When the columns of the table are centred, the right singular vectors are the principal components, and @thm:eckart-young says that they span the best subspace for the data. Volume C3 builds on the condition number and the SVD of this chapter: it studies the error of algorithms in floating point and the methods of LAPACK. In statistics, the pseudoinverse gives the least squares solution of shortest length, and the SVD is the standard way to fit a linear model whose columns are nearly dependent. In machine learning, low-rank approximation appears in recommender systems, where a large table of ratings is replaced by a product of two thin matrices, and in the compression of the weight matrices of neural networks.

The SVD also exists for linear maps between inner product spaces of finite dimension, with orthonormal bases in place of orthogonal matrices. For operators on spaces of infinite dimension it becomes the Schmidt decomposition of compact operators, a subject of functional analysis.

## Other books

[@strang2023, Chapter 7] puts the SVD at the center of linear algebra, with the picture of the four subspaces of @fig:svd-subspaces and many applications. [@trefethenbau1997, Lectures 4 and 5] gives a short and clear account of the SVD and its uses in numerical work, and Lecture 31 explains the method of Golub and Kahan. [@golubvanloan2013, Chapter 8] treats the algorithms in depth, including the Jacobi methods. [@higham2002, Chapter 7] analyzes the condition number of linear systems. [@hornjohnson2013, Chapter 7] proves the inequalities between singular values, among them @lem:weyl-singular and the interlacing of @exr:svd-interlacing.
