---
title: Notes
---

## History

E. Beltrami and C. Jordan found the SVD in 1873 and 1874 [@beltrami1873; @jordan1874]. C. Eckart and G. Young proved the approximation theorem for matrices in 1936 [@eckart1936], and L. Mirsky extended it to all unitarily invariant norms in 1960 [@mirsky1960]. G. Stewart tells the early story [@stewart1993].

G. Golub and W. Kahan reduced a matrix to bidiagonal form in 1965 [@golub1965]. G. Golub and C. Reinsch published the implicit QR step on the bidiagonal matrix in 1970 [@golub1970]. T. Chan proposed the QR factorization first for tall matrices in 1982 [@chan1982]. J. Demmel and W. Kahan proved the relative accuracy of the bidiagonal singular values and gave the zero-shift step in 1990 [@demmel1990]. P.-Å. Wedin bounded the change of the singular subspaces [@wedin1972].

A. Tikhonov introduced his regularization in 1963 [@tikhonov1963], and A. Hoerl and R. Kennard gave the same method to statistics as ridge regression [@hoerl1970]. P. C. Hansen named the discrete Picard condition [@hansen1990] and proposed the corner of the L-curve [@hansen1992]. K. Pearson fitted lines by perpendicular distances in 1901 [@pearson1901]. G. Golub and C. Van Loan analyzed total least squares by the SVD in 1980 [@golubvanloan1980]. N. Halko, P.-G. Martinsson and J. Tropp analyzed the randomized SVD [@halko2011].

## Where it goes

Chapter 6 derives the Frobenius case of Mirsky's theorem from the Hoffman-Wielandt theorem. Chapter 7 develops the QR algorithm, of which the Golub-Reinsch step is a variant. Chapter 12 builds LSQR, an iterative method for large least squares problems, on Golub-Kahan bidiagonalization started from $b$. For ill-posed problems the number of steps acts as a regularization parameter, as $\lambda$ does here.

## Other books

G. Golub and C. Van Loan [@golubvanloan2013, Chapter 8] give the Golub-Kahan reduction, the Golub-Reinsch algorithm and the Jacobi SVD. L. Trefethen and D. Bau [@trefethenbau1997, Lectures 4, 5 and 31] give a short account. P. C. Hansen [@hansen2010] treats ill-posed problems and regularization with many examples. S. Van Huffel and J. Vandewalle [@vanhuffel1991] cover total least squares.
