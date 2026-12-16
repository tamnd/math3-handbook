---
title: Notes
---

## History

A. Karatsuba found his method in 1960, and the paper with Yu. Ofman appeared in 1962 [@karatsuba1962]. A. L. Toom split the numbers into more parts in 1963 [@knuth1997, Section 4.3.3]. J. W. Cooley and J. W. Tukey published the fast Fourier transform in 1965 [@cooley1965]. M. T. Heideman, D. H. Johnson and C. S. Burrus later found the same idea in a note of C. F. Gauss from about 1805 [@heideman1984]. V. Strassen multiplied matrices with seven block products in 1969 [@strassen1969]. A. Schönhage and V. Strassen used the transform to multiply integers in 1971 [@schonhage1971], and D. Harvey and J. van der Hoeven reached $O(n \log n)$ in 2021 [@harvey2021]. J. L. Bentley, D. Haken and J. B. Saxe gave a general method for divide and conquer recurrences in 1980 [@bentley1980]. M. Akra and L. Bazzi solved the recurrences with parts of different sizes in 1998 [@akra1998].

## Where it goes

Chapter 8 turns to dynamic programming, where the parts of a problem overlap and a table replaces the recursion. A2 treats the transform as a unitary map of $\mathbb{C}^n$, and the exponent of matrix multiplication. T1 proves that each prime has a primitive root, such as the number 3 for the prime 998244353 of @sec:dac-fft.

## Other books

T. H. Cormen, C. E. Leiserson, R. L. Rivest and C. Stein [@cormen2022] treat divide and conquer, Strassen's method and the Akra-Bazzi recurrences in Chapter 4, and the FFT in Chapter 30. D. E. Knuth [@knuth1997, Section 4.3.3] treats fast multiplication of integers, with Toom's method and the transform. R. Crandall and C. Pomerance [@crandall2005, Chapter 9] treat fast multiplication of long integers, from Karatsuba's method to the transforms modulo primes.
