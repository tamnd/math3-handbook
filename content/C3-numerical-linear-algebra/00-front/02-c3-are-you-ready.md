---
title: Are you ready?
---

This test checks the skills that this book uses from N2 Multivariable Calculus, A1 Linear Algebra, A2 Advanced Linear Algebra and C1 Numerical Analysis. It has 15 questions. Do them with a pencil and a pocket calculator, with no program. Most people need about 45 minutes. The answers are at the back of the book, in @sec:c3-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1, 2, 12 and 13 are needed from Chapter 1 on. Questions 3 and 4 are needed for Chapters 2, 3 and 8, questions 5 and 6 for Chapter 4, and question 7 for Chapters 3 and 13. Question 8 is needed for Chapters 1 and 5, question 9 for Chapters 6, 7, 10 and 12, and question 10 for Chapter 6. Question 11 is needed for Chapters 9 and 13, question 14 for Chapters 7 and 10, and question 15 for Chapters 9 and 12.

## Norms and factorizations

1. Find $\lVert x \rVert_1$, $\lVert x \rVert_2$ and $\lVert x \rVert_\infty$ for $x = (3, -4)$. Draw the three unit balls $\{x \in \mathbb{R}^2 : \lVert x \rVert \le 1\}$ in one picture, and use it to explain why $\lVert x \rVert_\infty \le \lVert x \rVert_2 \le \lVert x \rVert_1$.
2. Let $A$ be the matrix with rows $(2, -1)$ and $(4, 3)$. Find $\lVert A \rVert_1$ and $\lVert A \rVert_\infty$, the norms of $A$ as a map of $\mathbb{R}^2$ with the 1-norm and with the max norm.
3. Find the LU factorization of the matrix with rows $(1, 2, 1)$, $(2, 5, 3)$ and $(1, 4, 6)$, with no exchange of rows, and use it to find the determinant.
4. Elimination on a dense $n$ by $n$ matrix takes about $2n^3/3$ operations. About how many operations does it take for $n = 1000$? How much longer does it take when $n$ is doubled?
5. Find the Householder reflection $H = I - 2vv^{\mathsf{T}}/(v^{\mathsf{T}} v)$ with $v = x - 5e_1$ for $x = (3, 4)$. Check that $Hx = (5, 0)$ and that $H$ is symmetric and orthogonal.
6. Find the least squares solution of $Ax = b$, where $A$ has rows $(1, 0)$, $(1, 1)$ and $(1, 2)$ and $b = (1, 2, 2)$. Check that the residual $b - Ax$ is orthogonal to both columns of $A$.
7. Find the Cholesky factor $L$ of the matrix with rows $(9, 3)$ and $(3, 5)$, so that $A = LL^{\mathsf{T}}$.
8. Find the singular values of the matrix with rows $(2, 2)$ and $(-1, 1)$ from the eigenvalues of $A^{\mathsf{T}} A$, and find the condition number $\kappa_2(A)$.

## Eigenvalues and iterations

9. Find the eigenvalues and unit eigenvectors of the matrix $A$ with rows $(2, 1)$ and $(1, 2)$, and write $A = Q \Lambda Q^{\mathsf{T}}$. Then find the Rayleigh quotient $x^{\mathsf{T}} A x / x^{\mathsf{T}} x$ of $x = (1, 0)$, and say why it lies between the two eigenvalues.
10. Draw the Gershgorin discs of the matrix with rows $(4, 1, 0)$, $(0.5, -2, 0.5)$ and $(0, 1, 7)$. Show that each disc holds exactly one eigenvalue, and explain why all three eigenvalues are real.
11. For the matrix with rows $(4, 1)$ and $(1, 4)$, find the iteration matrix of the Jacobi method and its spectral radius. By about what factor does the error fall at each step?
12. What is the unit roundoff $u$ of IEEE double precision? What is the computed value of $1 + 2^{-54}$, and why?
13. In the standard model $\operatorname{fl}(a \circ b) = (a \circ b)(1 + \delta)$ with $\lvert \delta \rvert \le u$, show that the computed value of $(a + b) + c$ is the exact sum of numbers $a(1 + \theta_1)$, $b(1 + \theta_2)$ and $c(1 + \theta_3)$ with $\lvert \theta_i \rvert \le \gamma_2$.
14. Take one step of the power method for the matrix with rows $(2, 1)$ and $(1, 2)$ from $x_0 = (1, 0)$, and find the Rayleigh quotient of $x_1$. To which eigenvalue does the method converge, and by what factor does the error of the direction fall at each step?
15. Use the recurrence $T_{k+1}(x) = 2x T_k(x) - T_{k-1}(x)$ with $T_0 = 1$ and $T_1 = x$ to find the Chebyshev polynomial $T_3$. Find its values at $1$, $1/2$, $-1/2$ and $-1$, and at $2$.
