---
title: Notes
---

## History

Euler claimed a proof for the exponent $3$ in a letter of 1753, but the proof in his *Algebra* of 1770 has a gap. He calculated with numbers $a + b\sqrt{-3}$ as if they had the arithmetic of the integers. Sophie Germain divided the problem into two cases and proved the first case for all prime exponents below $100$ [@oconnor1996fl].

On 1 March 1847 Lamé announced a general proof in Paris [@lame1847], and he said that the idea came from Liouville. Liouville spoke next and doubted that the factorization into primes is unique. On 24 May he read a letter in which Kummer said that it is not unique, and that ideal numbers repair it [@oconnor1996fl]. Kummer had found the ideal numbers in 1845 [@lemmermeyer2009]. The proof for regular primes is from the end of March 1847, and he sent it to Dirichlet in April. Lemmermeyer shows from the letters that Jacobi's work on Jacobi sums led Kummer to his ideal numbers [@lemmermeyer2009]. The Paris Academy gave Kummer its prize for the theorem in 1857, although he had not entered the competition [@oconnor1997ku]. The full proof for regular primes, with both cases and the criterion, is in [@kummer1850].

## Where it goes

Chapter 5 gives bounds with which one proves that a class group is trivial, and Chapter 6 proves that it is always finite. Chapter 7 finds the rank of the group of units. Chapter 10 proves the class number formula, on which Kummer's criterion rests. In T4 the curve $x^3 + y^3 = 1$ is an elliptic curve, and the bound $\lvert A \rvert < 2\sqrt p$ of Section 9 is a case of a theorem on all elliptic curves.

In Mathlib [@mathlib2026], @thm:cyfd-integers for prime powers is `IsCyclotomicExtension.Rat.isIntegralClosure_adjoin_singleton_of_prime_pow`, and `IsCyclotomicExtension.Rat.discr_prime_pow` is the discriminant. The names `IsCyclotomicExtension.Rat.three_pid` and `IsCyclotomicExtension.Rat.five_pid` belong to @prop:cyfd-euclidean, and @thm:cyfd-three for integers is `fermatLastTheoremThree`. We found no definition of regular primes there.

## Other books

[@edwards1977] follows Kummer's way step by step, with his calculations, and proves both cases for regular primes. [@stewarttall2015] leads a beginner from algebraic numbers to Kummer's theorem. [@marcus2018] has many exercises on cyclotomic fields. [@irelandrosen1990] treats Gauss and Jacobi sums and counts points on curves with them. [@washington1997] is the standard book on cyclotomic fields after Kummer, with proofs of the statements in Sections 8 and 10 up to the theorem of Herbrand.
