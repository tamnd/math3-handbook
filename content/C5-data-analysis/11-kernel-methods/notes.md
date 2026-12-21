---
title: Notes
---

## History

J. Mercer studied kernels of integral equations in 1909 and proved the expansion of @thm:krn-mercer [@mercer1909]. I. Schur proved the product theorem in 1911 [@schur1911], and S. Bochner described the shift invariant kernels as Fourier transforms of measures in 1932 [@bochner1932]. E. H. Moore developed positive definite kernels on general sets in the 1910s, as Aronszajn reports [@aronszajn1950]. N. Aronszajn collected the theory of reproducing kernels in 1950, with the construction of @thm:krn-moore-aronszajn and rules such as @exr:krn-aronszajn [@aronszajn1950].

G. Kimeldorf and G. Wahba proved in 1971 that smoothing splines and other penalized fits in an RKHS are finite sums of kernel functions [@kimeldorf1971]. B. Schölkopf, R. Herbrich and A. Smola proved the general representer theorem of @thm:krn-representer in 2001 [@scholkopf2001].

B. Boser, I. Guyon and V. Vapnik combined the maximal margin classifier with kernels in 1992 [@boser1992], and C. Cortes and V. Vapnik added the soft margin in 1995 [@cortes1995]. J. Platt introduced sequential minimal optimization in 1998 [@platt1998]. In the same year B. Schölkopf, A. Smola and K.-R. Müller proposed kernel principal components [@scholkopf1998]. A. Rahimi and B. Recht introduced random Fourier features in 2007 [@rahimi2007].

## Where it goes

The volume C12 Mathematics of Machine Learning bounds the test error of kernel machines by the norm in the RKHS. It also reads a kernel as the covariance of a Gaussian process. Then kernel ridge regression gives the posterior mean, and the penalty $\lambda$ the noise variance.

## Other books

B. Schölkopf and A. Smola [@scholkopf2002] treat kernels, support vector machines and kernel principal components in depth, with many kernels for strings and graphs. A. Berlinet and C. Thomas-Agnan [@berlinet2004] give the theory of reproducing kernel Hilbert spaces and their use in probability and statistics. T. Hastie, R. Tibshirani and J. Friedman [@hastie2009] place kernel methods among the other methods of statistical learning, with smoothing splines as the main example.
