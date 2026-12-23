---
title: Notes
---

## History

Cauchy counted the roots of an equation inside a closed curve in the 1830s, with his calculus of residues and his calculus of indices. The count by the integral of $f'/f$ is the same idea in the form of @thm:argp-argument-principle.

Eugène Rouché studied the same question for the series of Lagrange, which writes a root of $z = a + t \varphi(z)$ as a power series in $t$. In his memoir of 1862 he proved that if $|g| < |f|$ on a closed curve, then $f$ and $f + g$ have the same number of zeros inside it [@rouche1862]. He needed it to decide which root of the equation the series gives.

Adolf Hurwitz proved his theorem in 1889, in a paper on the zeros of the Bessel functions [@hurwitz1889]. He found the zeros of the Bessel functions as limits of the zeros of polynomials that converge to them. In 1895 the engineer Aurel Stodola asked him when all the roots of a real polynomial have negative real parts, a question that came from the control of turbines. Hurwitz answered with the determinants of @thm:argp-routh-hurwitz [@hurwitz1895]. Edward Routh had found an equivalent rule in 1877 by counting with Sturm sequences.

Harry Nyquist worked on amplifiers with feedback at the Bell Telephone Laboratories. In 1932 he gave the rule of @thm:argp-nyquist [@nyquist1932]. His sign convention for the loop differs, so he stated the rule with the point $1$ in place of $-1$. Gábor Szegő proved in 1924 that the scaled zeros of the partial sums of $e^z$ tend to the curve of @eq:argp-szego [@szego1924]. Delves and Lyness turned the power sums of @thm:argp-power-sums into a program in 1967 [@delveslyness1967]. They cut a large disc into smaller ones until each part holds few zeros, as in @exr:argp-delves-lyness.

## Where it goes

Chapter 9 uses @prop:argp-univalent-derivative to show that univalent maps are conformal at each point. Chapter 10 uses @cor:argp-univalent-limits to show that the limit of the maps in the proof of the Riemann mapping theorem is univalent. Chapter 11 counts the zeros of entire functions in large discs with Jensen's formula, an integral of $\log |f|$ that is close to the argument principle. Chapter 13 applies @thm:argp-argument-principle to a period parallelogram and shows that an elliptic function takes each value as often as it has poles.

## Other books

[@ahlfors1979, Chapter 4] proves the argument principle for cycles, Rouché's theorem and the local form of @thm:argp-local-form. [@steinshakarchi2003, Chapter 3] gives the argument principle, Rouché's theorem and the open mapping theorem with toy contours.

In Mathlib [@mathlib2026], the logarithmic derivative is `logDeriv`, with `logDeriv_mul` and `logDeriv_comp`. The open mapping theorem is `AnalyticAt.eventually_constant_or_nhds_le_map_nhds` at one point and `AnalyticOnNhd.is_constant_or_isOpen` on a region, as in @exr:argp-lean. The theorem `AnalyticOnNhd.eq_const_of_re_eq_const` says that a function with constant real part on a region is constant. The number of roots of a polynomial is bounded by its degree in `Polynomial.card_roots'`. The argument principle, Rouché's theorem and Hurwitz's theorem are not in Mathlib yet.
