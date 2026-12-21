---
title: The characters of A5
---

## The characters of A5 {#sec:chor-a5-link link=A5}

This section links the chapter to A5, and the rest of the book does not depend on it.

A5, Chapter 6, calls a homomorphism $\lambda: G \to F^{\times}$ from a group to the nonzero elements of a field a character of $G$. For a finite group and $F = \mathbb{C}$, these are the linear characters of @def:rgal-linear-character, the characters of degree $1$ in the sense of this chapter. They are the irreducible characters of abelian groups, by @thm:rgal-abelian-degree-one. The characters of higher degree are not homomorphisms, and Frobenius kept the old name for the new functions.

A5 proves the independence of characters (Dedekind, Artin): distinct homomorphisms $\lambda_1, \dots, \lambda_k: G \to F^{\times}$ are linearly independent as functions on $G$. Here is the proof. Suppose they are dependent. Among the nontrivial relations choose one with the fewest nonzero coefficients, and number the $\lambda_i$ so that it is $\sum_{i \le r} c_i\lambda_i = 0$ with all $c_i \ne 0$. Then $r \ge 2$, since $\lambda_1(1) = 1$. Choose $h$ with $\lambda_1(h) \ne \lambda_2(h)$. Evaluate the relation at $hg$, and subtract $\lambda_1(h)$ times the relation at $g$. This gives $\sum_{2 \le i \le r}c_i(\lambda_i(h) - \lambda_1(h))\lambda_i(g) = 0$ for all $g$. It is a shorter relation, and its coefficient at $\lambda_2$ is not $0$, which is a contradiction.

For a finite group over $\mathbb{C}$, @thm:chor-orthogonality gives a second proof: distinct linear characters are distinct irreducible characters, so they are orthonormal. The first proof needs no finiteness and works over every field, which A5 needs for field automorphisms. The second proof gives more: it extends to the characters of higher degree, which are not homomorphisms.

Characters were born from a determinant. Dedekind took a variable $x_g$ for each $g \in G$ and formed the group determinant $\det(x_{gh^{-1}})_{g, h}$. For an abelian group it is the product of the linear forms $\sum_g \lambda(g)x_g$ over the linear characters $\lambda$. For $S_3$ he found factors that do not split into linear forms, and in 1896 he passed the problem to Frobenius. @exr:chor-group-determinant follows the answer of Frobenius: each irreducible representation gives a factor, raised to the power of its degree.

For $C_2 = \{1, s\}$ the group determinant is
$$ \det\begin{pmatrix} x_1 & x_s \\ x_s & x_1 \end{pmatrix} = x_1^2 - x_s^2 = (x_1 + x_s)(x_1 - x_s), $$
one factor for each linear character. For $C_3 = \{1, r, r^2\}$ the matrix is circulant, and the determinant $x_1^3 + x_r^3 + x_{r^2}^3 - 3x_1x_rx_{r^2}$ is the product of the three forms $x_1 + \lambda(r)x_r + \lambda(r)^2x_{r^2}$ with $\lambda(r) = 1, \omega, \omega^2$. For $S_3$ the determinant has the degree $6$. By @exr:chor-group-determinant it is the product of two linear forms, from $1$ and $\operatorname{sgn}$, and the square of a form of degree $2$, from the plane.
