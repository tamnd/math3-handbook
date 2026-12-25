---
title: Are you ready?
---

This test checks the skills that this book uses from G4 Manifolds, G5 Algebraic Topology, A9 Lie Algebras, N6 Measure and N7 Functional Analysis. It has 16 questions. Do them with a pencil and no computer. Most people need about 70 minutes. The answers are at the back of the book, in @sec:g12-answers, and each answer names the section that teaches the skill.

If you get 13 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1, 2 and 5 and the Killing form in Question 9 are needed for Chapter 1, and Question 3 for Chapter 2. Questions 4 and 8 are needed for Chapter 3, and Questions 6 and 7 and the surfaces in Question 5 for Chapter 4. Questions 13 and 14 are needed for Chapter 5, the tensor product in Question 9 for Chapter 6, and Questions 15 and 16 for Chapter 7. Questions 10 and 11 are needed for Chapter 8, and Question 12 for Chapter 9.

## Manifolds and Lie groups

1. Describe the matrices of the Lie algebra of $SU(2)$, and find its dimension. Show by a computation that $XY - YX$ lies in it when $X$ and $Y$ do. What is the dimension of $SU(3)$?
2. Let $H = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$ and $N = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$. Compute $e^{sH}e^{tN}$ and $e^{sH + tN}$ for $s \ne 0$. Are they equal for $s = t = 1$? Which bracket explains the answer?
3. Find all smooth homomorphisms $F \colon U(1) \to U(1)$. For each of them find the number of points in $F^{-1}(z)$ and the degree of $F$.
4. The group $SU(3)$ acts on the unit sphere $S^5$ of $\mathbb{C}^3$. Which subgroup fixes $e_3$? Show that the action is transitive. What does the theorem on homogeneous spaces say, and what does it say about the dimensions?
5. On $\mathbb{R}^3$ let $X = \partial_x - \frac{y}{2} \, \partial_z$, $Y = \partial_y + \frac{x}{2} \, \partial_z$ and $Z = \partial_z$. Compute $[X, Y]$ and $[X, Z]$. Is there a surface through the origin that is tangent to $X$ and $Y$ at each of its points? Is there one for $X$ and $Z$?

## The fundamental group and coverings

6. Find the fundamental groups of $S^1 \times S^3$ and of $\mathbb{R}P^3$, and the universal cover of each. How many connected coverings with two sheets does each of the two spaces have, up to isomorphism?
7. Let $p \colon S^3 \to \mathbb{R}P^3$ be the covering that identifies $x$ with $-x$. Is there a continuous map $f \colon \mathbb{R}P^3 \to S^3$ for which $p \circ f$ is the identity? Does each continuous map $S^2 \to \mathbb{R}P^3$ lift to $S^3$?
8. Let $f \colon S^1 \times S^1 \to S^1$ be the map $f(z, w) = z^2w^3$. Which homomorphism does it induce on the fundamental groups? Is this homomorphism onto, and what is its kernel?

## Semisimple Lie algebras

9. Let $h, e, f$ be the usual basis of $\mathfrak{sl}(2, \mathbb{C})$, with $[h, e] = 2e$, $[h, f] = -2f$ and $[e, f] = h$. Compute $\kappa(h, h)$ and $\kappa(e, f)$ for the Killing form $\kappa$. Which sign does $\kappa$ have on the real multiples of $ih$, and which on those of $e - f$? How does the tensor product of the irreducible modules of dimensions 2 and 3 split?
10. Let $\mathfrak{h}$ be the algebra of the diagonal matrices $\operatorname{diag}(a_1, a_2, a_3)$ with trace 0. Find the roots of $\mathfrak{sl}(3, \mathbb{C})$ with respect to $\mathfrak{h}$ and their root spaces. Which element of $\mathfrak{h}$ is the coroot of $\alpha = a_1 - a_2$? Which value does the root $a_2 - a_3$ have on it?
11. How does the reflection $s_\alpha$ of the root $\alpha = a_1 - a_2$ of Question 10 act on $\operatorname{diag}(a_1, a_2, a_3)$? Which group do the reflections of all the roots generate? Into how many chambers do the roots cut the real plane $a_1 + a_2 + a_3 = 0$, and how many elements of the group take one given chamber to another?
12. The highest weight $\lambda$ of an irreducible module of $\mathfrak{sl}(3, \mathbb{C})$ has the values $p$ and $q$ on the coroots of $a_1 - a_2$ and $a_2 - a_3$. Find the dimension of the module by Weyl's formula. Compute it for $(p, q) = (1, 0)$, $(1, 1)$ and $(3, 0)$. Which module is the second one?

## Measures and compact operators

13. For a Borel set $A \subset (0, \infty)$ let $\mu(A) = \int_A dx/x$. Show that $\mu(cA) = \mu(A)$ for each $c > 0$. What is $\mu([a, b])$? What is the name of such a measure?
14. Let $f$ and $g$ be continuous functions with compact support on $(0, \infty)$. Show that
$$ \int_0^\infty \int_0^\infty f(xy) \, g(y) \, \frac{dx}{x} \, \frac{dy}{y} = \int_0^\infty f(x) \, \frac{dx}{x} \int_0^\infty g(y) \, \frac{dy}{y} , $$
and that the order of the two integrals on the left does not matter. Which theorem do you use?
15. On $L^2(0, 2\pi)$ let $(Kf)(s) = \frac{1}{2\pi}\int_0^{2\pi} (1 + 2\cos(s - t)) f(t) \, dt$. Why is $K$ compact and self-adjoint? Find all its eigenvalues and the dimensions of the eigenspaces for the eigenvalues that are not 0.
16. Let $T$ be a compact self-adjoint operator on a Hilbert space and let $E$ be its eigenspace for an eigenvalue $\lambda \ne 0$. Why does $E$ have finite dimension? Let $S$ be a bounded operator with $ST = TS$. Show that $S(E) \subseteq E$.
