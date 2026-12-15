---
title: Notes
---

## History

The sieve carries the name of Eratosthenes of Cyrene, who lived in the third century BC and also measured the size of the earth. Euclid's Elements, written a little earlier, holds the two oldest theorems of this chapter. Proposition 30 of Book VII is Euclid's lemma: if a prime measures the product of two numbers, it measures one of them [@joyce1996d]. Proposition 20 of Book IX says that "prime numbers are more than any assigned multitude of prime numbers", which is @thm:infinitely-many-primes with the proof of @sec:infinitely-many-primes [@joyce1996b]. Euclid does not state the uniqueness of the factorization. Gauss gave the first full proof of it in 1801.

Pierre de Fermat stated his little theorem in a letter of 1640, without a proof. Leonhard Euler published the first proofs in the 1730s and 1740s, and later proved the general form with the function $\varphi$. Carl Friedrich Gauss introduced the sign $\equiv$ and the word "congruent" in his Disquisitiones Arithmeticae of 1801, and with them he made arithmetic modulo $n$ a subject of its own [@stillwell2010]. The problem of Sunzi in @ex:pc-sunzi is the oldest known instance of the Chinese remainder theorem. Knuth gives its history, with the general method that Qin Jiushao published in 1247 [@knuth1997, Section 4.3.2].

For two thousand years number theory had no use outside mathematics. That changed in 1977, when Rivest, Shamir and Adleman found the scheme of @sec:rsa. Their paper of 1978 is also where the names Alice and Bob first appear [@rivest1978]. The proof in @exr:pc-zagier that each prime $p \equiv 1 \pmod{4}$ is a sum of two squares, a theorem stated by Fermat and proved by Euler, was published by Don Zagier in a paper of one sentence [@zagier1990].

## Where it goes

The residue classes modulo $n$ with their sum and product form the ring $\mathbb{Z}_n$, and for a prime $p$ each nonzero class has an inverse, so $\mathbb{Z}_p$ is a field. The algebra volumes start from these examples. There, Fermat's and Euler's theorems become special cases of Lagrange's theorem on the order of a subgroup, and the Chinese remainder theorem becomes the statement that $\mathbb{Z}_{mn}$ and $\mathbb{Z}_m \times \mathbb{Z}_n$ are the same ring when $\gcd(m, n) = 1$. The count of primes up to $x$, about $x / \ln x$, is the prime number theorem, which needs analysis. Chapter 12 returns to the Lean proofs of this chapter, and D1 Discrete Mathematics uses arithmetic modulo $n$ for hashing and for codes.

## Other books

Hardy and Wright treat every result of this chapter, with many more [@hardy2008]. Stillwell's history puts them in context [@stillwell2010]. Ribenboim's book of prime records tells the story of the search for large primes, of the numbers like 341 and 561 that fool Fermat's test, and of the tests that work [@ribenboim1996]. Knuth's second volume explains how computers do arithmetic modulo $n$ with large numbers, and how they test primes and factor [@knuth1997]. Hammack covers congruences at the level of this chapter [@hammack2018]. In Mathlib the primes are `Nat.Prime`, Euclid's lemma is `Nat.Prime.dvd_mul`, Euclid's theorem is `Nat.exists_infinite_primes`, and the factorization is `Nat.primeFactorsList`. Congruence is `Int.ModEq`, the residue classes form `ZMod n`, Fermat's theorem is `ZMod.pow_card_sub_one_eq_one`, $\varphi$ is `Nat.totient` with Euler's theorem `Nat.ModEq.pow_totient`, and the Chinese remainder theorem is `Nat.chineseRemainder` [@mathlib2026].
