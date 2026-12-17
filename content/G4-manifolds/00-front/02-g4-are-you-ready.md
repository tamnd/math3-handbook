---
title: Are you ready?
---

This test checks the skills that this book uses from G1 Topology, A2 Advanced Linear Algebra and N2 Multivariable Calculus. It has 15 questions. Do them with a pencil and no computer. Most people need about 60 minutes. The answers are at the back of the book, in @sec:g4-answers, and each answer names the section of G1, A2 or N2 that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1 to 4 are needed for Chapters 1 and 4. Questions 5 to 8 are needed for Chapters 2, 7 and 8. Questions 9 and 10 are needed for Chapters 2 and 3, and questions 11 to 15 for Chapters 8 to 10.

## Topology

1. Glue two copies of the real line at every point except 0: on $\mathbb{R} \times \{0, 1\}$, identify $(x, 0)$ with $(x, 1)$ for each $x \ne 0$. Show that each point of the quotient space has an open neighbourhood homeomorphic to $\mathbb{R}$, but that the quotient space is not Hausdorff.
2. Prove that a compact subset $K$ of a Hausdorff space $X$ is closed in $X$. Then find a compact subset of the space of question 1 that is not closed.
3. Cover $\mathbb{R}$ by the open sets $U_1 = (-\infty, 1)$ and $U_2 = (-1, \infty)$. Find continuous functions $\psi_1, \psi_2 \colon \mathbb{R} \to [0, 1]$ with $\psi_1 + \psi_2 = 1$, with the support of $\psi_1$ in $U_1$ and the support of $\psi_2$ in $U_2$.
4. Show that $\mathbb{R}^n$ is second countable: find a countable base of its topology.

## Multilinear algebra

5. Find the dual basis of the basis $\mathbf{v}_1 = (1, 0)$, $\mathbf{v}_2 = (1, 1)$ of $\mathbb{R}^2$. Write each functional of the dual basis as $(x, y) \mapsto ax + by$.
6. What is the dimension of $\Lambda^2(\mathbb{R}^4)$? Give a basis.
7. On $\mathbb{R}^2$, let $\alpha = dx + 2\, dy$ and $\beta = 3\, dx - dy$. Compute $\alpha \wedge \beta$ as a multiple of $dx \wedge dy$, and compare the factor with a determinant.
8. Let $\omega$ be a bilinear form on $\mathbb{R}^2$ with $\omega(\mathbf{u}, \mathbf{u}) = 0$ for every $\mathbf{u}$. Prove that $\omega(\mathbf{u}, \mathbf{v}) = \omega(\mathbf{e}_1, \mathbf{e}_2)\det[\mathbf{u}\ \mathbf{v}]$, where $[\mathbf{u}\ \mathbf{v}]$ is the matrix with the columns $\mathbf{u}$ and $\mathbf{v}$.

## Derivatives

9. Let $F(x, y) = (x^2 - y^2, 2xy)$. At which points of $\mathbb{R}^2$ does the inverse function theorem give a local inverse of $F$? Is $F$ injective on $\mathbb{R}^2 \setminus \{\mathbf{0}\}$?
10. Show that 6 is a regular value of $f(x, y, z) = x^2 + 2y^2 + 3z^2$. Find the tangent plane of the level set $f = 6$ at the point $(1, 1, 1)$.

## Integrals and forms

11. Compute $\iint_D e^{-(x^2 + y^2)} \, dA$, where $D$ is the unit disk, with polar coordinates.
12. Let $C$ be the circle of radius $r$ about the origin, run once counterclockwise. Compute $\oint_C (x \, dy - y \, dx)$, and say how the answer is tied to the area of the disk.
13. Let $f$ be a function of class $C^2$ on $\mathbb{R}^3$. Prove that $\operatorname{curl} \nabla f = \mathbf{0}$. Which theorem of calculus does the proof use?
14. Let $\omega = y \, dx + z \, dy + x \, dz$ on $\mathbb{R}^3$. Compute $d\omega$, and compare it with the curl of the vector field $(y, z, x)$.
15. Let $S$ be the upper half of the unit sphere, with the normal that points up, and let $\mathbf{F} = (-y, x, 0)$. Compute the flux of $\operatorname{curl} \mathbf{F}$ through $S$ and the line integral of $\mathbf{F}$ along the edge of $S$, and check that they agree.
