---
title: Notes
---

## History

O. Perron proved his theorem for positive matrices in 1907, in a study of continued fractions [@perron1907]. G. Frobenius extended it to irreducible nonnegative matrices in 1912 and found the form of the periodic case [@frobenius1912]. The proof of @sec:man-perron-frobenius, with the function $r(x)$, follows L. Collatz [@collatz1942] and H. Wielandt [@wielandt1950]. A. Markov introduced his chains in 1906, and E. Seneta's book [@seneta2006] tells how the two lines met.

S. Gershgorin published his discs in 1931 [@gershgorin1931]. The invertibility of a strictly diagonally dominant matrix is older; it is often called the theorem of Lévy and Desplanques, after papers of the 1880s. F. Bauer and C. Fike proved their bound in 1960 [@bauerfike1960], at the time when computers made the question of moving eigenvalues practical. H. Weyl proved his inequalities in 1912, in a paper on the eigenvalues of differential equations [@weyl1912]. E. Fischer gave the min-max form in 1905 [@fischer1905], and R. Courant used it for differential operators in 1920 [@courant1920]. The analysis of rounding errors and the condition number grew from the work of A. Turing and J. von Neumann in the 1940s and of J. Wilkinson after them; N. Higham's book [@higham2002] is the standard account.

## Where it goes

Chapter 14 uses the bounds of @sec:man-perturbation to judge algorithms, and the interlacing of @cor:man-interlacing to explain the Lanczos method. In N2 and in functional analysis the spectral radius and the Neumann series of @prop:man-neumann work for bounded operators on Banach spaces, and @thm:man-gelfand becomes a theorem of Banach algebras. The Perron vector of a large link matrix is the PageRank of web pages. In population models the Perron root of a Leslie matrix is the growth rate. The spectral gap of @sec:man-markov is the start of the theory of expander graphs and of mixing times [@levin2017]. @exr:man-huang shows how far a short interlacing argument can reach.

## Other books

R. Horn and C. Johnson's *Matrix Analysis* [@hornjohnson2013] is the standard reference for all of this chapter and much more. Higham [@higham2002] treats the errors of computation in depth. Seneta [@seneta2006] covers nonnegative matrices and Markov chains together, with the history.
