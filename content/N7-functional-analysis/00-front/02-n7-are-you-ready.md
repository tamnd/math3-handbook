---
title: Are you ready?
---

This test checks the skills that this book uses from N6 Measure and A2 Advanced Linear Algebra, and from N3 Real Analysis and G1 Topology in their closure. It has 15 questions. Do them with a pencil and no computer. Most people need about 45 minutes. The answers are at the back of the book, in @sec:n7-answers, and each answer names the section of N6, A2, A1, N3 or G1 that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1 to 3 are needed from Chapter 1 on, and Question 4 from Chapter 2 on. Questions 5, 9, 10 and 11 are needed for Chapters 3 and 4, and Question 13 for Chapter 5. Questions 14 and 15 are needed for Chapter 7, and Questions 6, 7, 8 and 12 for Chapters 8 to 10.

## Measure and integration

1. Let $f(x) = x$ on $[0, 1]$. Find $\|f\|_1$, $\|f\|_2$ and $\|f\|_\infty$.
2. Show that $f(x) = 1/x$ on $[1, \infty)$ is in $L^2$ and not in $L^1$.
3. Write Hölder's inequality with $p = q = 2$ for $f(x) = x$ and $g(x) = 1 - x$ on $[0, 1]$. Compute both sides.
4. Find the function $a + bx$ nearest to $x^2$ in $L^2[0, 1]$. Check that the difference is orthogonal to $1$ and to $x$.
5. The functional $\Lambda f = f(0) + \int_0^1 f(x) \, dx$ is positive and linear on $C[0, 1]$. Find the measure $\mu$ with $\Lambda f = \int f \, d\mu$. What is the norm of $\Lambda$ for the sup norm?

## Linear algebra

6. Let $A$ be the matrix with the rows $(1, i)$ and $(2, 1 + i)$. Find its adjoint $A^*$. Check that $\langle Ae_2, e_1 \rangle = \langle e_2, A^* e_1 \rangle$ for the inner product of A2.
7. Let $A$ be the matrix with the rows $(0, 2)$ and $(1/2, 0)$. Find its eigenvalues, its spectral radius, and its operator norm for the Euclidean norm on $\mathbb{R}^2$. Compute $\|A^k\|^{1/k}$ and find its limit as $k \to \infty$.
8. Find the eigenvalues of the matrix with the rows $(2, 1, 0)$, $(1, 2, 1)$ and $(0, 1, 2)$. Show that its Rayleigh quotient is $2$ at each nonzero vector with $x_2 = 0$. Use the theorem of Courant and Fischer to find the middle eigenvalue from this fact.
9. Let $e_1, e_2, e_3$ be the standard basis of $\mathbb{R}^3$. Give a basis of the double dual of $\mathbb{R}^3$, and say how it is related to the dual basis.

## Real analysis

10. Let $(Tf)(x) = \int_0^1 xy f(y) \, dy$ on $C[0, 1]$ with the sup norm. Find the norm of $T$, and a function at which it is attained.
11. Let $A$ be the $2 \times 2$ matrix with every entry $1/4$. Show that $\|A\| = 1/2$ for the Euclidean norm and that $A^2 = A/2$. Sum the Neumann series for $(I - A)^{-1}$, and compare $\|(I - A)^{-1}\|$ with the bound $1/(1 - \|A\|)$.
12. Show that the functions $x^n$ on $[0, 1]$, for $n = 1, 2, 3, \ldots$, form a bounded family that is not equicontinuous. At which point does equicontinuity fail?
13. Give a closed subset of $[0, 1]$ that is nowhere dense and has infinitely many points. Why is it nowhere dense?

## Topology

14. Explain why $[0, 1]^{[0, 1]}$, with the product topology, is compact. For $t \in [0, 1)$, let $f_n(t)$ be the $n$-th binary digit of $t$, from the expansion that does not end in all 1s, and let $f_n(1) = 0$. Show that no subsequence of $(f_n)$ converges. Why does this prove that the space is not metrizable?
15. Explain why $[0, 1]^{\mathbb{N}}$, with the product topology, is compact. Show that a sequence of points of $[0, 1]^{\mathbb{N}}$ converges exactly when each coordinate converges. Then explain how a diagonal argument finds a convergent subsequence of each sequence.
