---
title: Notes
---

## History

Carl Friedrich Gauss founded the general theory of potentials in a paper that was printed in 1840 [@gauss1840]. For the next steps we follow the history in [@archibald1996]. In 1870 Carl Neumann announced a method for the Dirichlet problem, and he gave the details in a book of 1877. He took the angle under which a piece of the curve is seen from a point. So he had the numbers $2\pi$, $\pi$ and 0 of @lem:layr-gauss, and the jump of the potential with a density. The double layer of a convex curve gives a mean of the boundary values, and Neumann repeated this step. He called it the method of the arithmetic mean. The proof in his book is for a restricted class of convex curves.

Henri Poincaré studied the convergence of Neumann's series for regions that are not convex in a paper of 1897 [@poincare1897]. By the survey [@ando2020] he compares in its last chapters the energies of a field inside and outside. These are the two integrals of @eq:layr-two-energies. The convergence of this series was also a problem for Ivar Fredholm. The operator of the Dirichlet problem is compact, and his theory of 1903 decides when the equation has a solution [@fredholm1903]. Josip Plemelj's book of 1911 treats potential theory with the new tools [@plemelj1911]. The survey names it as the source of the relation $S_0K' = KS_0$.

Torsten Carleman studied the equation for a region with one corner in his dissertation. There the spectrum is no longer a sequence of eigenvalues [@ando2020]. Johann Radon treated the curves of bounded rotation in 1919 [@radon1919]. On Lipschitz curves one has to use $L^2(\Gamma)$, and Gregory Verchota's theorem is from 1984 [@verchota1984].

The eigenvalues of $K$ have a life outside the Dirichlet problem. Lars Ahlfors connected the largest one below $\frac12$ with quasiconformal reflections in the curve in 1952 [@ahlfors1952]. For a smooth curve in the plane the eigenvalues other than $-\frac12$ come in pairs $\pm\lambda$, as in our examples. The survey [@ando2020] explains this and gives sources. Khavinson, Putinar and Shapiro took up Poincaré's idea with the methods of our time [@khavinson2007].

## Where it goes

For a real density $\varphi$ the function $-D\varphi$ is the real part of a Cauchy integral. Chapter 6 studies Cauchy integrals with a principal value, and there the jump relations are the formulas of Sokhotski and Plemelj. Section 7.6 solves the equation $S_0\psi = f$ of the first kind. Chapter 12 proves the convergence of @alg:layr-dirichlet, treats the logarithm in $S_0$, and repairs the values close to the curve.

For Lipschitz regions the maximum norm and the space $L^2(\Gamma)$ behave differently. In 2021 Chandler-Wilde and Spence found Lipschitz curves for which the distance of $K$ from the compact operators in $L^2(\Gamma)$ is at least $\frac12$ [@chandlerwildespence2021]. So there is no simple theorem like Radon's for these curves, although Verchota's theorem says that the equation has a solution.

## Other books

[@kress2014, Chapter 6] is about potential theory, and [@kress2014, Chapter 7] about singular boundary integral equations. [@kellogg1929] is the classical book for potentials in space. Its Chapter 6 has the limits of the potentials at a surface, and its Chapter 11 the integral equations. [@kral1980] is about regions with a very general boundary.

In Mathlib [@mathlib2026], a function that is harmonic on a neighborhood of a set is `InnerProductSpace.HarmonicOnNhd`. For a compact operator, `IsCompactOperator.hasEigenvalue_or_mem_resolventSet` says that a number $\lambda \ne 0$ is an eigenvalue or is in the resolvent set. Mathlib has no closed curves with an inside, no layer potentials and no jump relations. It also has no logarithmic capacity.
