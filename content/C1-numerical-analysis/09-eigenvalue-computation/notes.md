---
title: Notes
---

## History

C. G. J. Jacobi computed the eigenvalues of a symmetric matrix from the theory of the planets in 1846 with plane rotations [@jacobi1846], the first method of this chapter in time. R. von Mises and H. Pollaczek-Geiringer described the power method in 1929, in a paper on practical methods for equations [@misespollaczek1929]. Inverse iteration and the Rayleigh quotient were used in the 1940s and 1950s, and A. M. Ostrowski proved the cubic rate of the Rayleigh quotient iteration for symmetric matrices in a series of papers that began in 1957 [@ostrowski1957]. F. L. Bauer and C. T. Fike gave their bound for the eigenvalues of a perturbed matrix in 1960 [@bauerfike1960].

A. S. Householder showed in 1958 how reflections triangularize a matrix [@householder1958], and the same reflections reduce a symmetric matrix to tridiagonal form, after which the Sturm count and bisection find its eigenvalues. J. G. F. Francis in England [@francis1961; @francis1962] and V. N. Kublanovskaya in the Soviet Union [@kublanovskaya1962] found the QR algorithm independently around 1960. It replaced the LR algorithm of H. Rutishauser, which used triangular factors and could fail. Francis also gave the implicit double shift. J. H. Wilkinson analysed all these methods in his book of 1965 [@wilkinson1965], and in 1968 he proved that the QR algorithm with his shift always converges on a symmetric tridiagonal matrix [@wilkinson1968].

I. J. Good introduced the colleague matrix in 1961 [@good1961], and G. H. Golub and J. H. Welsch computed Gauss rules from eigenvalues in 1969 [@golub1969]. A. Edelman and H. Murakami showed in 1995 that roots from the companion matrix are backward stable in the coefficients [@edelmanmurakami1995].

## Where it goes

The volume C3, Numerical Linear Algebra, treats the eigenvalue problem in full. It proves the implicit QR step, and gives divide and conquer and other fast methods for symmetric tridiagonal matrices and the singular value decomposition by the method of Golub and Kahan. Its Lanczos and Arnoldi methods find a few eigenvalues of a large sparse matrix from the Krylov spaces of Chapter 8. Chapter 12 uses the eigenvalues of the Jacobian matrix to decide whether a system of differential equations is stiff.

## Other books

Parlett [@parlett1998] is the standard text on the symmetric problem, with full proofs on the Rayleigh quotient iteration, QR and bisection. Wilkinson [@wilkinson1965] remains the source for the error analysis of all the classical methods. Trefethen and Bau [@trefethenbau1997] give a short and clear account in their Lectures 24 to 31, and Golub and Van Loan [@golubvanloan2013] give the algorithms with their costs.
