---
title: Notes
---

## History

Haar gave his orthonormal system in 1910. He looked for one for which the expansion of every continuous function converges uniformly [@haar1910]. Meyer constructed his smooth wavelets in the middle of the 1980s. Mallat and Meyer then found the idea of a multiresolution analysis. Mallat's paper of 1989 connects it with the filter banks of engineers and with images [@mallat1989]. The filters of @def:wvlt-conjugate-mirror were known in speech coding some years before.

Daubechies published her filters in 1988 [@daubechies1988]. Cohen found the exact condition on $m_0$ in 1990 [@cohen1990]. The symmetric pairs are from 1992 [@cohendaubechiesfeauveau1992], and lifting is from the work of Sweldens in 1996 [@sweldens1996].

## Where it goes

Chapter 8 uses the transform of an image for compression and compares it with the cosine transform. Chapter 9 shows that sums of few wavelets are nearly the best possible for functions with jumps, and that shrinking the coefficients removes noise.

## Other books

[@mallat2009, Chapters 6 and 7] treats the size of the coefficients, multiresolution analyses, filter banks and images, with many pictures. [@daubechies1992, Chapters 5 to 8] has complete proofs of the results stated here, on Cohen's condition, smoothness and symmetric pairs.

Mathlib has complete orthonormal systems as `HilbertBasis`, and Plancherel's theorem as `MeasureTheory.Lp.norm_fourier_eq` [@mathlib2026].
