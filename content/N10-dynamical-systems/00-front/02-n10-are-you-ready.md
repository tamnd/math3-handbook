---
title: Are you ready?
---

This test checks the skills that this book uses from N1 Calculus, N2 Multivariable Calculus, N3 Real Analysis, N4 Ordinary Differential Equations, G1 Topology, A1 Linear Algebra and A2 Advanced Linear Algebra. It has 15 questions. Do them with a pencil and no computer. Most people need about 45 minutes. The answers are at the back of the book, in @sec:n10-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1 to 4 are needed from Chapter 1 on. Questions 5 to 7 are needed for Chapters 8 to 10 and 13. Questions 8 to 11 are needed for Chapters 2, 3, 4, 8 and 12. Questions 12 to 15 are needed for Chapters 1 to 5.

## Iteration and derivatives

1. Let $x_{n+1} = \frac{1}{2}\left(x_n + \frac{2}{x_n}\right)$ with $x_0 = 1$. Compute $x_1$ and $x_2$. Show that if the sequence has a positive limit, the limit is $\sqrt{2}$.
2. Show that $g(x) = \cos x$ maps $[0, 1]$ into itself and that $|g'(x)| \le \sin 1 < 1$ there. What does the contraction mapping principle then say about the equation $\cos x = x$?
3. Let $f(x) = x^3 - x$. Show that $|f(x) - f(y)| \le 2|x - y|$ for all $x$ and $y$ in $[-1, 1]$.
4. Let $F(x, y) = (x + y^2, \, y + x^2)$. Why does $F$ have a differentiable inverse near $(0, 0)$?

## Compact sets and sequences

5. Is $\frac{1}{4}$ in the middle-thirds Cantor set? Write its expansion in base 3.
6. Let $X$ be a compact metric space and $f \colon X \to X$ a continuous map. Show that $f(X)$ is compact and that the set of fixed points $\{x : f(x) = x\}$ is closed.
7. Give the set $\{0, 1\}^{\mathbb{N}}$ of sequences $s = (s_0, s_1, \ldots)$ the product topology, with $\{0, 1\}$ discrete. Is the set of sequences with $s_0 = 0$ open? Is it closed?

## Matrices

8. Find the eigenvalues of $A = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$. Show that one of them is greater than 1 and the other lies between 0 and 1.
9. Let $J = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$. Compute $J^n$ for every $n \ge 1$.
10. Find the spectral radius of $A = \begin{pmatrix} 0 & 1 \\ 1 & 1 \end{pmatrix}$. What is the limit of $\|A^n\|^{1/n}$ as $n \to \infty$?
11. Let $B = \begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}$. Show that all entries of $B^2$ are positive. What does the Perron-Frobenius theorem say about the eigenvalue of $B$ of largest modulus?

## Differential equations

12. Solve $x' = Ax$ with $A = \begin{pmatrix} -1 & 0 \\ 0 & 2 \end{pmatrix}$. For which starting points does the solution tend to $0$ as $t \to \infty$?
13. Find the equilibria of $x' = y$, $y' = x - x^3$. Classify the equilibrium at $(0, 0)$ by linearization. What does linearization say at $(1, 0)$, and what does a first integral add?
14. Show that $V(x, y) = x^2 + y^2$ is a Lyapunov function for $x' = -x + y$, $y' = -x - y^3$ at the origin. Is the origin asymptotically stable?
15. In polar coordinates let $r' = r(1 - r^2)$ and $\theta' = 1$. Find the periodic orbit. Compute the Poincaré map $P$ on the positive $x$-axis and $P'(1)$. Is the periodic orbit stable?
