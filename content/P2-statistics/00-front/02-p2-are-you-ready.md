---
title: Are you ready?
---

This test checks the skills that this book uses from P1 Probability, A1 Linear Algebra, A2 Advanced Linear Algebra, N1 Calculus and N2 Multivariable Calculus. It has 15 questions. Do them with a pencil and no computer, but you may use a table of the normal law. Most people need about 45 minutes. The answers are at the back of the book, in @sec:p2-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1 to 4 and 7 are needed from Chapter 1 on. Questions 5, 6, 8, 10 and 14 are needed for Chapter 2, and questions 3, 13 and 15 for Chapters 3 and 4. Questions 9, 11 and 12 are needed for Chapters 10 to 12.

## Probability

1. A fair coin is tossed 10 times. Find the probability of exactly 7 heads, and the probability of at least 9 heads.
2. $X$ and $Y$ have variances 4 and 9 and covariance $-1$. Find $\operatorname{Var}(X + Y)$ and $\operatorname{Var}(2X - Y)$.
3. A fair die is rolled, and it shows $N$. Then $N$ fair coins are tossed, and $H$ is the number of heads. Find $E H$ and $\operatorname{Var} H$ with the tower rule and the formula for the conditional variance.
4. $X$ has the normal law with mean 10 and variance 4. Use $\Phi(1.5) = 0.9332$ to find $P(X > 13)$. Then find the number $c$ with $P(X \le c) = 0.975$, with $\Phi(1.96) = 0.975$.
5. $X$ has the density $f(x) = 4x^2 e^{-2x}$ for $x > 0$. Name its law, and find $E X$ and $\operatorname{Var} X$.
6. The moment generating function of the Poisson law with mean $\lambda$ is $\exp(\lambda(e^t - 1))$. Use it to show that the sum of two independent Poisson variables with means $\lambda$ and $\mu$ has the Poisson law with mean $\lambda + \mu$.
7. A fair die is rolled 600 times. Use the central limit theorem with the continuity correction to estimate the probability of at least 115 sixes.
8. $U$ has the uniform law on $(0, 1)$, and $X = -2 \log U$. Find $P(X > x)$ for $x > 0$, and name the law of $X$.

## Linear algebra

9. Let $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$. Find the eigenvalues of $A$ and an orthonormal basis of eigenvectors. Is $A$ positive definite?
10. Let $u = \frac{1}{\sqrt 3}(1, 1, 1)$ in $\mathbb{R}^3$ and $P = u u^\top$. Show that $P^\top = P$ and $P^2 = P$. Find the trace and the rank of $P$ and of $I - P$. For $x = (1, 2, 6)$, find $Px$ and $(I - P)x$.
11. Fit the line $y = a + bx$ to the points $(0, 1)$, $(1, 3)$, $(2, 4)$ and $(3, 4)$ by least squares. Write the normal equations, solve them, and find the residuals.
12. Let $S = \begin{bmatrix} 5 & 4 \\ 4 & 5 \end{bmatrix}$. Find the positive square root of $S$: the positive matrix $R$ with $R^2 = S$.

## Calculus

13. Find the critical points of $f(x, y) = x^2 + xy + y^2 - 3x$, and decide whether each one is a maximum, a minimum or a saddle point.
14. Use polar coordinates to show that $\int_{\mathbb{R}^2} e^{-(x^2 + y^2)/2} \, dx \, dy = 2\pi$. Deduce the value of $\int_{-\infty}^{\infty} e^{-x^2/2} \, dx$.
15. Let $\ell(p) = 7 \log p + 13 \log(1 - p)$ for $0 < p < 1$. Find the point where $\ell$ is largest, and the value of $\ell''$ at that point.
