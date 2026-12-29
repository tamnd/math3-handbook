---
title: Notes
---

## History

J. L. Walsh defined his functions in 1923 on the unit interval [@walsh1923]. He proved that they form a complete orthonormal system. The notes to Chapter 1 of [@odonnell2014] tell the rest of the story. R. Paley made the first large study of Walsh series in 1932. N. Vilenkin in 1947 and N. Fine in 1949 saw that the Walsh functions are the characters of a group of bit words. A. Bonami in 1968 and K. Kiener in 1969 seem to be the first to sort the characters $\chi_S$ by the size of $S$, as this chapter does.

In the study of switching circuits, D. E. Muller used these coefficients in 1954 to sort the functions on 4 bits into classes, and I. Ninomiya in 1958 and S. Golomb in 1959 studied them. R. Titsworth computed the expansion of $\mathrm{Maj}_n$ in 1962, with generating functions and contour integrals.

O. Rothaus named and studied the bent functions around 1966, and he published them in 1976 [@rothaus1976]. The uncertainty principle on the cube goes back to T. Matolcsi and J. Szűcs in 1973 (notes to Chapter 3 of [@odonnell2014]). D. Donoho and P. Stark proved inequalities of the same kind for other groups and used them to recover signals with few nonzero entries [@donohostark1989]. The fast transform is the case of the cube of the fast Fourier transform of J. Cooley and J. Tukey [@cooley1965].

## Where it goes

Chapter 2 measures the power of each bit with the influence and proves the inequality of Poincaré with Parseval's identity. Chapter 3 studies the degree. Chapter 4 adds noise and reads the result from the weights $W^k[f]$. Chapter 5 tests for characters with the convolution and finds large coefficients from few values. Chapter 6 proves hypercontractivity. Chapter 7 uses it for the theorems of Kahn, Kalai and Linial and of Friedgut. Chapter 8 replaces the uniform measure by the biased measure of D4 Chapter 12. Chapters 9 and 10 pass from the cube to the Gaussian space. The characters of other finite groups, with complex values, belong to the volumes on Fourier analysis (N8) and on additive combinatorics (D8). There the map from $f$ to its coefficients is called the Walsh-Hadamard transform.

## Other books

[@odonnell2014, Chapters 1 and 3] covers the material of this chapter and its Section 5.3 computes the coefficients of the majority. [@garbansteif2014, Chapter IV] presents the same expansion with the noise sensitivity of percolation in view. The first book and the lecture notes behind the second one are free on arXiv.

Mathlib treats characters of a finite additive group as `AddChar`. It has their mean, `AddChar.expect_eq_ite`, and their linear independence, `AddChar.linearIndependent` [@mathlib2026]. The real characters of the cube, the coefficients of the majority and the uncertainty principle on the cube are not in Mathlib.
