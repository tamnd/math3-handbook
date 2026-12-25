---
title: Notes
---

## History

Radon published his formula in 1917. An English translation appeared in 1986 [@radon1917]. Cormack asked in 1963 how to compute the density inside a body from the loss of X-rays along lines, and solved this problem without knowing Radon's paper [@cormack1963]. Ramachandran and Lakshminarayanan gave filtered back-projection for X-ray and electron pictures in 1971, with convolutions in place of Fourier transforms [@ramachandran1971]. Hounsfield described the first scanner for the head in 1973 [@hounsfield1973].

Ahmed, Natarajan and Rao introduced the cosine transform of type II in 1974 and compared it with the Karhunen-Loève transform [@ahmed1974]. Wallace described the JPEG standard, which uses it, in 1992 [@wallace1992].

Marr and Hildreth looked for edges at the zeros of the Laplacian of a smoothed image in 1980 [@marrhildreth1980]. Witkin introduced the name *scale space* in 1983 [@witkin1983]. Canny asked for the best filter for a step in noise in 1986 [@canny1986]. The derivative of a Gaussian is a close approximation to his answer, and the two thresholds are his.

Chambolle found the projection in the dual problem of total variation denoising and an algorithm for it in 2004 [@chambolle2004]. Beck and Teboulle added the acceleration [@beckteboulle2009].

## Where it goes

A scanner that measures fewer angles needs less radiation. Chapter 10 rebuilds the picture of @fig:imgp-back-projection from few data by looking for the picture with the smallest total variation, that is, with sparse differences. In convolutional neural networks the entries of the masks are not chosen, but computed from many examples.

## Other books

[@mallat2009, Chapters 6, 10, 11 and 13] treats edges with wavelets, transform coding, denoising and inverse problems. [@natterer2001, Chapters 2 and 5] gives the theory of the Radon transform, with other spaces of functions, other scanners and estimates of the error.

Mathlib has several of the tools [@mathlib2026]. The mask $u v^{\mathsf T}$ is `Matrix.vecMulVec u v`. The transform of a Gaussian on the line is `fourier_gaussian_pi`. A continuous function on a nonempty compact set takes its least value by `IsCompact.exists_isMinOn`, which gives the field $p^*$ in @thm:imgp-chambolle. We found no form of @thm:imgp-gaussian and no Radon transform in Mathlib.
