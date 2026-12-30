---
title: Notes
---

## History

The identities of @thm:symf-newton carry the name of Isaac Newton. A. Girard had stated the first cases in 1629 [@girard1629]. Newton gave the rules without proof in his lectures on algebra, printed in 1707 as the Arithmetica universalis [@newton1707]. C. G. J. Jacobi studied in 1841 the alternating functions, which change sign under each exchange of two variables, and their quotients by the product of the differences [@jacobi1841b]. Chapter 4 takes up these quotients. D. E. Littlewood used the plethysm in his memoir of 1944 on invariant theory [@littlewood1944], with the notation $\{\lambda\} \otimes \{\mu\}$. The word plethysm came later.

## Where it goes

Chapter 3 puts an inner product on $\Lambda$, in which the $p_\lambda$ are orthogonal with the norms $z_\lambda$. Chapter 4 defines the Schur functions, the basis that is orthonormal for this product. It uses the exponential specialization to count tableaux. Chapters 8 and 10 read plethysm as a construction on representations.

## Other books

[@macdonald1995, Chapter I] is the standard reference, with many exercises. Its Section I.8 treats plethysm. [@stanley1999, Chapter 7] starts from the same four bases and has a section on specializations. [@sagan2001, Chapter 4] is a shorter account for readers who come from the symmetric group. Mathlib has the symmetric polynomials in finitely many variables as `MvPolynomial.symmetricSubalgebra`, with `MvPolynomial.esymm`, `MvPolynomial.hsymm`, `MvPolynomial.psum` and `MvPolynomial.msymm` [@mathlib2026]. It has the fundamental theorem as `MvPolynomial.esymmAlgEquiv`. It has no ring $\Lambda$ in infinitely many variables.
