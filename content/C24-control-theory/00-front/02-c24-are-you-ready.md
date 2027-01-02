---
title: Are you ready?
---

This test checks the skills that this book uses from N4 Ordinary Differential Equations, A2 Advanced Linear Algebra, C4 Optimization, N6 Measure and P3 Probability Theory, and from the books behind them. It has 15 questions. Do them with a pencil and no computer. Most people need about 60 minutes. The answers are at the back of the book, in @sec:c24-answers, and each answer names the section that teaches the skill.

If you get 11 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the section of this book that needs it. Question 1 is needed for Sections 1.4 and 2.2, Question 2 for Sections 1.2 and 2.2, and Question 3 for Sections 4.7 and 5.2. Question 4 is needed for Sections 2.8, 4.4 and 6.4, Question 5 for Sections 2.2, 2.3 and 3.2, and Question 6 for Sections 2.5 and 4.2. Question 7 is needed for Sections 3.7, 6.5 and 7.2.

Questions 8 and 9 are needed for Sections 2.2, 2.7, 9.2 and 9.4. Question 10 is needed for Sections 1.2 and 1.3, Question 11 for Sections 2.2, 3.3 and 12.3, and Question 12 for Sections 9.3 and 9.4. Questions 13 and 14 are needed for Sections 7.2 and 7.3, and Question 15 for Section 12.2. You can read Part I without Questions 12 to 15.

## Linear differential equations

1. Compute $e^{A t}$ for $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ and for $A = \begin{bmatrix} 0 & 1 \\ -2 & -3 \end{bmatrix}$. Do all solutions of $x' = A x$ tend to 0 for the second matrix?
2. Write the solution of $x' = A x + B u(t)$ with $x(0) = x^0$ by the variation of constants. Then solve $x' = -x + u(t)$ with $x(0) = 0$, where $u = 1$ on $[0, 1]$ and $u = 0$ for $t > 1$.
3. Let $x_1' = x_2$ and $x_2' = -x_1^3 - x_2$. Show that $V = x_1^4 / 4 + x_2^2 / 2$ does not increase along solutions. Why does each solution tend to 0, although $V' = 0$ on a line and the linearization at 0 has the eigenvalue 0?
4. Find the symmetric matrix $P$ with $A^T P + P A = -I$ for $A = \begin{bmatrix} 0 & 1 \\ -2 & -3 \end{bmatrix}$. Is $P$ positive definite, and what does this tell you about $A$?

## Linear algebra

5. Let $A = \begin{bmatrix} 0 & 1 \\ -2 & -3 \end{bmatrix}$. Write $A^3$ as $\alpha A + \beta I$. Why do the vectors $b, A b, A^2 b, \dots$ span the same space as $b$ and $A b$, for each vector $b$?
6. Write the $3 \times 3$ matrix $C$ with ones above the diagonal and the last row $(-4, -3, -2)$. Check that its characteristic polynomial is $s^3 + 2 s^2 + 3 s + 4$, and that $e_3$, $C e_3$ and $C^2 e_3$ form a basis of $\mathbb{R}^3$.
7. Let $S = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$. Find an orthogonal matrix $Q$ and a diagonal matrix $\Lambda$ with $S = Q \Lambda Q^T$. What is the least value of $x^T S x$ on the unit circle, and where is it attained?

## Convexity and optimization

8. Let $C$ be the triangle with the corners $(0, 0)$, $(2, 0)$ and $(0, 2)$, and let $y = (2, 2)$. Find the point of $C$ that is nearest to $y$. Then find a vector $a$ and a number $\beta$ with $\langle a, x \rangle < \beta < \langle a, y \rangle$ for all $x \in C$.
9. Minimize $u_1^2 + u_2^2$ under the condition $u_1 + 2 u_2 = 5$ with a Lagrange multiplier. More generally, let $M$ be a $1 \times m$ matrix with $M M^T > 0$. Which $u$ minimizes $|u|^2$ under the condition $M u = d$, and what is the least value?

## Analysis

10. For a continuous function $x$ on $[0, 1]$ let $(T x)(t) = 1 + \int_0^t s \, x(s) \, ds$. Show that $T$ is a contraction of $C[0, 1]$ with the norm $\max |x|$. Which function is its fixed point?
11. In $L^2(0, 1)$, find the function $a + b t$ that is nearest to $t^2$. Why is the error orthogonal to $1$ and to $t$? How far is $t^2$ from the span of $1$ and $t$?
12. Let $f = 1$ on $[0, 1/2]$ and $f = 0$ on $(1/2, 1]$. For which $t \in (0, 1)$ does $\frac{1}{2 h} \int_{t - h}^{t + h} |f(s) - f(t)| \, ds$ tend to 0 as $h \to 0$? These $t$ are the Lebesgue points of $f$. What is the limit at $t = 1/2$?

## Probability

13. Let $X_1$ and $X_2$ be independent with the mean 0 and the variance 1. Find the covariance matrix of $Y = (X_1, X_1 + X_2)$ and of $Z = (X_1, 2 X_1)$. Find a vector $a \ne 0$ for which $a^T Z$ is constant.
14. Let $X$ and $V$ be independent normal numbers with the mean 0 and the variance 1, and let $Y = X + V$. Find $E[X \mid Y]$ and the mean square error $E[(X - E[X \mid Y])^2]$.

## Expansions in sines

15. Expand $f(x) = x (\pi - x)$ on $[0, \pi]$ in the functions $\sin k x$. Which motion of the string $y_{t t} = y_{x x}$ on $[0, \pi]$ with fixed ends starts at rest in the shape $f$?
