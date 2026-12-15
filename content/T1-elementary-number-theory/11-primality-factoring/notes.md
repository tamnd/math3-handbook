---
title: Notes
---

## History

Sarrus found in 1820 that 341 is a pseudoprime to the base 2, against the old belief that $2^{n-1} \equiv 1 \pmod n$ marks the primes [@sarrus1820]. Korselt stated his criterion in 1899 [@korselt1899], and Carmichael found 561 and other examples in 1910 [@carmichael1910]. Alford, Granville and Pomerance proved in 1994 that there are infinitely many Carmichael numbers [@alford1994].

Lucas proved in 1876 that $M_{127}$ is prime, by hand, and his memoir of 1878 contains the test for $n$ with $n - 1$ factored and the test for Mersenne numbers [@lucas1878]. Pépin gave his test for Fermat numbers in 1877 [@pepin1877]. Lehmer put the Mersenne test in its final form in 1930 [@lehmer1930], and Robinson ran it on a computer in 1952. Pocklington's test is of 1914 [@pocklington1914].

The tests that use random bases came in the 1970s. Miller's test of 1976 is deterministic under the generalized Riemann hypothesis [@miller1976]. Solovay and Strassen published their test in 1977 [@solovay1977], and Rabin and Monier proved the bound of a quarter in 1980 [@rabin1980; @monier1980]. Jaeschke, and later Sorenson and Webster, found the least strong pseudoprimes to the first prime bases [@jaeschke1993; @sorenson2017]. Agrawal, Kayal and Saxena found a deterministic test in polynomial time in 2002 [@agrawal2004].

Pollard gave the $p - 1$ method in 1974 and the rho method in 1975 [@pollard1974; @pollard1975]. Pomerance's quadratic sieve and the number field sieve of the 1990s followed, as Pomerance tells in [@pomerance1996]. Rivest, Shamir and Adleman published RSA in 1978 [@rivest1978], and its challenge numbers were factored from 1991 to 2020, up to RSA-250 [@boudot2020]. Shor's quantum algorithm appeared in 1994 [@shor1997], and NIST published the standard FIPS 203 in August 2024 [@fips203].

## Where it goes

The orders of units and the Chinese remainder theorem carry every test of this chapter. T4 brings elliptic curves, which give a factoring method that finds a prime factor $p$ in a time that depends on $p$ only, and primality proofs for numbers with no useful factors of $n \pm 1$. C9 treats cryptography: padding for RSA, signatures, discrete logarithms, and the lattices behind FIPS 203. The ring $X$ of the Lucas-Lehmer test is a first example of a finite field with $q^2$ elements, which A3 builds in general.

## Other books

[@crandall2005] covers all the tests and factoring methods of this chapter, with the quadratic and number field sieves, and with complete proofs of the bound of Rabin and Monier. [@knuth1997] analyses the cost of arithmetic, the Miller-Rabin test and Pollard's rho method. [@irelandrosen1990] and [@hardy2008] treat Fermat and Mersenne numbers.
