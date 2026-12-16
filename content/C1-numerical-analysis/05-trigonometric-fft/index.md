---
title: Trigonometric interpolation and the fast Fourier transform
---

Chapters 3 and 4 approximated functions on an interval by polynomials. Many functions of science are periodic, as a sound wave or the temperature over a year. For these the natural basis is not $1, x, x^2, \dots$ but the waves $e^{ikx}$, and the natural points are equally spaced. @fig:tgi-opening shows the periodic function $e^{\sin 2x}$ and the interpolants through 8 and 16 of its samples.

::: figure fig:tgi-opening {fig=c1-tgi-opening width=0.95}
The function $f(x) = e^{\sin 2x}$ (grey) on $[0, 2\pi]$ and its trigonometric interpolant (accent) through $N$ equispaced samples (dots). (a) $N = 8$: the largest error is $0.0785$. (b) $N = 16$: the largest error is $0.00107$, and the two curves cannot be told apart.
:::

Doubling the number of points made the error 73 times smaller. For polynomials in equispaced points Chapter 3 showed the opposite, but here the function and the basis are both periodic.

The coefficients of the interpolant are a discrete Fourier transform of the samples, so the cost of the method is the cost of that transform. The direct sum needs $N^2$ multiplications, and the fast Fourier transform, or FFT, about $\frac{N}{2} \log_2 N$. With it, convolutions, the products of long polynomials and of long integers, derivatives of periodic data and the Chebyshev coefficients of Chapter 4 all cost $O(N \log N)$ operations.

The programs are in `examples/C1/fourier/`, and each figure is drawn by a program in `figs/C1/` that checks its numbers.

## Goals

After this chapter you can:

- compute the trigonometric interpolant of $N$ periodic samples, for even and odd $N$, from a discrete Fourier transform;
- explain aliasing with the aliasing formula, and bound the error of the interpolant of a periodic analytic function;
- derive the radix-2 FFT, count its operations, and write it in iterative form with the bit-reversal permutation;
- compute circular and linear convolutions with the FFT, and use them to multiply polynomials and long integers;
- differentiate periodic data spectrally, and compare its accuracy with finite differences;
- compute Chebyshev coefficients with one FFT, and estimate the rounding error of the FFT.

## Prerequisites

From A2 you need the [[discrete-fourier-transform|discrete Fourier transform]] (@def:cip-dft), the orthonormality of the Fourier basis (@prop:cip-dft-unitary) and the Fourier coefficients of a periodic function (@eq:cip-fourier-coefficient). From N1 you need the [[trapezoidal-rule|trapezoidal rule]] and its error (@thm:trapezoidal-error) and the [[geometric-series|geometric series]]. Chapter 1 gives the [[unit-roundoff|unit roundoff]] $u$ (@def:flp-unit-roundoff) and the error of summation (@thm:flp-recursive-sum). Chapter 4 gives the Chebyshev polynomials (@def:bap-chebyshev-t) and the coefficients of the Chebyshev interpolant (@eq:bap-coeff-sum). One step of @sec:tgi-aliasing uses Cauchy's theorem of complex analysis.
