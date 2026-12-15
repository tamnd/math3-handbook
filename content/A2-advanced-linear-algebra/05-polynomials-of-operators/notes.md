---
title: Notes
---

## History

Euclid's algorithm is older than polynomials. Simon Stevin applied it to polynomials in the sixteenth century, and the proofs of @sec:minp-polynomials copy the proofs for integers of F1, Chapter 9.

Arthur Cayley stated the Cayley-Hamilton theorem in his memoir of 1858 on matrices [@cayley1858]. He checked it for $2 \times 2$ matrices, said that he had also checked it for $3 \times 3$ matrices, and did not think a general proof necessary. William Rowan Hamilton had found a case of it a few years before, for linear functions of quaternions [@hamilton1853]. Ferdinand Georg Frobenius gave the first general proof in 1878 [@frobenius1878]. In the same paper he defined the polynomial of least degree that kills a matrix. He showed that it divides each polynomial that kills the matrix, and that it has the same irreducible factors as the characteristic polynomial. Thomas Hawkins tells this story, and how it joins the work of Weierstrass and Kronecker on canonical forms [@hawkins1977].

Camille Jordan used the split into a diagonal part and a nilpotent part in his work of 1870 on groups of substitutions. Claude Chevalley made it a tool for algebraic groups in 1951 [@chevalley1951], and the decomposition now carries both names. Over a field such as $\mathbb{F}_p(t)$, a polynomial can be irreducible and still have a repeated root in a larger field. There the semisimple part of an operator can fail to exist, and the theory needs perfect fields.

N. J. Fine and I. N. Herstein counted the nilpotent matrices over a finite field in 1958 [@fine1958]. Their answer $q^{n^2 - n}$ is simple, and each known proof of it is longer than the statement.

## Where it goes

Chapter 6 takes a primary component $\ker (T - \lambda I)^e$, studies the nilpotent operator $T - \lambda I$ on it, and finds a basis of chains: the Jordan form. Chapter 7 reads $V$ as a module over $F[x]$, where $x$ acts as $T$. Then the arithmetic of @sec:minp-polynomials becomes the theory of the whole space, and the rational canonical form follows over each field. In D1, Chapter 6, a linear recurrence has a characteristic polynomial: it is the minimal polynomial of the shift on the space of its solutions. The Krylov sequence returns in numerical linear algebra, in Chapter 14, where the methods of Lanczos and Arnoldi work with $v, Av, A^2 v, \dots$ and never form the matrix $A^k$.

## Other books

[@axler2024, Chapter 5] builds the theory of eigenvalues from the minimal polynomial, without determinants, and proves the Cayley-Hamilton theorem afterwards. [@hoffmankunze1971, Chapters 4 and 6] proves the arithmetic of $F[x]$ and the primary decomposition with the projections $E_i$ as polynomials in $T$, and the decomposition into a diagonalizable and a nilpotent part. [@roman2008, Chapter 8] gives the same results in the language of modules. [@hornjohnson2013, Section 3.3] treats the minimal polynomial of a complex matrix and its link to the Jordan form of Chapter 6. [@lang2002, Chapter XIV] proves the Cayley-Hamilton theorem over a commutative ring.
