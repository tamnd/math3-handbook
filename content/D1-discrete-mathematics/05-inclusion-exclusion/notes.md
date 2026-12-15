---
title: Notes
---

## History

The problem of the hats goes back to a card game. In the first edition of his book on games of chance, of 1708, P. R. de Montmort studied a game with the thirteen cards of a suit. The cards are turned up one by one while a player counts from one to thirteen, and Montmort asked for the chance that no card comes at the place of its count. In the second edition [@montmort1713] he printed his solution and letters with Nicolaus Bernoulli, which give the count of @thm:derangement-count and the recurrence of @exr:ie-derangement-recurrence. The rule of signs for $n$ sets in @thm:inclusion-exclusion was used by A. de Moivre in his work on chance, and in the nineteenth century J. J. Sylvester and others stated it in general.

L. Euler studied the number $\varphi(n)$ of F1 Chapter 9 in the eighteenth century in his work on remainders, and proved the product formula. The letter $\varphi$ is due to C. F. Gauss, and the name "totient" to Sylvester. The sieve that crosses out multiples is much older: it is credited to Eratosthenes, who worked in Alexandria in the third century BCE. Sieves with signs, in the form of this chapter, are the starting point of sieve theory in number theory, which counts primes with bounds like those of Section 6.

E. Lucas stated the ménage problem of @exr:ie-menage in his book on number theory [@lucas1891]. J. Touchard found the formula of the exercise in 1934 [@touchard1934], without a full proof, and I. Kaplansky gave the proof by inclusion and exclusion in 1943 [@kaplansky1943], with the count of neighbour pairs of part 2. C. E. Bonferroni published the inequalities of Section 6 in 1936 [@bonferroni1936], for the probabilities of unions of events, and statistics still uses them to control many tests at once.

## Where it goes

Chapter 6 solves recurrences such as $D_n = (n-1)(D_{n-1} + D_{n-2})$ in general. Chapter 7 finds the formula for $D_n$ again from an exponential generating function, and Chapter 8 studies the Stirling numbers $S(n, k)$ of Section 4 by their own recurrence. The general principle has a version for any finite partially ordered set, called Möbius inversion, which D2 Combinatorics treats; @thm:inclusion-exclusion is the case of the subsets of $[n]$. In number theory the same idea gives the Möbius function and the sieves that count primes. P1 Probability uses the principle and the Bonferroni inequalities for the probability of a union of events, with the derangements as a first example.

## Other books

[@levin2019, Chapter 1] is free online and has a section on the principle with derangements, surjections and many exercises. [@lovasz2003] treats inclusion and exclusion with the same examples at the same pace. [@stanley2012, Chapter 2] is the reference for sieve methods in combinatorics, including the ménage problem and Möbius inversion. [@graham1994, Section 4.9] studies $\varphi(n)$ and the Möbius function, and [@graham1994, Chapter 5] counts derangements. [@hardy2008, Chapter 16] proves the properties of $\varphi(n)$ in number theory.
