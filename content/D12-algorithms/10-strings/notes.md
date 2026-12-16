---
title: Notes
---

## History

D. E. Knuth, J. H. Morris and V. R. Pratt published the linear matcher of @sec:str-kmp together in 1977 [@knuthmorrispratt1977]. Morris had found it while he wrote a text editor, and Knuth and Pratt found it independently from a result on automata. N. J. Fine and H. S. Wilf proved their theorem on two periods in 1965, for sequences and for functions of a real variable [@fine1965]. P. Weiner built the suffix tree in linear time in 1973 [@weiner1973]. K. S. Booth found the least rotation of a word with the prefix function in 1980 [@booth1980].

R. M. Karp and M. O. Rabin published the method of fingerprints in 1987 [@karp1987]. They choose the prime at random, where @sec:str-rabin-karp chooses the base. U. Manber and G. Myers introduced the suffix array as an index with less memory than the suffix tree [@manber1993]. T. Kasai and others computed the lcp array in linear time in 2001 [@kasai2001]. J. Kärkkäinen, P. Sanders and S. Burkhardt built the suffix array in linear time by recursion on two thirds of the suffixes [@karkkainen2006].

## Where it goes

Chapter 11 writes the inputs of problems as strings over an alphabet, and measures their size in letters. D15 Randomized Algorithms treats fingerprints with other uses of random choices, and the methods that are always right against those that are probably right. The automaton of @sec:str-kmp is a finite automaton, and D2 and F5 Computability study these machines and the languages that they accept.

## Other books

T. H. Cormen, C. E. Leiserson, R. L. Rivest and C. Stein [@cormen2022, Chapter 32] treat the naive matcher, Rabin-Karp, the automaton for a pattern, Knuth-Morris-Pratt and suffix arrays. D. Gusfield [@gusfield1997] treats exact matching, suffix trees and their uses, and the alignment of sequences in biology.
