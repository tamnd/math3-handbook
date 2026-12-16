---
title: Are you ready?
---

This test checks the skills that this book uses from N1 Calculus, N2 Multivariable Calculus, A1 Linear Algebra and A2 Advanced Linear Algebra. It has 15 questions. Do them with a pencil and a pocket calculator, with no program. Most people need about 45 minutes. The answers are at the back of the book, in @sec:c1-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1 and 2 are needed from Chapter 1 on. Questions 3 and 4 are needed for Chapter 2, question 5 for Chapter 6, and question 6 for Chapters 3 and 4. Questions 7 and 8 are needed for Chapters 10 to 12. Questions 9 and 10 are needed for Chapters 2, 7 and 8, questions 11 to 13 for Chapters 7 to 9, question 14 for Chapters 8 and 9, and question 15 for Chapter 5.

## One variable

1. Write the Taylor polynomial of degree 3 of $e^x$ at $0$, and the Lagrange form of its remainder. Use the remainder to bound $\lvert e^x - (1 + x + x^2/2 + x^3/6) \rvert$ for $0 \le x \le 1/2$.
2. Use the mean value theorem to prove that $\lvert \sin a - \sin b \rvert \le \lvert a - b \rvert$ for all real $a$ and $b$.
3. Let $g(x) = \cos x$. Show that $g$ maps the interval $[0, 1]$ into itself and that $\lvert g'(x) \rvert \le \sin 1 < 1$ there. What does the contraction theorem of N1 then say about the sequence $x_{n+1} = \cos x_n$ with $x_0 = 1$?
4. Take two steps of Newton's method for $x^2 - 2 = 0$ from $x_0 = 1$. Write $x_2$ as a fraction, and compare it with $\sqrt{2} \approx 1.414214$.
5. Use the trapezoidal rule with two subintervals to approximate $\int_0^1 x^2 \, dx$. Compare the error with the bound $(b - a) h^2 M_2 / 12$, where $M_2$ bounds $\lvert f'' \rvert$.
6. Find $\max_{0 \le x \le 1} \lvert x - x^2 \rvert$. Then show that $x^n \to 0$ uniformly on $[0, 1/2]$ but not on $[0, 1)$.
7. Compute the first two Picard iterates $y_1$ and $y_2$ for $y' = y$, $y(0) = 1$, starting from $y_0(t) = 1$. Then show that $f(t, y) = \sin y$ satisfies a Lipschitz condition in $y$ with the constant 1.
8. Take two steps of Euler's method with $h = 0.25$ for $y' = -2y$, $y(0) = 1$. Compare the result with the exact value $y(0.5) = e^{-1}$.

## Several variables and matrices

9. Let $A$ be the matrix with rows $(1, 2)$ and $(-3, 4)$. Find $\lVert A \rVert_1$ and $\lVert A \rVert_\infty$, the norms of $A$ as a map of $\mathbb{R}^2$ with the 1-norm and with the max norm.
10. Let $F(x, y) = (x^2 + y^2 - 4,\ xy - 1)$. Write the Jacobian matrix of $F$, and evaluate it and its determinant at $(2, 1)$.
11. Find the LU factorization of the matrix with rows $(2, 1, 1)$, $(4, 3, 3)$ and $(8, 7, 9)$, with no exchange of rows.
12. Find the Cholesky factor $L$ of the matrix with rows $(4, 2)$ and $(2, 5)$, so that $A = LL^{\mathsf{T}}$.
13. The symmetric matrices $B$ with rows $(2, 1)$, $(1, 2)$ and $C$ with rows $(1, 0.999)$, $(0.999, 1)$ are positive definite. Find their condition numbers $\kappa_2$. For which of them can a small change in $\mathbf{b}$ cause a large relative change in the solution of $B\mathbf{x} = \mathbf{b}$ or $C\mathbf{x} = \mathbf{b}$?
14. Use Gershgorin's theorem to show that every eigenvalue of the matrix with rows $(4, 1, 0)$, $(1, 4, 1)$ and $(0, 1, 4)$ lies in the interval $[2, 6]$. Why does this prove that the matrix is invertible and positive definite? Find the spectral radius of the matrix with rows $(0, 1/2)$ and $(1/2, 0)$, and say what happens to its powers.
15. Compute the discrete Fourier transform of A2 of the vector $x = (1, 2, 1, 0)$ of length 4, and check that $\lVert X \rVert = \lVert x \rVert$.
