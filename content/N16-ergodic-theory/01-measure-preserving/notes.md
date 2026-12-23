---
title: Notes and history
---

## History

Koopman wrote a flow of Hamiltonian mechanics as a family of unitary operators in 1931 [@koopman1931]. In the next year von Neumann made this method into a theory [@vonneumann1932b]. The operator $U_T$ is named after Koopman.

Halmos and von Neumann described in 1942 the probability spaces that are isomorphic to an interval with Lebesgue measure [@halmosvonneumann1942]. Rokhlin in 1949 also allowed at most countably many points of positive mass [@rokhlin1949]. The survey of Halmos shows the state of the theory in 1949 [@halmos1949].

Rényi studied expansions of real numbers that contain the binary digits, the continued fractions and the digits for a base $\beta$ that is not an integer [@renyi1957]. Parry found the formula for the invariant density of $x \mapsto \beta x \bmod 1$ [@parry1960].

Ulam's method is a proposal in his book of problems [@ulam1960]. Li proved in 1976 that it converges for piecewise smooth maps with $\lvert T' \rvert > 2$ and one invariant density [@li1976].

Boole found in 1857 that $x \mapsto x - \frac1x$ does not change the integral over the line [@boole1857]. Adler and Weiss proved in 1973 that Boole's map is ergodic for Lebesgue measure on the line [@adlerweiss1973]. Our solution of @exr:mps-boole-ergodic is not their proof.

## Where it goes

Chapter 2 asks how often a point comes back to a set, and Chapter 3 proves that averages along an orbit converge. Chapter 4 shows that the cat map is ergodic and mixes. The Gauss map and its transfer operator return in Chapter 6, and the operator $U_T$ in Chapter 7. Chapter 9 defines when two systems are isomorphic.

## Other books

Einsiedler and Ward treat measure-preserving maps, ergodicity and the operator $U_T$ in Sections 2.1, 2.3 and 2.4 of their book [@einsiedler2011]. Walters treats measure-preserving maps and ergodicity in Chapter 1 [@walters1982], and Petersen in Chapters 1 and 2 [@petersen1983]. Viana and Oliveira have many examples in Section 1.3, natural extensions in Section 2.4 and exchanges of intervals in Section 7.3 [@viana2016].

In Mathlib, `MeasureTheory.MeasurePreserving` is the notion of measure-preserving maps in @def:mps-system, and `Ergodic` is that of @def:mps-ergodic. The theorems `AddCircle.ergodic_add_left` and `AddCircle.ergodic_nsmul` contain our results on irrational rotations and on the doubling map [@mathlib2026].
