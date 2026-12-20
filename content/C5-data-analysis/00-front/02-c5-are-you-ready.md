---
title: Are you ready?
---

This test checks the skills that this book uses from P2 Statistics, C3 Numerical Linear Algebra, C4 Optimization and D3 Graph Theory, and from A1 Linear Algebra and P1 Probability in their closure. It has 15 questions. Do them with a pencil and no computer, or work through them with a friend and compare. Most people need about an hour. The answers are at the back of the book, in @sec:c5-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1, 2 and 8 are needed for Chapter 2, and Questions 3 and 4 for Chapter 3. Questions 9, 10 and 12 are needed for Chapter 4, Question 5 for Chapters 5 and 8, and Questions 6 and 7 for Chapter 6. Questions 13 and 14 are needed for Chapter 9, Question 15 for Chapter 10, and Question 11 for Chapter 11.

## Linear algebra and least squares

1. Fit the line $y = a + bx$ by least squares to the three points $(0, 1)$, $(1, 2)$ and $(2, 4)$. Write the design matrix $X$, the normal equations $X^{\mathsf T}X\beta = X^{\mathsf T}y$, and their solution.
2. The design matrix $X$ has the two columns $(1, 1, 1)$ and $(-1, 0, 1)$. Compute the hat matrix $H = X(X^{\mathsf T}X)^{-1}X^{\mathsf T}$. Check that $H^2 = H$, and find the trace of $H$.
3. Find a singular value decomposition $A = U\Sigma V^{\mathsf T}$ of $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$.
4. A sample of two variables has the covariance matrix $S = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$. Find the eigenvalues and unit eigenvectors of $S$. Which share of the total variance lies along the first eigenvector?

## Statistics

5. The numbers $2$, $4$ and $9$ are a sample from a normal distribution with the mean $\mu$ and the variance $\sigma^2$. Write the log-likelihood, and find the maximum likelihood estimates of $\mu$ and of $\sigma^2$.
6. Let the $n$ variables $X_1$ to $X_n$ be independent with the mean $\mu$ and the variance $\sigma^2$. Find the bias of the estimator $\hat\sigma^2 = \frac{1}{n}\sum_{i=1}^n (X_i - \overline{X})^2$ of $\sigma^2$.
7. Say in words how the bootstrap estimates the standard error of the mean of a sample of size $n$. What does the estimate come close to when the number of resamples is large?

## Numerical linear algebra

8. An invertible matrix $A$ of size 3 has the singular values $20$, $2$ and $0.02$. Find its condition number $\kappa_2(A)$. If the right side $b$ of $Ax = b$ changes by the relative amount $10^{-6}$, how large can the relative change of $x$ be? What is $\kappa_2(A^{\mathsf T}A)$?
9. Let $A = \begin{bmatrix} 2 & 0 \\ 0 & 0.1 \end{bmatrix}$ and $b = (2, 1)$. Find the vector $x_\lambda$ that minimizes $\lVert Ax - b \rVert^2 + \lambda^2 \lVert x \rVert^2$ for $\lambda = 0.1$, with the filter factors of the SVD. Compare it with the solution $A^{-1}b$.

## Optimization

10. Minimize $x_1^2 + x_2^2$ subject to $x_1 + x_2 \ge 1$. Write the KKT conditions, and solve them for the point and the multiplier.
11. Write the dual of the linear program: minimize $2x_1 + 3x_2$ subject to $x_1 + x_2 \ge 1$, $x_1 + 3x_2 \ge 2$ and $x \ge 0$. Solve both programs, and check that their values agree.
12. Find the subdifferential of $f(x) = |x|$ at $x = 0$. Use it to minimize $\tfrac12 (x - 3)^2 + |x|$ and $\tfrac12 (x - \tfrac12)^2 + |x|$ over the real line.

## Graphs and probability

13. Write the Laplacian $L = D - A$ of the triangle $K_3$, and find its eigenvalues.
14. Find the eigenvalues of the Laplacian of the path with the vertices 1, 2 and 3 and the edges $\{1, 2\}$ and $\{2, 3\}$. What is the second smallest one, and what does an eigenvector for it do on the three vertices?
15. A fair coin is tossed 100 times. Use Hoeffding's inequality to bound the probability that the number of heads is at most 30 or at least 70.
