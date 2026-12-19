---
title: Notes
---

## History

H. Weyl proved his inequalities for the eigenvalues of a sum of Hermitian matrices in 1912 [@weyl1912]. O. Toeplitz showed in 1918 that the boundary of the field of values is convex [@toeplitz1918], and F. Hausdorff proved in 1919 that the whole set is convex [@hausdorff1919]. S. Gershgorin published his disc theorem in 1931 [@gershgorin1931].

A. Hoffman and H. Wielandt proved their theorem for normal matrices in 1953 [@hoffman1953], using the theorem of G. Birkhoff on doubly stochastic matrices [@birkhoff1946]. F. Bauer and C. Fike gave their bound in 1960 [@bauerfike1960]. P. Henrici introduced the departure from normality in 1962 and bounded the spectral variation of a nonnormal matrix by it [@henrici1962a]. G. Temple and T. Kato bounded an eigenvalue by the Rayleigh quotient and the residual [@temple1928; @kato1949]. C. Davis and W. Kahan proved the sin theta theorem in 1970 [@davis1970]. J. Wilkinson bounded the distance to a matrix with a multiple eigenvalue by the condition numbers in 1972 [@wilkinson1972].

H.-O. Kreiss proved his matrix theorem in 1962 to study the stability of difference schemes [@kreiss1962]. R. LeVeque and L. N. Trefethen reduced the constant to $2 e n$ [@leveque1984], and M. Spijker proved the bound $e n$ [@spijker1991]. Pseudospectra were found independently by several authors from the 1960s on. Trefethen and Embree tell this story [@trefethen2005].

## Where it goes

Chapter 7 develops the QR algorithm, whose backward stability combines with these bounds. Chapter 10 uses the residual bound for its Ritz values (@prop:arn-residual). Chapter 11 bounds GMRES by the field of values and the pseudospectra. C10 Numerical PDE meets transient growth in the stability of difference schemes.

## Other books

L. N. Trefethen and M. Embree [@trefethen2005] is the standard work on pseudospectra. G. Golub and C. Van Loan [@golubvanloan2013, Chapter 7] cover the perturbation theory of the unsymmetric eigenproblem, and B. Parlett [@parlett1998] the symmetric one. R. Horn and C. Johnson [@hornjohnson2013; @hornjohnson1991] treat Gershgorin's theorem, the Hoffman-Wielandt theorem and the field of values. J. Wilkinson [@wilkinson1965, Chapter 2] is rich in examples.
