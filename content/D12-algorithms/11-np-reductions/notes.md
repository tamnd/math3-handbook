---
title: Notes
---

## History

A. M. Turing defined his machines in 1936, to make precise the notion of a computable number, and proved that no machine decides whether a given machine ever prints a given symbol [@turing1937]. Time as a measure came later. In 1965 J. Hartmanis and R. E. Stearns defined classes of problems by the number of steps of multitape machines, and proved that more time decides more problems [@hartmanis1965]. In the same year F. C. Hennie proved that one-tape machines need a quadratic number of steps to recognize the palindromes [@hennie1965].

Also in 1965, A. Cobham argued that the problems solvable in polynomial time form a natural class that does not depend on the model [@cobham1965]. J. Edmonds called an algorithm good when its difficulty grows only algebraically with the size of the input, and noted that the yes answers of many problems have short proofs [@edmonds1965]. S. A. Cook proved in 1971 that the satisfiability of Boolean formulas is as hard as every problem in NP [@cook1971]. L. A. Levin found the same idea, for search problems, independently [@levin1973]. In 1972 R. M. Karp gave reductions that showed 21 combinatorial problems NP-complete, among them CLIQUE, VERTEX-COVER and HAM-CYCLE [@karp1972]. These reductions made the notion central to algorithms.

R. E. Ladner proved in 1975 that if $\mathrm{P} \ne \mathrm{NP}$, then NP contains problems that are neither in P nor NP-complete [@ladner1975]. In the same year T. Baker, J. Gill and R. Solovay found oracles relative to which $\mathrm{P} = \mathrm{NP}$, and others relative to which $\mathrm{P} \ne \mathrm{NP}$ [@baker1975]. V. R. Pratt proved that every prime has a short certificate, so that PRIMES is in $\mathrm{NP} \cap \mathrm{coNP}$ [@pratt1975]. M. Agrawal, N. Kayal and N. Saxena put PRIMES in P in 2004 [@agrawal2004]. L. Fortnow surveyed the state of the P versus NP problem in 2009 [@fortnow2009].

## Where it goes

Chapter 12 proves the Cook-Levin theorem, that satisfiability is NP-complete, and reduces it to CLIQUE, VERTEX-COVER, HAM-CYCLE, SUBSET-SUM and other problems. D14 Computational Complexity treats space, the polynomial hierarchy, randomized classes and circuits. F5 Computability studies Turing machines and the problems that no machine decides. D25 Probabilistically Checkable Proofs shows that the certificates of NP can be checked by reading a few bits at random, and that this limits approximation algorithms.

## Other books

J. Kleinberg and É. Tardos [@kleinberg2006, Chapter 8] start from reductions between independent set, vertex cover and set cover, then define NP through certificates, and treat coNP and the asymmetry of NP. T. H. Cormen, C. E. Leiserson, R. L. Rivest and C. Stein [@cormen2022, Chapter 34] define P and NP through formal languages and verification algorithms, and prove the NP-completeness of circuit satisfiability, of satisfiability and of several graph problems.
