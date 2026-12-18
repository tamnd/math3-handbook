---
title: Notes
---

## History

E. Schmidt gave the orthogonalization process that carries his name in 1907, in a study of integral equations, where he made a sequence of functions orthonormal [@schmidt1907]. In 1958 A. Householder triangularized a matrix by reflections [@householder1958], and W. Givens did the same by plane rotations [@givens1958]. G. Golub used Householder reflections to solve least squares problems in 1965, without the normal equations [@golub1965b]. In the same year P. Businger and G. Golub published the program with column pivoting of @sec:qrl-pivoting [@businger1965].

Å. Björck showed in 1967 that modified Gram-Schmidt solves least squares problems accurately, although its $Q$ loses orthogonality in proportion to $\kappa$ [@bjorck1967]. Å. Björck and C. Paige explained this in 1992 by the padded matrix of @thm:qrl-mgs-householder [@bjorckpaige1992]. L. Giraud, J. Langou, M. Rozložník and J. van den Eshof proved the bound $u \kappa^{2}$ for classical Gram-Schmidt, and showed that two passes give orthogonality near $u$ [@giraud2005; @giraud2005b]. P.-Å. Wedin gave the perturbation theory of the pseudoinverse and of least squares behind @thm:qrl-ls-perturbation [@wedin1973].

C. Bischof and C. Van Loan introduced the WY form of a product of reflections in 1987 [@bischofvanloan1987]. R. Schreiber and C. Van Loan gave the compact form @eq:qrl-wy, which stores only the triangular $T$ next to $Y$ [@schreibervanloan1989]. P. Läuchli used the matrix of @exr:qrl-lauchli in 1961 to show the failure of the normal equations [@lauchli1961]. W. Kahan gave the matrix of @def:qrl-kahan-matrix in 1966 [@kahan1966]. T. Chan named the rank-revealing QR factorization in 1987 [@chan1987], and M. Gu and S. Eisenstat gave the strong form with a bound on $R_{11}^{-1} R_{12}$ in 1996 [@gu1996].

## Where it goes

Chapter 5 computes the SVD. It reduces $A$ to bidiagonal form by reflections from the left and from the right, and it does a QR factorization first when $m$ is much larger than $n$. Chapter 7 reduces a matrix to Hessenberg form by reflections and runs the QR algorithm with the rotations of @sec:qrl-givens: the product $R Q$ of @exr:qrl-hessenberg-rq is one unshifted step. Chapter 10 builds orthonormal bases of Krylov subspaces by modified Gram-Schmidt or by classical Gram-Schmidt run twice, and the loss of orthogonality of @sec:qrl-gram-schmidt returns there. Chapter 11 solves the small Hessenberg least squares problem of GMRES by one new rotation at each step.

## Other books

N. Higham [@higham2002, Chapters 19 and 20] proves the stability of Householder QR, Givens QR and modified Gram-Schmidt, and treats the perturbation theory and the methods for least squares. G. Golub and C. Van Loan [@golubvanloan2013, Chapter 5] give the reflections, the rotations, the WY forms, column pivoting and the costs of the methods. L. Trefethen and D. Bau [@trefethenbau1997, Lectures 7 to 11 and 16 to 19] give a short account of QR, the Gram-Schmidt methods, least squares and the stability of Householder QR. Å. Björck [@bjorck1996, Chapters 1 and 2] treats the least squares problem in full, with the augmented system and the analysis of modified Gram-Schmidt.
