---
title: Notes
---

## History

The formulas of Poisson and Kirchhoff are older than any theory of fundamental solutions. Schwartz's theory of distributions gave the notion its exact form [@schwartz1950]. Ehrenpreis [@ehrenpreis1954] and Malgrange [@malgrange1956] proved that every operator with constant coefficients has one (@exr:pfs-malgrange1956). Wagner published the short formula of @thm:pfs-malgrange in 2009 [@wagner2009].

Soon after the theorem Lewy surprised the experts. His equation of order $1$ has coefficients of degree $1$ and a smooth right side, and no solution on any open set [@lewy1957]. So the theorem does not extend to variable coefficients (@exr:pfs-lewy1957).

Sommerfeld studied the Green's functions of the Helmholtz equation in 1912 and found the condition at infinity [@sommerfeld1912]. Klein [@klein1926] and Gordon [@gordon1926] wrote the equation of @prop:pfs-klein-gordon in 1926, as a wave equation for the electron that respects relativity.

## Where it goes

For variable coefficients one freezes them at a point, takes the fundamental solution there, and corrects the error. The parametrix of @eq:pfs-parametrix is the first step of this method. Dispersion is the start of the theory of nonlinear waves, where the spreading of a packet can balance its steepening.

## Other books

[@evans2010, Section 4.3] has transform methods, with the equations of this chapter. [@folland1995, Chapters 4 and 5] derives the heat and wave kernels with distributions. [@hormander1983, Chapter VII] has the general theory.

Mathlib has the transform of tempered distributions, with `TemperedDistribution.fourier_delta_zero` for $\hat\delta = 1$ and `TemperedDistribution.laplacian_eq_fourierMultiplierCLM` for the symbol of the Laplacian [@mathlib2026]. The Malgrange-Ehrenpreis theorem is not in Mathlib.
