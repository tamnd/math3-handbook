---
title: Notes
---

## History

Hamming's paper of 1950 already describes a code by its parity checks, and reads the place of the error from the checks that fail [@hamming1950]. D. Slepian studied the binary linear codes as subgroups of $\mathbb{F}_2^n$ in 1956 and called them group alphabets [@slepian1956]. He used the standard array and proved that it gives the best decoder for the binary symmetric channel.

E. R. Berlekamp, R. J. McEliece and H. C. A. van Tilborg proved in 1978 that the decoding of linear codes is NP-hard [@berlekamp1978]. They start from three-dimensional matching, a problem of the list of R. M. Karp [@karp1972]. McEliece's cryptosystem of the same year uses a hidden Goppa code of length 1024 with 50 errors added on purpose [@mceliece1978].

## Where it goes

Chapter 3 studies the codes whose check matrix has all nonzero columns, up to multiples, and the self-dual Golay code of length 24. Chapter 4 uses the two random models of @sec:lcod-counting to prove that good linear codes exist.

## Other books

[@vanlint1999, Chapter 3] and [@roth2006, Chapter 2] treat linear codes with the same steps. [@macwilliams1977, Chapter 1] has more about the standard array. [@huffmanpless2003, Chapter 1] says more about equivalence and self-dual codes.
