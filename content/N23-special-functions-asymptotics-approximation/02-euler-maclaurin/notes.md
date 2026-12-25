---
title: Notes
---

## History

James Stirling computed logarithms of factorials with a series in 1730, and he found the constant $\frac12 \ln 2\pi$ [@stirling1730]. His series is not the one of this chapter. The series with the powers of $\frac1z$ is due to Abraham de Moivre, who first had the constant only as a number. The common name for both is Stirling's.

Leonhard Euler stated the summation formula in a paper that was written in 1732 [@euler1738b], and he soon used it for the sum of all $1/k^2$ and for the constant $\gamma$ [@euler1740]. Colin Maclaurin found the formula independently and published it in his *Treatise of Fluxions* of 1742. Both worked without a remainder, by a calculation like the one with symbols in @sec:eums-opening. Siméon Denis Poisson gave the formula a remainder in the 1820s. He used trigonometric series, as in @prop:eums-fourier.

Jacques Binet found his two integrals for $\mu(z)$ in a long memoir of 1839. They need $\operatorname{Re} z > 0$. Thomas Stieltjes wanted the formula of Stirling also for $\operatorname{Re} z < 0$. In 1889 he derived it in the plane without the negative axis, with an error bound from the inequality $|x + z| \ge (x + |z|) \cos \frac\theta2$ [@stieltjes1889]. This is step 3 in the proof of @thm:eums-stirling.

Giovanni Plana published the formula of @sec:eums-abel-plana in 1820, and Niels Henrik Abel proved it in 1823. Gradimir Milovanović tells the history of both summation formulas [@milovanovic2017]. The trapezoidal rule for periodic functions was used by Poisson in 1827, and he saw how fast it converges. The survey of Trefethen and Weideman follows the idea from there to the programs of today [@trefethenweideman2014].

## Where it goes

Chapter 5 of this volume makes the notion of an asymptotic series precise. The rule of @sec:eums-divergence, to stop before the least term, is the start of the theory of exponentially small errors there. Chapters 7 and 11 integrate along vertical lines, and they need @cor:eums-vertical for the convergence. The trapezoidal rule on a contour gives numerical inverse Laplace transforms in Chapter 10.

In number theory, the size of $\Gamma$ on vertical lines is in every proof that uses the functional equation of $\zeta$. There @thm:eums-zeta is the usual way to compute $\zeta$ and the zeros at a small height (@sec:eums-link-zeta).

## Other books

[@olver1974, Chapter 8] has the formula, the contour integral for the remainder, and Stirling's series with sharper bounds for complex arguments. [@andrewsaskeyroy1999, Appendix D] is a short treatment, and Chapter 1 there derives Stirling's formula. [@olver2026, Chapters 2, 5 and 24] is the reference for the formulas and for tables of Bernoulli numbers. [@edwards1974, Chapter 6] explains by hand how to compute $\zeta$ with the formula of this chapter. For sums like the one in @exr:eums-exponential-sum, see [@berndt1989, Chapter 14].

In Mathlib [@mathlib2026], the Bernoulli polynomials are `Polynomial.bernoulli`, with the derivative `Polynomial.derivative_bernoulli`, the sums of powers `Polynomial.sum_range_pow_eq_bernoulli_sub` and the generating function `Polynomial.bernoulli_generating_function`. The Fourier series is in Mathlib for $n \ge 2$, as `hasSum_one_div_nat_pow_mul_fourier`. Stirling's formula is there for factorials, as `Stirling.factorial_isEquivalent_stirling`. The trapezoidal rule has the bound with the second derivative, `trapezoidal_error_le_of_c2`. Mathlib has no Euler-Maclaurin formula with a remainder of order $m$, no Stirling formula for complex arguments and no formula of Abel and Plana.
