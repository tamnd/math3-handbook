---
title: Notes
---

## History

The sampling series was found several times. E. T. Whittaker studied it in 1915 as a way to put a smooth function through given values [@whittaker1915]. Kotelnikov proved the theorem for communication in 1933 [@kotelnikov1933], and Shannon's paper of 1949 made it known to engineers [@shannon1949b]. Shannon used it as we do in @sec:smpl-space, to turn a signal into a point in a space with many coordinates.

Bennett studied in 1948 the spectrum of the error that rounding makes [@bennett1948]. Landau proved in 1967 his theorem on the density of sample times for a spectrum in any given set [@landau1967]. A paper of Gröchenig of 1992 finds a band-limited function from uneven samples by an iteration, with estimates for its speed [@grochenig1992]. Daubechies and DeVore described in 2003 a family of sigma-delta converters of every order whose states stay bounded [@daubechiesdevore2003]. @thm:smpl-sigma-delta is the case of order one.

## Where it goes

Chapter 3 cuts a signal to finitely many samples, and then the spectrum too becomes a list. Chapter 4 designs the filters that this chapter only asks for. Chapter 7 builds wavelets from filters, downsampling and upsampling, with the rules of @prop:smpl-resampling. The last two chapters replace the band by another kind of simplicity. There a signal is a sum of few known pieces, and few measurements are enough.

## Other books

[@oppenheimschafer2010, Chapter 4] treats sampling, changes of rate, rounding and converters from the side of the engineer, with many exercises. [@mallat2009, Chapter 3] is closer to this chapter in style, and it also describes other spaces with a sampling theorem.

Mathlib has the two facts behind folding as `Real.cos_add_int_mul_two_pi` and `Real.cos_two_pi_sub`. It has the function `Real.sinc` with $\frac{\sin x}{x}$ and no factor $\pi$, so our $\operatorname{sinc}(u)$ is `Real.sinc (π * u)`. The system behind @thm:smpl-orthonormal is there as `orthonormal_fourier`, and the convergence of its series as `hasSum_fourier_series_L2` [@mathlib2026]. We found no sampling theorem in Mathlib, and nothing on @thm:smpl-missing, @thm:smpl-dither or @thm:smpl-sigma-delta. A Lean module for this chapter would be `Math3/C6/Ch02Sampling.lean`.
