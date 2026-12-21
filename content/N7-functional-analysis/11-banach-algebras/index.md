---
title: "Banach algebras and Gelfand theory"
---

Let $f(t) = \sum_{n \in \mathbb{Z}} c_n e^{i n t}$ with $\sum_n |c_n| < \infty$, and suppose that $f(t) \ne 0$ for every real $t$. Then $1/f$ is continuous and has period $2 \pi$. Does its Fourier series also converge absolutely? For $f(t) = 2 + \cos t$ we can compute the answer. The coefficients of $1/f$ decrease like $(2 - \sqrt3)^{|n|}$, and @fig:gelf-opening shows them on a logarithmic scale.

::: figure fig:gelf-opening {fig=n7-gelf-opening width=0.95}
Left: the function $2 + \cos t$ on one period. It lies between $1$ and $3$, so it has no zero. Right: the moduli of the Fourier coefficients of $1 / (2 + \cos t)$ on a logarithmic scale. They lie on a straight line, so they decrease geometrically.
:::

For a general $f$ there is no formula. Wiener proved in 1932 that the answer is always yes, by a long argument with local pieces of $f$. In 1941 Gelfand gave a proof of a few lines. The functions with an absolutely convergent Fourier series form a Banach algebra. The multiplicative functionals on it are the evaluations at the points $t$. An element that no such functional sends to $0$ has an inverse.

This chapter builds that theory. It extends the spectrum of Chapter 8 from operators to the elements of a Banach algebra, and it represents each commutative Banach algebra by continuous functions on a compact space. For the algebras with an involution and the identity $\lVert a^* a \rVert = \lVert a \rVert^2$ the representation is exact. This gives continuous functions of a normal operator, and its square root and polar decomposition.

## Goals

After this chapter you can:

- compute in the Banach algebras $B(X)$, $C(K)$, $\ell^1(\mathbb{Z})$ and the disc algebra, and find inverses with the Neumann series;
- find the spectrum and the spectral radius of an element of a Banach algebra;
- find the characters of a commutative Banach algebra, and identify its character space as a compact space;
- compute the Gelfand transform of $\ell^1(\mathbb{Z})$ and prove Wiener's lemma;
- prove that a commutative C*-algebra with unit is the algebra of all continuous functions on its character space;
- form continuous functions of a normal operator, and compute square roots and polar decompositions.

## Prerequisites

From N3 you need the Neumann series (@prop:cmap-neumann). From A2 you need positive matrices and their square roots (@thm:spec-square-root) and the polar decomposition (@thm:spec-polar). From G1 you need compact Hausdorff spaces and their continuous maps (@thm:tcpt-homeomorphism). From this book you need quotients of Banach spaces (@thm:bsp-quotient-banach) and the spectrum of Chapter 8 (@def:sptr-spectrum, @thm:sptr-nonempty, @thm:sptr-gelfand, @thm:sptr-self-adjoint). You also need the weak-star topology, the Banach-Alaoglu theorem and the Stone-Weierstrass theorem of Chapter 7 (@def:wtop-weak-star, @thm:wtop-alaoglu, @thm:wtop-de-branges).

The scalars are complex, as in Chapter 8. A Banach algebra is written $A$, its elements $a, b, c$, and its unit $1$. We write $z - a$ for $z 1 - a$. The letter $K$ is a compact Hausdorff space, not the operator of the string. The sequences $e_n$ have the entry $1$ at $n$ and $0$ elsewhere, $\mathbb{T}$ is the unit circle and $\mathbb{N} = \{0, 1, 2, \ldots\}$.
