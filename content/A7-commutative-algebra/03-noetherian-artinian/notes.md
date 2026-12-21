---
title: Notes
---

## History

Noether's paper of 1921 put the ascending chain condition at the base of the theory of ideals [@noether1921]. Rings with the descending chain condition entered through algebras of finite dimension, which Artin studied in 1927. Akizuki proved in 1935 that a commutative ring with $1$ and the descending chain condition has the ascending one [@akizuki1935]. Hopkins in 1939 and Levitzki in 1940 proved the same for left ideals in rings that need not be commutative [@hopkins1939; @levitzki1940]. Cohen showed in 1950 that the primes decide whether a ring is Noetherian [@cohen1950]. His paper also studies the rings $A$ in which $A/I$ is Artinian for every ideal $I \neq 0$. The proof of @thm:nart-akizuki by the chain @eq:nart-chain follows Atiyah and Macdonald [@atiyahmacdonald1969, Chapters 6 and 8].

## Where it goes

Chapter 4 splits the ideals $(x^2, xy)$ and $(x^2, xy, y^3)$ of this chapter into primary pieces, and an ideal whose radical is maximal turns out to be primary. Chapter 7 proves Krull's principal ideal theorem with the length of an Artinian local ring. Chapter 9 studies the length of $A/\mathfrak{q}^n$ as a function of $n$, which @exr:nart-powers computes for a polynomial ring. Its graded rings are generated over an Artinian ring. Chapter 11 takes up the space $\mathfrak{m}/\mathfrak{m}^2$ of @fig:nart-fat-points as the cotangent space of a local ring.

In Mathlib [@mathlib2026] the rings are `IsNoetherianRing` and `IsArtinianRing`. Part 3 of @prop:nart-stability is `Polynomial.isNoetherianRing` and `MvPolynomial.isNoetherianRing` with quotients, and part 2 is `IsLocalization.isNoetherianRing`. Noetherian induction is `IsNoetherian.induction`. @thm:nart-cohen is `IsNoetherianRing.of_prime`, and @prop:nart-principal-primes is `IsPrincipalIdealRing.of_prime_ne_bot`. @prop:nart-primes-maximal is the instance `IsArtinianRing.isMaximal_of_isPrime`, and the nilpotent radical is `IsArtinianRing.isNilpotent_jacobson_bot`. @thm:nart-akizuki is `isArtinianRing_iff_isNoetherianRing_krullDimLE_zero`. For @thm:nart-structure, `IsArtinianRing.equivPi` treats reduced Artinian rings, the products of fields, and `MaximalSpectrum.toPiLocalizationEquiv` gives the product of localizations in general. The length is `Module.length`, and @prop:nart-finite-algebra starts from `IsArtinianRing.of_finite`. For @cor:nart-discrete the library has `PrimeSpectrum.discreteTopology_iff_finite_and_krullDimLE_zero`. The finiteness of the minimal primes is `minimalPrimes.finite_of_isNoetherianRing`.

## Other books

[@atiyahmacdonald1969, Chapters 6 and 8] treat chain conditions, Noetherian rings and Artinian rings, with the structure theorem. [@eisenbud1995, Section 2.4] treats rings and modules of finite length, with the structure theorem for Artinian rings. [@matsumura1986, Section 3] treats Akizuki's theorem and Cohen's theorem together.
