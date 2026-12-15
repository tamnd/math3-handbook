---
title: Notes
---

## History

Karl Weierstrass found the invariants first. In 1868 he studied a pencil $xB - A$ of bilinear forms with $\det B \neq 0$ over the complex numbers [@weierstrass1868]. He took the gcd $D_j$ of the $j \times j$ minors of $xB - A$ and split the quotients $D_j / D_{j-1}$ into powers of linear factors, the elementary divisors. He proved that two such pencils are equivalent exactly when they have the same elementary divisors. For $B = I$ the elementary divisors are the polynomials $(x - \lambda)^k$, one for each block $J_k(\lambda)$, but Weierstrass wrote no normal form.

Camille Jordan wrote the normal form in 1870, in his treatise on groups of substitutions [@jordan1870]. He worked with linear substitutions of the variables modulo a prime $p$, so over $\mathbb{F}_p$, and he added roots of polynomials to $\mathbb{F}_p$ where he needed them. He split the variables into groups, and on each group the substitution had the shape of a block $J_k(\lambda)$. His work was independent of the work of Weierstrass.

In 1874 the two lines met in a public dispute between Jordan and Leopold Kronecker [@brechenmacher2007]. Kronecker said that a canonical form is only useful when its invariants can be computed with rational operations from the coefficients, as the gcds of minors can. Jordan's form needs the roots of the characteristic polynomial. Jordan said that his form was simpler, and that it showed the structure at once. Both views are still in use. The invariant factors and the rational canonical form of Chapter 7 compute over each field. The Jordan form shows the structure when the characteristic polynomial splits.

The dot diagram of @sec:jor-nilpotent is the Young diagram of a partition, and the count of @cor:jor-nilpotent-classes connects the Jordan form with the theory of partitions. Gene Golub and James Wilkinson explained in 1976 why the Jordan form cannot be computed in floating point, and what a numerical program can compute instead [@golubwilkinson1976].

## Where it goes

Chapter 7 drops the assumption that $\chi_T$ splits. It reads $V$ as a module over $F[x]$ and finds the rational canonical form over each field, with the invariant factors of Weierstrass. The Smith form computes them with gcds of minors, as in @exr:jor-dispute, and the elementary divisors give back the Jordan form when $\chi_T$ splits. Chapter 9 gives the Schur form, the triangular form that a program can compute in a stable way, and it replaces the Jordan form in numerical work. In D1, Chapter 6, a linear recurrence with a repeated root $\lambda$ of multiplicity $k$ has the solutions $n^j \lambda^n$ for $j < k$. They span the same space as the entries $\binom{n}{j} \lambda^{n-j}$ of $J_k(\lambda)^n$ in @prop:jor-power. The functions $t^j e^{\lambda t}$ of @thm:jor-exp-block solve the linear differential equations with constant coefficients and repeated roots.

## Other books

[@axler2024, Chapter 8] proves the Jordan form from generalized eigenvectors and nilpotent operators, as this chapter does, with no determinants. [@hoffmankunze1971, Chapter 7] gets the Jordan form from the rational form and the cyclic decomposition. [@hornjohnson2013, Chapter 3] proves the Jordan form for complex matrices, counts the blocks with the ranks of powers, and gives the real Jordan form in Section 3.4. [@roman2008, Chapter 8] treats the Jordan form in the language of modules. [@golubwilkinson1976] gives a full account of the numerical problem.
