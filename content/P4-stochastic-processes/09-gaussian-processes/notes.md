---
title: Notes
---

## History

James Mercer's theorem on the expansion of a kernel is from 1909 [@mercer1909]. Norbert Wiener put the law of Brownian motion on a space of functions in 1923 [@wiener1923]. George Uhlenbeck and Leonard Ornstein treated the velocity and the displacement of a particle with friction in 1930 [@uhlenbeckornstein1930]. Joseph Doob's book of 1953 treats stationary and Gaussian processes at length [@doob1953]. The name fractional Brownian motion is from the paper of Benoit Mandelbrot and John Van Ness of 1968 [@mandelbrotvanness1968]. Kari Karhunen and Michel Loève gave their names to the expansion of Section 9.6.

The covariance for Mauna Loa is that of Carl Rasmussen and Christopher Williams (2006). Their data end in 2003 [@rasmussenwilliams2006, Section 5.4.3].

## Where it goes

Chapter 10 gives a condition on the covariance under which a version with continuous paths exists. It also shows that the series @eq:gpr-wiener-series converges uniformly with probability $1$.

## Further reading

Doob (1953) for stationary processes [@doob1953]. Rasmussen and Williams (2006) for regression and the choice of the covariance [@rasmussenwilliams2006].

## Lean

Mathlib has `ProbabilityTheory.IsGaussianProcess`, the independence of jointly Gaussian processes from zero covariances, and the finite-dimensional distributions of Brownian motion, which @exr:gpr-lean-min uses. We know of no Ornstein-Uhlenbeck process, spectral measure of a process or Mercer's theorem in Mathlib [@mathlib2026].
