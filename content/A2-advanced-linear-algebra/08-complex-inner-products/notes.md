---
title: Notes
---

## History

Charles Hermite met the conjugate symmetric matrices in 1855, in a short note on a theorem of Cauchy about symmetric matrices [@hermite1855]. He proved that their eigenvalues are real, and his name stayed with them. In 1907 Frigyes Riesz [@riesz1907] and Maurice Fréchet [@frechet1907] printed two notes in the same issue of the Comptes rendus. They proved @thm:cip-riesz for the space of functions whose square has a finite integral.

Otto Toeplitz [@toeplitz1918] defined the numerical range in 1918 and proved that its boundary is convex, and Felix Hausdorff [@hausdorff1919] completed the proof of convexity a year later. John von Neumann gave the axioms of a complex inner product space in his book of 1932 on quantum mechanics [@vonneumann1932], with the linear slot first. Paul Dirac wrote the inner product as a bracket $\langle u | v \rangle$ of a "bra" and a "ket" [@dirac1939], with the conjugate on the left, and physics kept this order. Mathlib follows physics.

Joseph Fourier expanded the heat in a bar in series of sines and cosines in 1822 [@fourier1822]. Carl Friedrich Gauss found the fast method for the discrete transform around 1805, to fit orbits of asteroids, but he did not publish it. James Cooley and John Tukey found it again in 1965 [@cooley1965], and Heideman, Johnson and Burrus traced the history back to Gauss [@heideman1984].

## Where it goes

Chapter 9 proves the spectral theorem: an operator has an orthonormal basis of eigenvectors if and only if it is normal, $T^*T = TT^*$. It then builds the polar decomposition and the singular value decomposition. Chapter 10 drops the positivity of rule 3 and studies the bilinear and quadratic forms that remain.

In N2 the gradient of a function is the Riesz vector of its derivative, as @sec:cip-riesz said. In P3 the characteristic function of a distribution is a Fourier transform. In C1 the fast Fourier transform of @exr:cip-fft becomes a tool for the product of polynomials and of large integers.

## Other books

Axler [@axler2024] follows the same order of topics, with the linear slot first (see @pit:cip-order). Halmos [@halmos1958] gives the coordinate-free view of the adjoint and the dual space. Roman [@roman2008] covers the Riesz representation and the real and complex cases side by side,, and Horn and Johnson [@hornjohnson2013] is the reference for the matrix facts.
