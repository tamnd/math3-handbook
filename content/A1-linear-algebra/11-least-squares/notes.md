---
title: Notes
---

## History

Adrien-Marie Legendre published the method in 1805, in an appendix to a book on the orbits of comets, and gave it its name, "méthode des moindres quarrés" [@legendre1805]. He presented it as a rule to settle a system with more equations than unknowns, wrote the normal equations, and noted that for one unknown the rule gives the mean. Carl Friedrich Gauss published the method in 1809 in his book on the motion of the planets [@gauss1809]. There he wrote that he had used it since 1795. He also gave it a reason in probability: if the errors of measurement follow the law that we now call normal, least squares gives the most probable values of the unknowns. Legendre protested against the claim of priority. Stephen Stigler [@stigler1981] studies the evidence and concludes that Gauss probably used the method before 1805, but that Legendre was the first to publish it and to show how useful it is.

The best known use came early. Giuseppe Piazzi found the dwarf planet Ceres on 1 January 1801 and followed it for about six weeks, over a small arc of its orbit, until it disappeared in the light of the Sun. Gauss computed an orbit from these few observations, and astronomers found Ceres again at the end of 1801 close to where he predicted it. His method for the orbit is more than least squares, but the fit of a model to more observations than unknowns is at its center. @fig:orbit-fit uses simulated observations, not those of Piazzi.

Fourier series come from Joseph Fourier's work on heat in the first decades of the nineteenth century. The discrete form of @sec:approximation, with sums over samples in place of integrals, is the form that computers use. The fast Fourier transform computes all the coefficients of $N$ samples with about $N\log_2 N$ operations in place of $N^2$.

The numerical side came much later. Peter Läuchli gave his matrix in 1961 to show the loss of accuracy in the normal equations. Gene Golub showed in 1965 how to solve least squares problems with Householder reflections, and that method, with its analysis of errors, became the standard one [@bjorck1996]. The bound of @prop:lsq-sensitivity with a change in $\mathbf{b}$ only is the simple part of the theory. The full theory, with changes in $A$ and the term $\kappa(A)^2\tan\theta$, is in [@higham2002, Chapter 20].

## Where it goes

Chapter 12 shows that $A^{\mathsf T}A$ is symmetric and positive semidefinite, and positive definite exactly when the columns of $A$ are independent. That chapter also gives the Cholesky factorization, the fast way to solve the normal equations when $\kappa(A)$ is small. Chapter 13 gives the singular value decomposition. With it, the condition number of @sec:conditioning gets its definition, $\kappa(A^{\mathsf T}A) = \kappa(A)^2$ gets its proof, and the pseudoinverse gives the least squares solution of least length when the columns of $A$ are dependent, as in @ex:lsq-normal-dependent.

In statistics, the regression line and the polynomial fit are linear regression. The volume on statistics adds a model of the errors, and proves that under simple assumptions least squares gives the unbiased linear estimates of least variance. The volumes on numerical analysis and numerical linear algebra study the algorithms of @sec:least-squares-qr for large and sparse matrices. The volume on optimization treats least squares problems with constraints and models that are not linear in the unknowns, such as the true distance to a circle in @sec:fitting. Analysis continues @sec:approximation with Fourier series of functions and their convergence.

## Other books

[@strang2023, Chapter 4] treats least squares as a projection, with the regression line and many pictures. [@trefethenbau1997, Lectures 11 and 18] solves least squares problems by QR and by the singular value decomposition and analyzes their conditioning with the angle $\theta$ of @sec:conditioning. [@bjorck1996] is the reference work on numerical methods for least squares, with weighted, constrained and sparse problems. [@huber1981] studies estimates that are less sensitive to outliers than least squares, such as the least absolute deviations of @ex:lsq-other-measures.
