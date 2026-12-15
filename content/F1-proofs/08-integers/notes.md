---
title: Notes
---

## History

Euclid's algorithm opens Book VII of the Elements, written around 300 BC. Propositions 1 and 2 find the greatest common measure of two numbers: subtract the smaller from the larger again and again. Euclid proves that the last number, the one that measures the number before it, is the greatest common measure [@joyce1996d]. Repeated subtraction of $b$ from $a$ is our division with remainder, done one step at a time. The Greeks used the same process on lengths, where it can go on forever. For the side and the diagonal of a square it never stops, and this is one way to see that $\sqrt{2}$ is irrational.

The analysis of the speed of the algorithm is one of the first analyses of an algorithm. Gabriel Lamé proved in 1844 that the number of divisions is at most five times the number of decimal digits of the smaller number. Jeffrey Shallit traces this result and its forerunners, among them the observation that consecutive Fibonacci numbers are the worst case [@shallit1994]. Knuth's account of Euclid's algorithm, of the extended algorithm and of their costs is the standard reference [@knuth1997, Sections 4.5.2 and 4.5.3].

Bézout's identity carries the name of Étienne Bézout, a French author of textbooks of the eighteenth century, who proved a version of it for polynomials. Representation in a base is older than any of these results: the Babylonians wrote numbers in base 60, and our minutes and seconds still do. The question of @exr:div-frobenius, which amounts can be paid with coins of two values, was posed by James Joseph Sylvester in 1884; Ramírez Alfonsín's book describes its many later forms [@ramirezalfonsin2005].

## Where it goes

Chapter 9 uses each result of this chapter. The uniqueness of the factorization into primes rests on @lem:div-coprime-divides, the inverses modulo $n$ come from Bézout's identity and the extended algorithm, and the Chinese remainder theorem is solved with the same algorithm. The toy version of RSA at the end of Chapter 9 needs Euclid's algorithm and fast powers, and its speed rests on @prop:div-euclid-halving. Chapter 11 builds $\mathbb{Z}$ from $\mathbb{N}$, as pairs of natural numbers, and proves the rules of @def:integers that this chapter took as given.

Outside this volume, the rules of @def:integers are the axioms of a commutative ring, the subject of the algebra volumes. A ring in which a division with a smaller remainder works, as for the integers, is a Euclidean domain. The polynomials in one variable form one: Euclid's algorithm computes the gcd of two polynomials, and the same proof gives Bézout's identity for them. Base representations return in D1 Discrete Mathematics and in each study of how computers store numbers.

## Other books

Hardy and Wright's "An Introduction to the Theory of Numbers" is the classical reference for the results of this chapter and the next [@hardy2008]. Hammack's free "Book of Proof" treats divisibility and the division algorithm with many exercises at the level of this chapter [@hammack2018]. Velleman's "How to Prove It" has a careful section on the gcd and the extended algorithm [@velleman2019]. For the algorithms, read Knuth [@knuth1997]. In Mathlib the integers are `Int`, and the division of @thm:division-algorithm is `Int.ediv` and `Int.emod`, with `Int.emod_nonneg` and `Int.emod_lt_of_pos`. The gcd is `Nat.gcd` with `Nat.gcd_rec`, Bézout's identity is `Nat.gcd_eq_gcd_ab`, and the digits in a base are `Nat.digits` [@mathlib2026].
