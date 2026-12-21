---
title: Notes
---

## History

J. von Neumann proved the trace inequality in 1937, in a paper on the unitarily invariant norms of matrices, which include the nuclear norm [@vonneumann1937]. M. Fazel proved in her thesis of 2002 that the nuclear norm is the convex envelope of the rank on the spectral unit ball, and used it as a heuristic for problems of least rank [@fazel2002]. N. Srebro, J. Rennie and T. Jaakkola penalized the factors of a matrix of ratings by the trace norm in 2004, in the variational form of @thm:mcp-variational [@srebro2005].

E. Candès and B. Recht proved in 2009 that nuclear norm minimization completes an incoherent matrix from few random entries [@candes2009]. E. Candès and T. Tao improved the count of samples and showed that it is close to the least possible [@candes2010]. B. Recht gave the short proof behind @thm:mcp-recovery in 2011 [@recht2011]. J.-F. Cai, E. Candès and Z. Shen introduced singular value thresholding as an algorithm for completion [@caicandesshen2010], and R. Mazumder, T. Hastie and R. Tibshirani introduced soft-impute with its path of penalties [@mazumder2010].

The Netflix prize of 2006 to 2009 asked for a better completion of a matrix of about 100 million ratings. The winners used factor models fitted by alternating least squares and by gradient steps, which Y. Koren, R. Bell and C. Volinsky describe [@koren2009]. E. Candès, X. Li, Y. Ma and J. Wright proved the recovery of a low rank part and a sparse part in 2011 [@candes2011]. R. Ge, J. Lee and T. Ma showed in 2016 that a factored problem of completion has no spurious local minima [@ge2016].

## Where it goes

The volume C12 Mathematics of Machine Learning studies factor models of ratings and asks why gradient descent on the factors finds solutions of small nuclear norm with no penalty. The volume C26 Randomized Numerical Linear Algebra computes the large SVDs of soft-impute by sketches. The volume C4 Optimization supplies the proximal operators and the alternating direction method that this chapter uses.

## Other books

M. Wainwright [@wainwright2019] treats the estimation of matrices of low rank by the nuclear norm, with bounds on the error under noise and under random samples. R. Vershynin [@vershynin2018] proves a bound for matrix completion from the concentration of random matrices. T. Hastie, R. Tibshirani and J. Friedman [@hastie2009] place the singular value decomposition and its uses among the other methods of statistical learning.
