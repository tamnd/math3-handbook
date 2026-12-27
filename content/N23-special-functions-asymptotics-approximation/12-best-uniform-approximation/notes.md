---
title: Notes
---

## History

The story of Chebyshev's memoir of 1854 on linkages for steam engines [@chebyshev1854] is in the notes of N3. De la Vallée Poussin gave lectures on approximation by polynomials and by trigonometric polynomials, which appeared as a book in 1919 [@delavalleepoussin1919]. The lower bound of @prop:chba-lower-bound has his name in many books.

Haar found his condition in 1918 [@haar1918]. Mairhuber showed in 1956 that such spaces of dimension at least 2 live only on subsets of a circle, if the domain is a compact set in $\mathbb{R}^m$ [@mairhuber1956]. Three years later Curtis removed this condition on the domain [@curtis1959].

Remez published his algorithm in 1934 [@remez1934]. Kolmogorov's criterion is from a paper of 1948 [@kolmogorov1948].

Bernstein and others studied the best polynomials for $|x|$ in the 1910s and found that the error has the size $\frac1n$ [@filip2018, Section 7]. Newman's paper of 1964 has four pages [@newman1964]. Varga, Ruttan and Carpenter computed best rational approximations with 200 decimal digits and conjectured the limit @eq:chba-stahl from the numbers. They worked with the square root on $[0, 1]$ and used $E_{2n,2n}(|x|) = E_{n,n}(\sqrt x)$, as in @exr:chba-root [@filip2018, Section 7]. Stahl's proof appeared in Russian in 1992 and in English in 1993 [@stahl1993a].

## Where it goes

The next chapter asks how fast $E_n(f)$ falls. The answer depends on the smoothness of $f$. Best approximation in the mean returns there as a tool: it gives the best constant for functions with a bounded derivative. The square root rate $e^{-\pi \sqrt n}$ and rational approximation in general belong to N39, the volume on rational approximation.

In a Hilbert space the best approximation is the orthogonal projection. It is linear, and strong uniqueness fails there for $f \notin V$. If $p$ is the best approximation of $f$, then $\lVert f - q \rVert^2 = \lVert f - p \rVert^2 + \lVert p - q \rVert^2$, so near $p$ the distance grows only like $\lVert p - q \rVert^2$. The maximum norm has the opposite properties.

The duality of @thm:chba-duality is the finite form of a general principle. For a function on a finite set, the distance and the weights are the two sides of a pair of linear programs.

## Other books

The book of Cheney [@cheney1966] is a classical introduction to linear families and to rational functions, with the algorithms. Trefethen's book [@trefethen2019] tells the same story from the side of computation. Its Chapter 10 is about best approximation, and Chapters 23 to 25 are about rational functions. For a systematic theory with the direct and inverse theorems and splines see [@devorelorentz1993].

Mathlib [@mathlib2026] has the Chebyshev polynomials with their zeros and extreme points, the bound for the leading coefficient (`Polynomial.Chebyshev.leadingCoeff_le_of_forall_abs_le_one`) and the bound of @thm:chba-growth for real polynomials that are bounded on the whole interval (`Polynomial.Chebyshev.eval_iterate_derivative_le_of_forall_abs_le_one`). We found no Haar spaces, no theorem on alternation and no theorem on rational approximation.
