---
title: Notes
---

## History

In 1774 Pierre-Simon Laplace asked what an observed event says about its unknown cause [@laplace1774]. After many observations the answer is an integral with a sharp peak, and he replaced it by the integral of the Gaussian function. The method has his name.

The method of stationary phase is due to George Gabriel Stokes and William Thomson, later Lord Kelvin. Stokes used it in a paper of 1850 on Airy's integral [@stokes1883]. In a footnote he cuts the integral into three parts around the point where the phase is stationary, and he takes the leading term from the middle part. Thomson's paper of four pages was read in February 1887 [@thomson1887]. He asked which waves a single impulse makes in water. He starts from the principle of interference, which Stokes and Lord Rayleigh had used for groups of waves. He writes that the parts of the integral on the two sides of a small range "vanish by annulling interference". In this range he keeps the terms of Taylor's formula up to the second order, and he takes the limits from $-\infty$ to $\infty$. This is still the first proof that one sees in a lecture. The place where the phase is stationary moves with the group velocity of the waves.

Peter Debye published the method of steepest descent in 1909, in a paper on Bessel functions for large arguments and orders [@debye1909]. @thm:sdpt-debye and @exr:sdpt-debye-oscillating are his results. He pointed out that Bernhard Riemann had the idea before him, in a note of 1863 on hypergeometric functions that Riemann did not publish. Riemann used it for the zeta function too. Carl Ludwig Siegel studied Riemann's papers, and he reported this in 1932 [@siegel1932].

Clive Chester, Bernard Friedman and Fritz Ursell treated two saddle points that meet in 1957 [@chesterfriedmanursell1957]. They change the variable so that the exponent becomes a cubic polynomial, and then the integral of Airy appears.

## Where it goes

Chapter 9 needs the behavior of Bessel functions for large arguments, and its integrals have the saddle points of this chapter. Chapter 10 of N13 has the stationary phase in several variables. In D2 the same method gives the size of the coefficients of a power series, as the last section of this chapter shows.

In physics the parameter is often $\frac1\hbar$. A sum over all paths $\int e^{iS/\hbar}$ is not an integral of this chapter, because the space of paths has infinite dimension. The leading term of the formal calculation comes from the paths with $S' = 0$, and these are the paths of classical mechanics.

If a complex parameter changes its argument, then the path of steepest descent from one saddle point can meet the other saddle point. From there on a second term counts. This is again the Stokes phenomenon of @sec:asxp-stokes. For $\mathrm{Ai}$ it explains why there is one exponential on the right and two on the left.

## Other books

[@olver1974] treats Laplace's method and Watson's lemma in Chapter 3, and saddle points and paths of steepest descent in Chapter 4, with bounds for the errors. Uniform expansions with Airy functions are in Chapter 9 there. The book [@debruijn1958] has Laplace's method and the saddle point method in Chapters 4 to 6, with examples that go wrong and are then repaired. [@wong2001] is about integrals only: Chapter 2 has the classical methods, and Chapter 7 the uniform ones. The formulas for the Airy functions and for the Bessel functions of large order are in [@olver2026]. Chapter 8 of [@watson1922] is about Bessel functions of large order.

In Mathlib [@mathlib2026], `integral_gaussian` is the Gaussian integral, and `Stirling.tendsto_stirlingSeq_sqrt_pi` is Stirling's formula. The lemma of Riemann and Lebesgue is `Real.zero_at_infty_fourier`. Mathlib has no general theorem for the methods of Laplace, of stationary phase or of steepest descent, and no Airy functions. The solution of @exr:sdpt-lean proves the recurrence of the integrals @eq:sdpt-peak.
