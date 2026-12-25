---
title: Notes
---

## History

W. W. Peterson gave the first decoder for binary BCH codes in 1960, by linear equations in the syndromes [@peterson1960]. D. Gorenstein and N. Zierler extended it to larger alphabets in 1961 [@gorensteinzierler1961]. G. D. Forney improved the computation of the error values and added erasures in 1965 [@forney1965]. E. R. Berlekamp's book of 1968 contains his iterative algorithm [@berlekamp1968]. J. L. Massey showed in 1969 that it finds the shortest shift register for any finite sequence [@massey1969]. Y. Sugiyama and his coauthors solved the key equation with Euclid's algorithm in 1975, for Goppa codes [@sugiyama1975].

L. R. Welch and Berlekamp filed a patent for a decoder without syndromes in 1983. It was granted in 1986 as the US patent 4,633,470. The short form with the two polynomials $E$ and $N$ follows P. Gemmell and M. Sudan [@gemmellsudan1992].

## Where it goes

Chapter 13 starts from the equations of Section 8.2 and decodes beyond half the minimum distance. The linear complexity also measures how easily a stream of bits can be predicted, since $2L$ terms are enough.

## Other books

[@roth2006] derives the decoders for generalized Reed-Solomon codes, and [@macwilliams1977] for BCH codes.
