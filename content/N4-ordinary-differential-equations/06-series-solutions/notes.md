---
title: Notes
---

## History

The functions of this chapter appeared in mechanics and astronomy long before their theory. Watson's history in [@watson1922, Chapter I] traces them. Daniel Bernoulli met a series of Bessel type in 1738, when he studied the oscillations of a heavy chain that hangs from one end. Euler reached Bessel's equation in 1764 for the vibrations of a circular membrane, the drum of @sec:frob-bessel-zeros. Fourier used the function of order zero for the flow of heat in a solid cylinder.

Friedrich Wilhelm Bessel studied the integral of $\cos(n\theta - x \sin\theta)$ in a memoir of 1824 on planetary perturbations, and the functions $J_n$ carry his name since then. In Kepler's problem the eccentric anomaly of a planet is the sum $M + \sum_n \frac{2}{n} J_n(ne) \sin(nM)$, the series of @exr:frob-watson-paper [@watson1922, Section 17.2].

Lazarus Fuchs asked in 1866 which linear equations have solutions that all become finite near a singular point after multiplication by a power of $t - t_0$ [@fuchs1866]. He found that the coefficients must have poles of bounded order there, which for an equation of second order is the condition of @def:frob-regular-singular. The possible powers are the roots of an algebraic equation, the indicial equation of @def:frob-indicial.

Georg Frobenius gave a direct method in 1873 [@frobenius1873]. He formed a series in $t$ and a variable exponent $r$ whose image under the equation is a single term $F(r) \, t^r$. He proved that the series converges uniformly in $r$, and he obtained the logarithmic solutions by differentiation with respect to $r$ at a multiple root, as at the end of @sec:frob-method and in @exr:frob-frobenius-paper.

Watson's treatise of 1922 collected the theory of the Bessel functions [@watson1922]. It starts from the generating function @eq:frob-generating, proves Bessel's integral, and treats zeros, asymptotic forms and tables in about 800 pages.

## Where it goes

Chapter 7 poses Legendre's and Bessel's equations with conditions at both ends of an interval, and Chapter 8 proves Sturm's comparison theorem used in @sec:frob-bessel-zeros. There the orthogonality of @thm:frob-legendre-orthogonal and of @exr:frob-hermite-orthogonal becomes a case of the orthogonality of the eigenfunctions of a Sturm-Liouville problem, and the zeros of $J_\nu$ become eigenvalues.

N5 treats the same equations with a complex variable. A solution at an ordinary point extends along each path that avoids the singular points, and the radius of @ex:frob-radius is the distance to the nearest singular point in the complex plane. Going around a regular singular point multiplies $t^r$ by $e^{2\pi i r}$ and adds a multiple of $2\pi i$ to $\ln t$, which explains the exponents and the logarithms of this chapter.

N9 separates the Laplace, heat and wave equations in spherical and cylindrical coordinates, which gives Legendre's and Bessel's equations, and expands solutions in the functions $P_n$ and $J_n(j_{n,k} r)$. N23 proves the asymptotic forms @eq:frob-airy-plus, @eq:frob-airy-minus and @eq:frob-bessel-asymptotic, and treats the divergent series at an irregular singular point.

## Other books

[@teschl2012, Chapter 4] treats equations in the complex domain, with the method of Frobenius for second-order equations in Section 4.2 and for linear systems with singularities. [@olver2026] collects the formulas for the Airy functions in Chapter 9, for the Bessel functions in Chapter 10 and for the classical orthogonal polynomials in Chapter 18.

In Mathlib the Hermite polynomials are `Polynomial.hermite`, in the normalization for the weight $e^{-t^2/2}$ with the leading coefficient $1$, which is $2^{-n/2} H_n(t/\sqrt{2})$. The Legendre polynomials appear as `Polynomial.shiftedLegendre` on $[0, 1]$, related to $P_n$ by $t \mapsto 2t - 1$. The gamma function is `Real.Gamma`, with `Real.Gamma_add_one` for $\Gamma(s + 1) = s \Gamma(s)$ and `Real.Gamma_one_half_eq` for $\Gamma(\frac12) = \sqrt{\pi}$ [@mathlib2026]. Bessel functions are not in Mathlib.
