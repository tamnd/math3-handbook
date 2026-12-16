---
title: Notes
---

## History

C. F. Gauss used trigonometric interpolation in 1805 to fit the orbits of the asteroids Pallas and Juno from observations at equal steps of the angle. In the same unpublished work he computed the coefficients by splitting a transform of length $N = N_1 N_2$ into shorter ones, which is the idea of the FFT. The work appeared only in 1866, in his collected works, in Latin and with a notation that hid the method. Heideman, Johnson and Burrus [@heideman1984] traced this history, and also the later methods of C. Runge in 1903, of G. C. Danielson and C. Lanczos in 1942 and of I. J. Good in 1958, each of which found part of the idea again.

J. W. Cooley and J. W. Tukey published the algorithm for general composite $N$ in 1965 [@cooley1965]. The digital computers of the time made it useful at once, and within a few years it was used in spectroscopy, crystallography, signal processing and the solution of partial differential equations. A. Schönhage and V. Strassen used it in 1971 to multiply integers of $n$ digits in $O(n \log n \log \log n)$ bit operations [@schonhage1971], and D. Harvey and J. van der Hoeven reached $O(n \log n)$ in 2021 [@harvey2021]. The first error analyses of the FFT appeared in the 1960s, and Higham [@higham2002] gives the bound of @sec:tgi-rounding with its proof. The fast convergence of the trapezoidal rule for periodic functions was known in the nineteenth century, and Trefethen and Weideman [@trefethen2014] survey its long history.

## Where it goes

Chapter 6 returns to the periodic trapezoidal rule through the Euler-Maclaurin formula, derives finite difference formulas of every order, and builds Clenshaw-Curtis quadrature on the Chebyshev coefficients of @sec:tgi-chebyshev. Chapter 8 meets the discrete Laplacian, whose matrix on a periodic grid is circulant and is diagonalized by the FFT, as @thm:tgi-convolution shows. Chapter 12 uses the eigenvalues $ik$ of spectral differentiation to show why such discretizations of partial differential equations are stiff.

## Other books

Trefethen [@trefethen2019] computes Chebyshev coefficients with the FFT and explains the link between Chebyshev and trigonometric interpolation in short chapters with programs; @sec:tgi-chebyshev follows his account. Higham [@higham2002] has a chapter on the accuracy of the FFT, with the bound @eq:tgi-fft-error and experiments. Trefethen and Weideman [@trefethen2014] treat the trapezoidal rule for periodic functions and on the real line, with many examples.
