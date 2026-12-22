---
title: Notes
---

## History

Joseph Fourier's book of 1822 gave the heat equation and solved it for many bodies, with series for finite bodies and with integrals for an infinite line [@fourier1822]. It also has the periodic temperatures below the surface of the Earth. Jean-Marie Duhamel studied a body in surroundings whose temperature changes in time, and he built the solution from the solutions for constant surroundings [@duhamel1833]. The principle that carries his name today is more general.

William Thomson, later Lord Kelvin, read his paper on the cooling of the Earth in Edinburgh in 1862 [@thomson1862]. His estimate was near $100$ million years, with wide limits, because the melting point and the diffusivity of the rock were not well known. Geologists and biologists needed more time for the layers of rock and for evolution, and the quarrel went on for decades. Radioactivity was discovered in 1896.

Tychonoff's paper of 1935 contains the example of @sec:pht-tychonoff and a theorem of uniqueness for solutions that grow at most like $e^{a|x|^2}$ [@tychonoff1935b]. It is written in French, and on the first page his name has the French form that we use. Widder's theorem on positive solutions is from 1944 [@widder1944]. Nirenberg proved the strong maximum principle for parabolic equations in 1953 [@nirenberg1953]. The condition @eq:pht-parabolic-condition is in the paper of Courant, Friedrichs and Lewy [@courant1928].

## Where it goes

Chapter 6 studies the wave equation, which has a finite speed and does not smooth its data. Chapter 7 solves the heat equation on a rod, and then on every bounded open set, with series of eigenfunctions. Chapter 8 studies the heat equation with an energy, and shows that the past is unique on a bounded set. Chapter 10 uses the kernel for conservation laws with a small viscosity. Chapter 11 returns to the kernel with the Fourier transform. The probabilistic side of the kernel belongs to P4 and P6.

## Other books

[@evans2010, Section 2.3] has the kernel, Duhamel's principle, the mean value property and the strong maximum principle, and an energy proof that the past is unique. [@john1982, Chapter 7] has Tychonoff's example with the same estimate by a circle in the complex plane, and Widder's theorem. [@strauss2008, Chapters 2 and 3] treats the line and the half-line with many examples, and it is easy to read.

Mathlib has the Gaussian integral as `integral_gaussian` and differentiation under the integral as `hasDerivAt_integral_of_dominated_loc_of_deriv_le` [@mathlib2026]. The Cauchy problem for the heat equation, its maximum principle and Tychonoff's example are not in Mathlib.
