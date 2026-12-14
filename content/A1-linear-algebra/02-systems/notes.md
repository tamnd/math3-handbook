---
title: Notes
---

## History

The oldest known account of elimination is in chapter 8 of the *Nine Chapters on the Mathematical Art*, a Chinese collection of problems with methods compiled about two thousand years ago. The grain problem of the chapter opening comes from there. Its method, *fangcheng*, writes the coefficients of a system as columns of counting rods on a board and clears entries by cross-multiplying and subtracting whole columns, the fraction-free elimination of @ex:nine-chapters. It also handles negative numbers, with rules for adding and subtracting them, long before such numbers were accepted in Europe [@hart2011, Chapter 1].

In Europe the schoolbook rule for removing unknowns one at a time appears in the lectures on algebra of Isaac Newton (1707), printed as *Arithmetica Universalis*, and spread through textbooks of the eighteenth century [@grcar2011]. Carl Friedrich Gauss (1809) used elimination to solve the normal equations of least squares when he computed the orbits of planets, and he introduced a notation for it that astronomers and surveyors adopted [@grcar2011]. Grcar traces how the method came to carry the name of Gauss in the middle of the twentieth century, among the first users of electronic computers [@grcar2011]. The variant that clears above the pivots as well as below is named after Wilhelm Jordan (1888), a geodesist who described it in a handbook of surveying; Althoen and McLaughlin found that B.-I. Clasen published the same method in the same year [@althoen1987].

Gustav Kirchhoff (1845) stated the laws of currents of @sec:networks as a student [@kirchhoff1845]. David Hilbert (1894) studied the matrix that now has his name in a paper on Legendre polynomials [@hilbert1894]; its use as a test of computer programs came much later [@higham2002, Chapter 28]. The proof of @thm:rref-unique by induction on the columns is from a one-page note by Thomas Yuster (1984) [@yuster1984]. The analysis of the round-off of elimination, which shows why partial pivoting works in practice, was a main achievement of numerical analysis in the 1950s and 1960s; Trefethen and Bau give a short account [@trefethenbau1997, Lecture 22].

## Where it goes

Chapter 3 writes each row operation as a multiplication by a matrix and turns elimination into the factorization $A = LU$. Chapter 4 names the set of solutions of $A\mathbf{x} = \mathbf{0}$ the null space, Chapter 5 shows that the special solutions are a basis of it, and Chapter 6 turns @thm:rank-nullity into the rank-nullity theorem for every linear map. The equivalent conditions for a square matrix at the end of @sec:homogeneous grow into the long list of conditions for an invertible matrix in Chapter 3 and Chapter 7.

Elimination is still how computers solve dense systems: the routines of the LAPACK library that most scientific software calls use it with partial pivoting, arranged in blocks so that the numbers stay in fast memory. Large sparse systems, such as those from the simulation of fluids or structures, are solved by elimination that keeps the zeros or by iterative methods, the subject of C3 Numerical Linear Algebra. Whether elimination with partial pivoting can lose many digits on a matrix that occurs in practice, when its worst case loses all of them, is still not fully explained; Trefethen and Bau discuss what is known [@trefethenbau1997, Lecture 22].

In the Lean library that goes with this book, row reduction is a function that computes, and the theorems of @sec:row-reduction are proved about that function. The module ties the book's rank, the number of pivots, to the rank that Mathlib defines by dimension.

## Other books

Strang [@strang2023, Chapter 2] develops elimination with the column picture and the factorization $A = LU$ from the start, with many pictures. Hefferon [@hefferon2020, Chapter One, Section I] proves the facts of this chapter carefully, with a different proof of the uniqueness of the reduced form, and his book is free to read. Trefethen and Bau [@trefethenbau1997, Lectures 20 to 22] count the operations of elimination and explain its stability for a reader who has finished this volume. Hart [@hart2011] tells the story of the counting board in full, with translations of the problems of the *Nine Chapters*.
