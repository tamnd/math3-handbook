---
title: Notes
---

## History

Bessel functions are older than Bessel. In 1738 Daniel Bernoulli described the oscillations of a heavy chain. His condition for the frequencies is a series, and it is the series of $J_0$ (@exr:bsfn-chain). Leonhard Euler came to the equation of Bessel in 1764, from the round membrane. Joseph Fourier used the function of order 0 for the heat in a solid cylinder, in a book of 1822. He argued with Rolle's theorem that the equation for the frequencies has infinitely many real roots and no others. A paper of Hurwitz from 1889 made this argument rigorous, and the same volume has the result of @exr:bsfn-hurwitz. Friedrich Wilhelm Bessel studied the integral @eq:bsfn-fourier in 1824, for the motion of the planets. All this is in the first chapter of Watson's book [@watson1922].

Hermann Hankel published the paper on "cylinder functions of the first and second kind" in 1869 [@hankel1869]. In it he constructs a second solution for an integer order by the limit $\nu \to n$. His function is not our $Y_n$: our choice is the one of Weber and Schläfli. The paper also has the expansions for large arguments, with the bound that the error is at most the next term. Stokes had found in 1857 that the constants in such an expansion jump when the argument of $z$ turns [@watson1922, Sections 7.22 and 7.3].

James McMahon computed the first terms for the large zeros in 1894 [@mcmahon1894]. He used the divergent series of $P$ and $Q$ and gave no proof of an error bound. The review of the time notes that the paper says nothing on the convergence.

George Neville Watson published his treatise in 1922 [@watson1922]. It has about 800 pages, with tables, and people still use it.

Research on the zeros goes on. Filonov, Levitin, Polterovich and Sher proved Pólya's conjecture for balls in 2023 [@filonovlevitinpolterovichsher2023]. Dimitrov and Lun proved in 2025 that the positive zeros of the derivative of order $n$ of $J_\nu$ increase with $\nu$ for $\nu > n - 1$ [@dimitrovlun2025]. Two preprints from the end of 2026 are named in @sec:bsfn-computing.

## Where it goes

Chapter 10 studies the Laplace transform. The transform of $J_0$ there is $1/\sqrt{1 + s^2}$. Chapter 11 treats the Hankel transform, which is @thm:bsfn-radial-fourier as a transform on the half-line.

For an order $n$ that is large together with $x$, @sec:sdpt-examples finds the leading terms with saddle points. An expansion that holds uniformly for all $x$ uses the Airy function, and @prop:bsfn-airy is the first hint of it.

In number theory $K_\nu$ is a part of the Fourier expansion of functions on the upper half-plane that are invariant under a discrete group. In probability the integral @eq:bsfn-k-second gives densities of products of random variables.

## Other books

[@watson1922] has nearly everything that was known in 1922. Chapter 11 there has the theorem of Graf, and Chapter 15 the zeros. Chapter 18 has the pointwise convergence of the series of @sec:bsfn-fourier-bessel. [@andrewsaskeyroy1999, Chapter 4] is a short modern way through the subject. [@olver1974] treats the expansions with bounds of the errors, also for complex $z$. The formulas are in [@olver2026, Chapter 10].

In Mathlib [@mathlib2026] the function $J_\nu(z)$ is `Complex.besselJ`, for all complex $\nu$ and $z$. There are the formula $J_{-n} = (-1)^n J_n$ (`Complex.besselJ_neg_int`), the fact that it is holomorphic outside the cut (`Complex.analyticAt_besselJ`) and the recurrence that @exr:bsfn-lean uses. The file lists the second kind, the differential equation, the generating function and Bessel's integral as work to do. No other theorem of this chapter is there.
