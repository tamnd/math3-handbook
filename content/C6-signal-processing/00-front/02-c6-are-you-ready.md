---
title: Are you ready?
---

This test checks the skills that this book uses from N8 Fourier Analysis, C3 Numerical Linear Algebra, P1 Probability, C4 Optimization, C1 Numerical Analysis, N5 Complex Analysis and A1 Linear Algebra. It has 15 questions, and each one needs only a few lines. Do them with a pencil and no computer. Allow about 45 minutes. The answers are at the back of the book, in @sec:c6-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1, 4 and 8 are needed from Chapter 1 on, and question 2 from Chapter 2 on. Questions 3, 5, 7 and 9 are needed for Chapter 3, question 6 for Chapter 4, and question 14 for Chapter 5. Questions 11 and 13 are needed for Chapters 8 to 10, and questions 10, 12 and 15 for Chapters 9 and 10.

## The Fourier transform

1. Let $f(x) = 1$ for $-\frac12 \le x \le \frac12$ and $f(x) = 0$ for the other $x$. Find $\hat f(\xi) = \int f(x)\, e^{-2\pi i x \xi}\, dx$ for $\xi \ne 0$ and for $\xi = 0$.
2. A continuous function $f \in L^2(\mathbb{R})$ is band-limited to $[-1, 1]$. Do its values at the points $n/2$, $n \in \mathbb{Z}$, determine $f$? Which theorem says so, and with which $W$?
3. Compute $A_k = \sum_{n=0}^{3} a_n e^{-2\pi i k n/4}$ for $k = 0, 1, 2, 3$ and the numbers $(a_0, a_1, a_2, a_3) = (1, 0, 0, 0)$.
4. Let $f$ be the function of question 1, and let $g(x) = 1$ for $0 \le x \le 1$ and $g(x) = 0$ for the other $x$. Find $\int \overline{\hat f(\xi)}\, \hat g(\xi)\, d\xi$ without computing $\hat g$. Read the integral as an inner product in $L^2(\mathbb{R})$.

## Linear algebra on a computer

5. Find the condition number in the 2-norm of the diagonal matrix with the entries $4$, $1$ and $\frac12$.
6. Find the line $y = a + bt$ that fits the points $(0, 1)$, $(1, 2)$ and $(2, 4)$ best in the sense of least squares.
7. A symmetric positive definite matrix of size 100 has only the eigenvalues 1, 2 and 5. After how many steps at most does the method of conjugate gradients reach the solution in exact arithmetic?

## Probability

8. The variables $X_1, \dots, X_{100}$ are independent, and each has the variance 4. Find the variance and the standard deviation of their mean.
9. Let $X$ have the normal law with the mean 10 and the variance 9. Find $\mathbb{P}(X > 16)$, with $\Phi(2) = 0.9772$ for the standard normal distribution function $\Phi$.
10. Each of 20 events has a probability of at most 0.002. What can you say about the probability that at least one of them happens? Must the events be independent?

## Convex optimization

11. Find all subgradients of $f(x) = |x|$ at $x = 0$. Use them to show that $x = 0$ minimizes $|x| + \frac{x}{2}$ on $\mathbb{R}$.
12. Write the dual of the linear program: minimize $x_1 + 2x_2$ subject to $x_1 + x_2 \ge 3$ and $x_1, x_2 \ge 0$. Find the optimal values of both problems.
13. Find the $x$ that minimizes $\frac12 (x - 3)^2 + |x|$. What is the answer with $0.5$ in place of $3$?

## Complex numbers and null spaces

14. Find the residue of $\dfrac{1}{z^2 - 1}$ at $z = 1$. Use it to find the integral of this function over the circle $|z - 1| = 1$, run through one time counterclockwise.
15. Find the null space of the matrix $\begin{pmatrix} 1 & 2 & 0 \\ 0 & 1 & 1 \end{pmatrix}$.
