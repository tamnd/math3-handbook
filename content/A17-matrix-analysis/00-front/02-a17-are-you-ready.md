---
title: Are you ready?
---

This test checks the skills that this book uses from A2 Advanced Linear Algebra and N3 Real Analysis, and from A1 Linear Algebra, which A2 needs. It has 15 questions. Do them with a pencil and no computer. Most people need about 60 minutes. The answers are at the back of the book, in @sec:a17-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1, 4, 5, 6, 8, 9 and 13 are needed for Chapter 1, and Questions 2, 3 and 10 for Chapter 2. Question 12 is needed for Chapter 5, Questions 11 and 14 for Chapter 6, Question 7 for Chapter 7, and Question 15 for Chapter 8.

## Real matrices

1. Let $A$ be the matrix with the rows $(2, 1)$ and $(1, 2)$. Find its eigenvalues and an orthonormal basis of eigenvectors. Write $A$ as $\lambda P + \mu Q$ with two orthogonal projections $P$ and $Q$.
2. Find the matrix of the orthogonal projection of $\mathbb{R}^2$ onto the line through 0 and $(1, 2)$. What are its eigenvalues? What is the trace of an orthogonal projection onto a subspace of dimension $k$?
3. For which real numbers $t$ is the matrix with the rows $(1, t)$ and $(t, 4)$ positive definite? For $t = 1$ write it as $R^T R$ with an upper triangular matrix $R$ with a positive diagonal.

## Operators on complex spaces

4. Let $N$ have the rows $(0, 1)$ and $(0, 0)$, and let $M$ have the rows $(1, -1)$ and $(1, 1)$. Which of the two matrices is normal? What are the eigenvalues of the normal one? When is an upper triangular matrix normal?
5. What does Schur's theorem say about a complex $n \times n$ matrix $A$? Use it to show that $\sum_i \lvert \lambda_i \rvert^2 \le \lVert A \rVert_F^2$ for the eigenvalues $\lambda_1, \dots, \lambda_n$. Check this for the matrix with the rows $(1, 2)$ and $(0, 3)$.
6. Let $A = \operatorname{diag}(1, 1, 2)$, and let $B$ have the rows $(0, 1, 0)$, $(1, 0, 0)$ and $(0, 0, 5)$. Show that $AB = BA$, and find an orthonormal basis in which both matrices are diagonal.
7. Let $A$ be the matrix of Question 1. Find its positive square root. How many Hermitian matrices $X$ satisfy $X^2 = A$?
8. Let $A$ have the rows $(0, 2)$ and $(1, 0)$. Find $\lvert A \rvert = (A^* A)^{1/2}$, the singular values of $A$, and a unitary matrix $U$ with $A = U \lvert A \rvert$. Are the singular values the absolute values of the eigenvalues?
9. Let $J$ have the rows $(1, 1)$ and $(0, 1)$. Find its Frobenius norm, its operator norm for the Euclidean length and its spectral radius.
10. Let $A = \operatorname{diag}(5, 2, 0)$, and let $E$ be a Hermitian matrix with $\lVert E \rVert \le 1/2$. In which intervals do the three eigenvalues of $A + E$ lie? Write the second largest eigenvalue of a Hermitian matrix as a maximum of minima.

## Products of vector spaces

11. The matrix $A$ has the eigenvalues 1 and 2, and $B$ has the eigenvalues 3 and 5. What are the eigenvalues of the Kronecker product $A \otimes B$ and of $A \otimes I + I \otimes B$? For which square matrices $A$ and $B$ does $AX - XB = Y$ have exactly one solution $X$ for each $Y$?
12. Let $T = \operatorname{diag}(1, 2, 3)$ on $\mathbb{C}^3$. Find the eigenvalues, the trace and the determinant of the map $\Lambda^2 T$ on $\Lambda^2 \mathbb{C}^3$. When is $v \wedge w = 0$?

## Analysis in normed spaces

13. Why does a continuous real function on the set of the unitary $n \times n$ matrices have a largest value? Name a closed and bounded set in the space $\ell^2$ on which this can fail.
14. Let $f(X) = X^2$ on the space of the real $n \times n$ matrices. What is the derivative of $f$ at $X$, as a linear map? Why does each matrix near $I$ have a square root near $I$?
15. Let $\alpha(x) = 0$ for $x < 1/2$ and $\alpha(x) = 1$ for $x \ge 1/2$. Find $\int_0^1 x^2 \, d\alpha(x)$. Which condition, besides a common bound, gives a sequence of continuous functions on $[0, 1]$ a subsequence that converges uniformly?
