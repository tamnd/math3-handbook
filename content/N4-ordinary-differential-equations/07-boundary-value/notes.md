---
title: Notes
---

## History

George Green, a miller in Nottingham who had little schooling, printed his essay on electricity and magnetism in 1828 at his own cost [@green1828]. It introduced the word potential, and it proved the three-dimensional form of Lagrange's identity @eq:bvp-lagrange. In Article 5 of the essay he takes a closed conducting surface connected to the earth and a unit charge at a point $p$ inside. The total potential $U$ of the charge and of the electricity it induces on the surface vanishes on the surface and behaves like $1/r$ near $p$. With his identity Green then writes the potential inside the surface, for given values on the surface, as an integral of these values against the density that the unit charge induces. This $U$ is the Green's function of the Laplace equation, and @exr:bvp-green-paper works out the one-dimensional case. The essay was little read until William Thomson found it in 1845.

In 1836 the first volume of Liouville's new journal printed two memoirs that made boundary value problems for linear equations of second order a subject of their own. Charles Sturm studied the zeros, the changes of sign and the maxima of the solutions directly from the equation, without solving it [@sturm1836]. Joseph Liouville expanded an arbitrary function in the solutions of such an equation that meet a condition at each end of a bar, as the sine series of @sec:bvp-eigen does for the simplest equation [@liouville1836]. Chapter 8 tells this story and proves their theorems.

The alternative of @thm:bvp-alternative carries the name of Ivar Fredholm, who proved it in 1903 for integral equations with a continuous kernel. The link between boundary value problems and integral equations with the kernel $G$ was a main motive for that theory, and Hilbert built on it his theory of eigenfunction expansions.

For nonlinear problems, Émile Picard used successive approximations with the Green's function at the end of the nineteenth century, as in @thm:bvp-nonlinear. In 1914 G. Bratu [@bratu1914] solved $y'' + \lambda e^y = 0$ with zero end values by a first integral. He found two solutions below a critical value of $\lambda$, one at it and none above, with the number $1.8745$ of @exr:bvp-bratu-paper. The problem returned in the theory of combustion, and it is a standard test for numerical methods.

Finite differences for boundary value problems go back to the early days of numerical analysis, and the error bound of @thm:bvp-finite-difference by a discrete maximum principle became the model for many later proofs.

## Where it goes

Chapter 8 studies the eigenvalue problem $-(P y')' + Q y = \lambda w y$ with separated conditions. The Green's function of @prop:bvp-green-symmetric turns it into the eigenvalue problem of a compact symmetric integral operator. This gives infinitely many eigenvalues, an orthogonal system of eigenfunctions and the expansion of each function in them. Sturm's comparison theorems count the zeros of the eigenfunctions, as @fig:bvp-eigenfunctions suggests.

N7 proves the spectral theorem for compact self-adjoint operators, which Chapter 8 uses in a concrete form. N8 treats the Fourier series of @sec:bvp-eigen in their own right, with the convergence that is only assumed here. N9 separates the heat, wave and Laplace equations, which leads to the boundary value problems of this chapter, and it constructs Green's functions in the plane and in space. C1 treats tridiagonal and banded systems and the methods for stiff and unstable problems that @pit:bvp-shooting-unstable calls for.

## Other books

[@teschl2012, Chapter 5] treats boundary value problems in the setting of compact symmetric operators, with Sturm-Liouville equations, oscillation theory and periodic problems. [@ascherbook1995] is the standard book on the numerical solution. Its Chapter 3 gives the theory of boundary value problems with Green's functions and conditioning, Chapter 4 treats shooting and multiple shooting, and Chapter 8 the nonlinear systems that the methods produce.

Mathlib has no boundary value problems and no Green's functions. The integrals of @exr:bvp-lean use `intervalIntegral` with `integral_id`, `intervalIntegral.integral_div`, `intervalIntegral.integral_sub` and `intervalIntegral.integral_const` [@mathlib2026].
