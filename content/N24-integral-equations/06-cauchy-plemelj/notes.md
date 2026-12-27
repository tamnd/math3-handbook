---
title: Notes
---

## History

Yulian Sokhotski studied Cauchy integrals in his doctoral thesis at St Petersburg in 1873, and there he found the formulas for their limits on both sides of a curve [@oconnor2007so]. In 1908 Josip Plemelj published the formulas in a short paper [@plemelj1908] and used them for a problem of Riemann on differential equations. So the formulas have both names, and many books in English call them the Plemelj formulas.

Ivan Privalov collected his results on the boundary values of Cauchy integrals in a monograph, "The Cauchy Integral", which appeared in Saratov in 1918 [@oconnor2010pr]. The theorem that $S$ preserves the Hölder classes has his name.

The formula for the exchange of two principal values has the names of Henri Poincaré and Gaston Bertrand. Bertrand studied integral equations with principal values for the theory of the tides, and his long paper on them is from 1923 [@bertrand1923].

Marcel Riesz proved in 1928 that the conjugate function is a bounded operator on $L^p$ for $1 < p < \infty$ [@riesz1928]. For curves with corners the question stayed difficult, even in $L^2$. Alberto Calderón solved it in 1977 for Lipschitz curves with a small constant [@calderon1977]. Ronald Coifman, Alan McIntosh and Yves Meyer removed the condition in 1982 [@coifman1982].

## Where it goes

The operator $S$ with $S^2 = I$ is the main part of the singular integral equations $a\varphi + bS\varphi = f$ in Chapter 7. The projections $P_+$ and $P_-$ and the compact differences of @sec:plem-circle are the tools there. For the thin wing and for cracks the curve is an arc, and one needs the behavior at the ends from @sec:plem-arcs.

In Chapter 8 the formulas solve boundary value problems. One looks for a holomorphic function $\Phi$ with a given jump, or with a given quotient of $\Phi^+$ and $\Phi^-$. The logarithm turns the second problem into the first, and @thm:plem-sokhotski-plemelj gives the solution.

In physics the formula $\frac{1}{x - i0} = \operatorname{PV} \frac1x + \pi i \delta$ appears wherever a small damping tends to 0. @cor:plem-half-plane is then called a dispersion relation: it computes the refraction of light from the absorption.

Chapter 12 returns to the quadrature rule of @alg:plem-singular, and to the values of layer potentials at points that are close to the curve.

## Other books

[@muskhelishvili1977] is the classical book on Cauchy integrals with Hölder densities and on the equations of Chapter 7. It also treats arcs and their ends. [@kress2014] has a shorter account for closed curves and connects it with numerical methods. For the operators on $L^p$ and for almost every point, see N13 and the books that it names.

In Mathlib [@mathlib2026], `circleIntegral.integral_sub_center_inv` is the integral of $\frac{1}{\tau - a}$ over a circle with the center $a$. The Cauchy integral of a density on a circle appears as the power series `cauchyPowerSeries`. The Hölder condition is `HolderWith`, and `hasSum_sq_fourierCoeff` is Parseval's equation for Fourier series. Mathlib has no principal values on curves, no singular Cauchy operator and no jump formulas.
