---
title: Notes
---

## History

Leonhard Euler found the gamma function in 1729 and 1730. He described it in letters to Christian Goldbach, first as an infinite product and then as an integral. Philip Davis tells this story [@davis1959].

Carl Friedrich Gauss took the limit formula @eq:gz-gauss as the definition in his memoir on the hypergeometric series [@gauss1813b]. The multiplication formula and the values of the digamma function at rational points are in the same work. The bounds of @cor:gmfn-gauss-bounds are a late addition to his formula.

Dirichlet found the integral of @thm:gmfn-dirichlet in his work on integrals in several variables. Joseph Ludwig Raabe found the integral of $\ln \Gamma$ over an interval of length 1 [@raabe1843], and Ernst Eduard Kummer found the Fourier series of @exr:gmfn-kummer [@kummer1847b]. Hermann Hankel introduced the contour of @sec:gmfn-hankel, which now has his name.

Otto Hölder proved in 1886 that $\Gamma$ satisfies no algebraic differential equation whose coefficients are rational functions [@holder1886]. So $\Gamma$ is not a solution of an equation like the ones for the exponential function or for Bessel's functions. This is one reason why people looked for other properties that determine it. Harald Bohr and Johannes Mollerup published their theorem in 1922 in a Danish textbook of analysis. Emil Artin made it the center of a short book [@artin1931]. Helmut Wielandt found his theorem in 1939. It stayed little known, and Reinhold Remmert wrote an article about it with several uses [@remmert1996].

## Where it goes

Chapter 2 finds the size of $\Gamma$ in the whole slit plane. It gives the formula of Stirling with bounds for the error, and it explains why the trapezoidal rule of @sec:gmfn-computing is so accurate. Chapter 7 uses the Pochhammer symbol for the hypergeometric series, and its value at 1 is a quotient of four gamma functions. The contour of Hankel comes back for the functions of Bessel in Chapter 9 and for the inverse Laplace transform in Chapter 10. In Chapter 11, $\Gamma$ is a Mellin transform, and the integral of Cauchy is one case of a general rule.

## Other books

[@andrewsaskeyroy1999, Chapter 1] has almost all theorems of this chapter and many more integrals. It is the best next book. [@artin1931] proves the main facts on the real axis from the convexity in a few pages. [@olver2026, Chapters 5, 7 and 8] is the reference for formulas, with graphs, tables and lists of programs. [@schmelzertrefethen2007] compares contours and rational approximations for $1/\Gamma$.

In Mathlib [@mathlib2026], the functions are `Real.Gamma`, `Complex.Gamma` and `Complex.betaIntegral`. The convexity of $\ln \Gamma$ is `Real.convexOn_log_Gamma`, and the theorem of Bohr and Mollerup is `Real.eq_Gamma_of_log_convex`. The digamma function is `Complex.digamma`, with the rule `Complex.digamma_apply_add_one`, the reflection formula `Complex.digamma_one_sub` and the value `Complex.digamma_one_half`. The volumes of @cor:gmfn-p-balls are `MeasureTheory.volume_sum_rpow_le` for $p \ge 1$. The lower incomplete function is `Complex.partialGamma`. Mathlib has no theorem of Wielandt, no multiplication formula for more than two factors, no theorem of Gauss on $\psi(\frac pq)$, no integral of Dirichlet and no contour integral for $1/\Gamma$.
