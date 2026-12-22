---
title: Notes
---

## History

Abel gave his great paper on sums of integrals of algebraic functions to the Paris Academy in October 1826. The referees did not report on it while he lived, and it was printed in 1841 [@abel1841]. It shows that a sum of integrals of one algebraic function, taken to the points where a curve meets a second curve that varies, reduces to a fixed number of integrals. @prop:ajac-trace is this result for holomorphic differentials and the curves $f = t$. In his paper on elliptic functions Abel had turned the elliptic integral around and found two periods [@abel1827b], and Jacobi's book of 1829 expanded these inverse functions in theta series [@jacobi1829].

In 1832 Jacobi asked for the inversion of the hyperelliptic integrals and gave Abel's name to them [@jacobi1832]. In 1835 he showed that a function of one variable cannot have three independent periods, and that one must invert two integrals at once and get functions of two variables with four periods [@jacobi1835]. @exr:ajac-jacobi follows this path. Göpel and Rosenhain solved the case of genus $2$ around 1850, and Weierstrass the hyperelliptic case soon after. Riemann treated all algebraic functions in 1857 [@riemann1857]. He cut the surface open, found the bilinear relations and built the theta function of $g$ variables from the periods.

## Where it goes

Chapter 8 shows that each compact Riemann surface is an algebraic curve, so each statement of this chapter is about curves too. Chapter 9 proves the uniformization theorem, which gives a second proof that a surface of genus $1$ is a torus.

In Mathlib [@mathlib2026] we found the lattice of two periods as `PeriodPair.lattice`, the function `PeriodPair.weierstrassP` and its differential equation. We did not find the period matrix of a surface, the Jacobian, Abel's theorem or the inversion theorem there.

## Other books

Forster [@forster1981] proves Abel's theorem with the smooth solutions of @lem:ajac-weak-solution and derives the inversion theorem as we do. Farkas and Kra [@farkaskra1992] cut the surface open and use differentials of the third kind, and they treat Riemann's theorem on the zeros of theta in detail. Miranda [@miranda1995] gives the proofs for algebraic curves. McKean and Moll [@mckeanmoll1997] stay in genus $1$ and connect the periods with modular functions. Mumford's lectures [@mumford1983] start from theta functions.
