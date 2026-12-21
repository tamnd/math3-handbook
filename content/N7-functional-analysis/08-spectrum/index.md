---
title: "Adjoints and the spectrum of a bounded operator"
---

A square matrix $A$ is invertible exactly when $A x = 0$ only for $x = 0$. So $z - A$ is invertible for all complex numbers $z$ except the finitely many eigenvalues of $A$. For an operator $T$ on an infinite-dimensional space, $z - T$ can be one to one and still have no bounded inverse. The set of the numbers $z$ for which $z - T$ has no bounded inverse is the spectrum of $T$. @fig:sptr-opening draws it for the four operators of Chapter 3.

::: figure fig:sptr-opening {fig=n7-sptr-opening width=0.95}
The spectra of the four operators of Chapter 3 in the complex plane, with the unit circle as a guide. The right shift $S$ on $\ell^2$: the closed unit disc. The multiplication $M$ on $L^2[0, 1]$: the segment $[0, 1]$. The Volterra operator $V$: the point $0$. The operator $K$ of the string: the points $1/(n^2 \pi^2)$ for $n = 1, 2, \ldots$, and their limit $0$.
:::

The three operators $S$, $M$ and $V$ have no eigenvalues, but each of them has a spectrum that is not empty. The spectrum of a bounded operator on a complex Banach space $X \ne \{0\}$ is a compact set that is not empty, and its largest modulus is the limit of $\lVert T^n \rVert^{1/n}$. On a Hilbert space the adjoint $T^*$ adds more structure. A self-adjoint operator has a real spectrum, between the least and the greatest value of $\langle x, T x \rangle$ on the unit sphere.

## Goals

After this chapter you can:

- construct the adjoint of a bounded operator on a Hilbert space and on a Banach space, and compute it for the operators of Chapter 3;
- find the spectrum of an operator, and split it into the point, continuous and residual spectrum;
- prove that the spectrum is compact and not empty, with the resolvent identity and the mean values of the resolvent on circles;
- compute the spectral radius by Gelfand's formula, and find the spectrum of a polynomial in $T$;
- locate the spectrum of a self-adjoint or normal operator with the numerical range;
- describe the shift as the multiplication by $z$ on the Hardy space, and split a bounded holomorphic function by its Blaschke product.

## Prerequisites

From A2 you need the adjoint of a matrix (@thm:cip-adjoint-exists), self-adjoint and normal matrices (@thm:cip-self-adjoint-real, @def:spec-normal) and Gelfand's formula for matrices (@thm:man-gelfand). From N2 you need Green's theorem (@thm:green-general), and from N3 the Neumann series (@prop:cmap-neumann, @cor:cmap-invertible-open). From N5 you need Liouville's theorem (@thm:cif-liouville) and the Blaschke products (@thm:ent-blaschke-condition). From the earlier chapters you need the Riesz-Fréchet theorem (@thm:hilb-riesz-frechet), the four operators of Chapter 3 (@sec:bop-examples), the norming functionals of Chapter 4 (@thm:hahn-norming) and the bounded inverse theorem (@thm:omap-bounded-inverse).

From this chapter on the scalars are complex. The spaces $L^2[0, 1]$ and $\ell^p$ now hold complex functions and sequences, and $V$, $S$, $M$ and $K$ act on them by the same formulas. The results of Chapters 3 to 5 hold for complex scalars with the same proofs. For the Hahn-Banach theorem the complex form is @thm:hahn-complex, and the complex form of @thm:hahn-norming is @exr:hahn-complex-real. The inner product $\langle x, y \rangle$ is linear in $y$ and conjugate linear in $x$, as in A2. A Banach space $X$ is complex and $X \ne \{0\}$, and $I$ is the identity on $X$. We write $z - T$ for $z I - T$.
