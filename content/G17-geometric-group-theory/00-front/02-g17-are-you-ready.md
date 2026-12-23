---
title: Are you ready?
---

This test checks the skills that this book uses from A3 Groups, G3 Curves and Surfaces, G5 Algebraic Topology and N7 Functional Analysis. It has 15 questions. Do them with a pencil and no computer. Most people need about 60 minutes. The answers are at the back of the book, in @sec:g17-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1, 2, 3, 7 and 10 are needed for Chapter 1, and Questions 4, 5, 6, 8 and 11 for Chapter 2. Questions 13 and 15 are needed for Chapter 3, Question 9 for Chapter 6, and Questions 12 and 14 for Chapter 8.

## Groups

1. Let $F$ be the free group on $a$ and $b$. Find the reduced word of $abb^{-1}a^{-1}bab^{-1}$. Is this element equal to $a$, and is it conjugate to $a$? How many reduced words of length 3 are there?
2. Let $G$ be the group with the presentation $\langle a, t \mid tat^{-1} = a^2 \rangle$. Show that there is a homomorphism from $G$ to the group of the bijective maps of $\mathbb{R}$ that sends $a$ to $x \mapsto x + 1$ and $t$ to $x \mapsto 2x$. Is $G$ abelian? Is $a$ of finite order?
3. Let $x = \begin{pmatrix} 1 & 1 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}$ and $y = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{pmatrix}$, and let $H$ be the group that they generate. Compute $z = xyx^{-1}y^{-1}$. Show that $z$ commutes with $x$ and with $y$. What does this say about the lower central series of $H$?

## The hyperbolic plane

4. In the half-plane model with the metric $(dx^2 + dy^2)/y^2$, what are the geodesics? Find the distance between $i$ and $4i$.
5. A convex polygon with 8 sides in the hyperbolic plane has the angle $\pi/4$ at each corner. Find its area.
6. Show that $z \mapsto z + 1$ is an isometry of the half-plane model. Show that it moves some points by a distance less than each given positive number. Is there a point that it moves by the least distance?

## The fundamental group and coverings

7. Let $X$ be a bouquet of two circles. Draw a connected covering space of $X$ with two sheets. What is its fundamental group? How many free generators has a subgroup of index 5 in the free group of rank 2?
8. Let $a(x, y) = (x + 1, -y)$ and $b(x, y) = (x, y + 1)$ on $\mathbb{R}^2$, and let $G$ be the group that they generate. Compute $aba^{-1}$. Which surface is $\mathbb{R}^2/G$, and what is its fundamental group? Find a subgroup of index 2 in $G$ that is a copy of $\mathbb{Z}^2$.
9. A space is glued from an annulus and two circles. One end of the annulus winds twice around the first circle, and the other end winds three times around the second one. Find its fundamental group. Show that this group is not abelian.
10. Glue a disc to a circle by the map $z \mapsto z^3$. What is the fundamental group of this space? Describe its universal cover: how many vertices, edges and discs has it?
11. What is the Euler characteristic of the closed oriented surface of genus $g$? A connected covering space with 3 sheets of the surface of genus 2 is a closed oriented surface. Find its genus.

## Hilbert spaces and operators

12. Let $U$ be a unitary operator on a Hilbert space $\mathcal{H}$, and let $V$ be the set of all $v$ with $Uv = v$. Show that $V$ is a closed subspace, and that $U$ maps the orthogonal complement of $V$ into itself.
13. On $\ell^2(\mathbb{Z})$ let $(Af)(n) = \tfrac{1}{2}(f(n - 1) + f(n + 1))$. Show that $A$ is self-adjoint and that its norm is 1. Is there a function $f \ne 0$ in $\ell^2(\mathbb{Z})$ with $Af = f$?
14. Let $e_1, e_2, \dots$ be an orthonormal sequence in a Hilbert space. Show that it converges weakly to 0, and that it does not converge in norm. Find convex combinations of the $e_k$ that converge to 0 in norm.
15. Let $T$ be a bounded self-adjoint operator on a Hilbert space with $\langle Tx, x \rangle \ge 0$ for each $x$, and let $R$ be its positive square root. Show that $Rx = 0$ exactly if $Tx = 0$. Show that $\lVert Rx \rVert^2 = \langle Tx, x \rangle$.
