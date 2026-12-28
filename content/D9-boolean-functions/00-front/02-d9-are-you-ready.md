---
title: Are you ready?
---

This test checks the skills that this book uses from P1 Probability, P3 Probability Theory, N6 Measure, A1 Linear Algebra, D3 Graph Theory and D4 Probabilistic Method. It has 15 questions. Do them with a pencil, and use a calculator only for a last decimal number. Most people need about 60 minutes. The answers are at the back of the book, in @sec:d9-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1, 2 and 3 are needed from Chapter 1 on, and Question 4 from Chapter 2 on. Question 5 is needed from Chapter 5 on. Questions 6, 7 and 8 are needed only for Section 4.3 and for Chapters 9 and 10. Questions 9 and 10 are needed from Chapter 6 on, Questions 11, 12 and 13 for Chapter 3, and Questions 14 and 15 for Chapter 8.

## Random signs

In Questions 1, 2 and 3, $x_1, x_2, \dots$ are independent random signs. Each is $1$ or $-1$ with probability $\frac12$.

1. Let $S = x_1 + x_2 + x_3 + x_4$. Compute $\mathbb{E}[S]$, $\mathbb{E}[S^2]$ and $\mathbb{E}[S^4]$.
2. Compute $\mathbb{E}[x_1 x_2 x_3 \cdot x_2 x_3 x_4]$. Then find the mean and the variance of $2 + 3x_1 x_2 - x_3$.
3. Let $f$ be the majority of $x_1$, $x_2$ and $x_3$. Find the conditional expectation $\mathbb{E}[f \mid x_1]$. Compute the variance of $f$, the variance of $\mathbb{E}[f \mid x_1]$, and the mean of the conditional variance of $f$ given $x_1$. How are the three numbers related?
4. Let $X \ge 0$ be a random variable with $\mathbb{E}[X] = 1$ and $\mathbb{E}[X^2] = 4$. Prove that $\Pr[X > 0] \ge \frac14$. Find an $X$ that has equality.
5. You toss a fair coin 100 times. Bound the probability of at least 75 heads with the inequality of Markov, with the inequality of Chebyshev and with the inequality of Hoeffding.

## Gaussian variables

6. Let $(X, Y)$ be a Gaussian vector with means 0, variances 1 and covariance $\rho$, where $-1 < \rho < 1$. Show that $X$ and $Y - \rho X$ are independent. Find $\mathbb{E}[Y \mid X]$ and $\mathbb{E}[X^2 Y^2]$.
7. Let $x_1, x_2, \dots$ be independent random signs again. Show with characteristic functions that $(x_1 + \dots + x_n)/\sqrt n$ converges in distribution to a normal law. Now take $Y_n = a_1 x_1 + \dots + a_n x_n$, where $a_1 = 1$ and all other weights are 0. The variance is 1 in both cases. Why is the limit not normal in the second case?
8. Let $X$ and $Z$ be independent standard normal variables, and let $0 < \theta < \pi$. Use the rotation symmetry of the plane to find $\Pr[X \le 0 \text{ and } X \cos\theta + Z \sin\theta \le 0]$. What is the probability when $X$ and $X \cos\theta + Z \sin\theta$ have the correlation $\frac12$?

## Norms

9. Let $x_1$ and $x_2$ be random signs as before, and let $f = x_1 + x_2$. Compute the norms $\|f\|_1$, $\|f\|_2$, $\|f\|_4$ and the largest value of $|f|$, where $\|f\|_p = \mathbb{E}[|f|^p]^{1/p}$. Which general fact about norms on a probability space do you see?
10. Let $A$ be an event with probability $\alpha > 0$ and $1_A$ its indicator function. Prove that $\mathbb{E}[f 1_A] \le \|f\|_4 \, \alpha^{3/4}$ for each random variable $f$ with $\|f\|_4 < \infty$. Find an $f$ that has equality.

## Symmetric matrices

11. Let
$$ A = \begin{pmatrix} 0 & 1 & 1 & 0 \\ 1 & 0 & 0 & 1 \\ 1 & 0 & 0 & -1 \\ 0 & 1 & -1 & 0 \end{pmatrix} . $$
Compute $A^2$. Find all eigenvalues of $A$ with their multiplicities, without the characteristic polynomial.
12. A symmetric matrix has entries of absolute value at most 1, and each row has at most $d$ entries that are not 0. Prove that each eigenvalue $\lambda$ has $|\lambda| \le d$.
13. The adjacency matrix of the square, a cycle with 4 vertices, has the eigenvalues $2, 0, 0, -2$. Remove one vertex. Which graph is left, and what are its eigenvalues? Compare the two lists. What does the interlacing theorem say?

## Random graphs

14. In the random graph $G(n, p)$ let $T$ be the number of triangles. Find $\mathbb{E}[T]$. What is its limit for $p = c/n$? What follows for the probability of a triangle when $p = 1/(n \ln n)$?
15. Let $0 \le p < q \le 1$. Describe two random graphs $G$ and $H$ on the same probability space. $G$ must have the law of $G(n, p)$ and $H$ the law of $G(n, q)$, and each edge of $G$ must be an edge of $H$. What follows for the probability that the graph is connected? Which is larger in $G(n, p)$: the probability that the graph is connected and has a triangle, or the product of the two probabilities?
