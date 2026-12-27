---
title: Fredholm equations and the Fredholm determinant
---

A system of $n$ linear equations with $n$ unknowns has a number, its determinant, that says if there is exactly one solution. An integral equation $u - \lambda K u = g$ is like a system with infinitely many unknowns, the values $u(x)$. We replace the integral by a sum and get a finite system. As the number of terms grows, the determinants of these systems have a limit. In 1903 Ivar Fredholm wrote down a series for it. The limit is a function $D(\lambda)$ that is holomorphic in the whole plane, and its zeros are the $\lambda$ for which the equation with $g = 0$ has a solution $u \ne 0$.

::: figure fig:fdet-sine {fig=n24-fdet-sine width=0.82}
The function $D(\lambda) = \frac{\sin \sqrt\lambda}{\sqrt\lambda}$ for $-4 \le \lambda \le 100$. It is the determinant of the kernel $\min(x, y) - xy$ on $[0, 1]$. The zeros are $\pi^2, 4\pi^2, 9\pi^2$, and for exactly these $\lambda$ in the picture the equation $-u'' = \lambda u$ with $u(0) = u(1) = 0$ has a solution $u \ne 0$.
:::

Kernels of finite rank come first, since for them the determinant is a polynomial. Then a theorem on kernels like $|x - y|^{-\alpha}$ counts the solutions with no determinant. The central part builds $D(\lambda)$, finds the solution as a quotient as in Cramer's rule, and shows that $D$ also knows the multiplicity of each eigenvalue. The product formula for entire functions of N5 then turns integrals of the kernel into sums over the eigenvalues.

The series for $D(\lambda)$ needs the values $k(x, x)$ on the diagonal. An operator on a Hilbert space has no diagonal. The last two sections define two determinants that need only the operator, and they compare them with Fredholm's.

## Goals

After this chapter you can:

- solve an integral equation with a degenerate kernel, and find its characteristic values from a matrix;
- decide with the transposed equation if an equation with a weakly singular kernel has a solution;
- compute $D(\lambda)$ from the series, from a limit of matrices and from the eigenvalues, and bound its growth;
- write the solution of $u - \lambda K u = g$ as a quotient of two entire functions of $\lambda$;
- read the multiplicity of an eigenvalue from the order of a zero of $D$;
- compute sums such as $\sum \mu_j^n$ over all eigenvalues from integrals of the kernel, and say when $n = 1$ is allowed;
- use the determinant of the identity plus a product of two Hilbert-Schmidt operators, with its rule for products and its derivative.

## Prerequisites

From N7 you need compact operators and their alternative (@prop:fred-ideal, @thm:fred-riesz, @prop:fred-chains, @thm:fred-alternative, @prop:fred-solvability, @thm:fred-spectrum). You also need Schur's test (@prop:bop-schur), the theorem of Riesz and Fréchet (@thm:hilb-riesz-frechet), and Hilbert-Schmidt operators and their kernels (@def:cst-hilbert-schmidt, @prop:cst-hs-compact, @thm:cst-hilbert-schmidt-kernel). In a Hilbert space the inner product $\langle x, y \rangle$ is linear in $y$ and conjugate linear in $x$.

From N5 you need Cauchy's estimates (@thm:cif-estimates), limits of holomorphic functions (@thm:cif-weierstrass), the order of an entire function and Hadamard's theorem on products (@def:ent-order, @thm:ent-hadamard).

From N3 you need the theorems of Arzelà and Ascoli and of Stone and Weierstrass (@thm:asc-arzela-ascoli, @cor:sw-several-variables). From A1 and A2 you need determinants, the coefficients of the characteristic polynomial (@prop:eig-charpoly-coefficients), the method of Gram and Schmidt and the Schur form (@alg:cip-gram-schmidt, @thm:spec-schur).

Functions have complex values, and $\log$ is the natural logarithm. The letter $\lambda$ is the factor in front of $K$, and $\mu$ is an eigenvalue of $K$.
