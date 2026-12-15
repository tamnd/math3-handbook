---
title: Notes
---

## History

Euler met the Eulerian numbers in 1755, as the numerators of the series $\sum_m m^n x^m$ [@euler1755]. J. Worpitzky proved his identity in 1883 [@worpitzky1883], and the link with descents came much later. P. A. MacMahon defined the major index, which he called the index, and found its generating polynomial over the rearrangements of any word in 1913 [@macmahon1913]. In 1917 he showed that the number of inversions has the same polynomial [@macmahon1917]. His proofs computed both polynomials. D. Foata found the first bijective proof in 1968 [@foata1968], the map of @alg:pst-foata. In 1970 Foata and M.-P. Schützenberger wrote the book on Eulerian polynomials that set out the fundamental bijection and the equidistribution of descents and excedances [@foata1970]. Knuth asked which permutations a stack can sort in the first volume of his series in 1968 [@knuth1968], and his answer is the first theorem on pattern avoidance. R. Simion and F. W. Schmidt counted the avoiders of all sets of patterns of length 3 in 1985 [@simion1985]. M. Bóna counted the avoiders of $1342$ in 1997 [@bona1997]. A. Marcus and G. Tardos proved the conjecture of Stanley and Wilf in 2004, through the conjecture of Füredi and Hajnal on 0-1 matrices [@marcus2004].

## Where it goes

Chapter 4 writes the inversion polynomial as the $q$-factorial $[n]_q!$ and counts the inversions of words with zeros and ones by the Gaussian binomial coefficients, which completes @exr:pst-maj-q-binomial. D6 Chapter 5 sorts permutations by their descent sets and builds the quasisymmetric functions from them. D12 Algorithms uses the inversions to bound the work of sorting by exchanges of neighbours, and the Lehmer code to rank and unrank permutations.

## Other books

[@stanley2012, Chapter 1] proves MacMahon's theorem, the fundamental bijection and many more results on descents and excedances, at a higher level than this chapter. [@bona2012] is a textbook on the combinatorics of permutations, with full chapters on inversions, descents and pattern avoidance. [@petersen2015] is a book on the Eulerian numbers, with their links to geometry and algebra. [@knuth1998, Section 5.1] treats inversions, the Eulerian numbers and the major index with the eyes of a programmer, with many exercises.
