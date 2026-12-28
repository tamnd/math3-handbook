---
title: Notes
---

## History

Macaulay classified the Hilbert polynomials of homogeneous ideals in 1927 [@macaulay1927]. This is how Staal describes the paper [@staal2020]. The regularity theorem of Section 9.6 is due to Gotzmann [@gotzmann1978]. Haiman and Sturmfels use it to embed the Hilbert scheme in a Grassmannian, and they recover his equations [@haimansturmfels2004, Section 4].

Snapper wrote about multiples of divisors in 1959 [@snapper1959]. Kleiman reports that the treatment of intersection numbers by Euler characteristics started with Snapper in 1959 and 1960, and that Cartier generalized the results and simplified the proofs immediately afterwards [@kleiman2005, Appendix B]. The criterion for ample line bundles bears the names of Nakai [@nakai1963] and Moishezon. Fujino and Miyamoto extended it to real combinations of line bundles in a paper of 2022 [@fujinomiyamoto2022].

Mumford introduced regularity in his lectures on curves on a surface, and the bound for all subschemes with one Hilbert polynomial is from there [@mumford1966]. According to Petrakiev, Castelnuovo's bound for the genus dates from 1889 [@petrakiev2008].

## Where it goes

The Hilbert scheme parametrizes all closed subschemes of $\mathbb{P}^n$ with one Hilbert polynomial. Grothendieck constructed it, as a special case of schemes of quotients, in a Bourbaki seminar of the year 1960/61 [@grothendieck1961b]. G23 gives the construction. It starts from @cor:hpol-grassmannian and uses flat families over any base. Intersection numbers on a surface are the subject of G15.

Mathlib [@mathlib2026] has the polynomial that belongs to a rational Hilbert series, and Euler characteristics of complexes. In the version of November 2026 we did not find Euler characteristics of coherent sheaves. We found none of the theorems of this chapter there.

## Other books

Hartshorne proves the criterion for flatness in Section III.9, together with flat limits [@hartshorne1977]. The Stacks project treats numerical polynomials of several line bundles and intersection numbers in Section 33.45, and Hilbert polynomials in Section 33.35 [@stacksproject2026]. For Gröbner bases read Chapter 15 of Eisenbud [@eisenbud1995].
