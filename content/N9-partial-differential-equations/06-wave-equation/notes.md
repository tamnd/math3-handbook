---
title: Notes
---

## History

D'Alembert wrote the motion of a string as a sum of two waves in 1747 [@dalembert1747]. Euler soon asked for more general curves than d'Alembert allowed, and the quarrel about the meaning of a function went on for decades (@exr:pwv-functions). In his papers on sound Euler found the wave equation for the air, also for cylindrical and spherical waves [@euler1766].

Poisson solved the equation in three and in two dimensions by integrals [@poisson1819]. Kirchhoff needed more, a formula for the light behind an opening in a screen. His paper on light rays gives the wave at a point from its values on a closed surface at earlier times [@kirchhoff1883]. The formula of this chapter is the case of a sphere (@exr:pwv-light-rays).

Huygens explained the paths of light with small waves. Each point that the light reaches sends out a wave, and the light at a later time lies on the common envelope of all these waves [@huygens1690]. He did not say why there is no light behind the envelope. Hadamard asked for which equations the sharp form of the principle holds, and he used the method of descent for equations in an even number of dimensions [@hadamard1923].

## Where it goes

Chapter 7 solves the wave equation on bounded sets with eigenfunctions. Chapter 8 proves with energy that the speed is finite in every dimension, and that solutions on bounded sets are unique. Chapter 11 finds the formulas again with the Fourier transform, and writes them with a fundamental solution.

## Other books

[@evans2010, Section 2.4] has the formulas for all $n$, sources and energy. [@john1982, Chapters 2 and 5] treats the line, spherical means and descent. [@strauss2008, Chapters 2, 3 and 9] has many examples on the line and in space.

Mathlib has differentiation under the integral as `hasDerivAt_integral_of_dominated_loc_of_deriv_le` and the surface measure of the unit sphere as `MeasureTheory.Measure.toSphere` [@mathlib2026]. The formulas of d'Alembert, Kirchhoff and Poisson are not in Mathlib.
