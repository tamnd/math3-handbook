---
title: Are you ready?
---

This test checks the skills that this book uses from P3 Probability Theory and N7 Functional Analysis, and from A1, N3, N6 and P1 in their closure. It has 15 questions. Do them with a pencil and a pocket calculator. Most people need about 60 minutes. The answers are at the back of the book, in @sec:p8-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 4, 6, 9 and 10 are needed from Chapter 1 on, and Questions 5, 8 and 11 from Chapter 2 on. Questions 13 and 14 are needed for Chapter 3, Question 7 for Chapter 4, and Question 15 for Chapter 5. Questions 1, 2 and 3 are needed for Chapter 6, and Question 12 for Chapter 8.

## Matrices and nets

1. Let $A$ be the matrix with the rows $(3, 0)$ and $(4, 5)$. Find its singular values, its operator norm and its Frobenius norm.
2. Let $A$ and $B$ be symmetric $n \times n$ matrices such that $B - A$ is positive semidefinite. Show that the largest eigenvalue of $A$ is at most the largest eigenvalue of $B$.
3. Why does the unit sphere $S$ of $\mathbb{R}^n$ hold a finite set $M$ such that each point of $S$ has a distance of at most $\frac{1}{2}$ from $M$? Let $f$ be a linear functional on $\mathbb{R}^n$ with $|f(x)| \le 1$ for each $x \in M$. Show that $|f(x)| \le 2$ for each $x \in S$.

## Integrals and norms

4. Let $Y \ge 0$ be a random variable with $\mathbb{P}(Y > t) \le 2e^{-t^2}$ for every $t > 0$. Write $\mathbb{E}[Y^2]$ as an integral of the tail, and show that $\mathbb{E}[Y^2] \le 2$.
5. A point is chosen in the unit ball of $\mathbb{R}^n$ with the uniform law. What is the probability that its distance from the sphere is less than $1/n$? What is the limit of this probability for $n \to \infty$?
6. Let $\mathbb{E}[X^4] < \infty$. Use Hölder's inequality for $X^2 = |X|^{2/3}\,|X|^{4/3}$ to show that $\mathbb{E}[X^2]^3 \le \mathbb{E}[|X|]^2\,\mathbb{E}[X^4]$.

## Functional analysis

7. Let $K$ be a closed convex set in $\mathbb{R}^n$ and let $x$ be a point with $\langle x, y\rangle \le \sup_{z \in K}\langle z, y\rangle$ for every $y \in \mathbb{R}^n$. Show that $x \in K$.
8. Show that $\sum_i |x_i| \le \sqrt{s}\,|x|$ for each vector $x \in \mathbb{R}^n$ with at most $s$ entries that are not 0. Write $\sum_i |x_i|$ as the largest value of $\langle x, y\rangle$ over a set of vectors $y$.

## Probability

9. A fair coin is tossed 100 times. Bound the probability of at least 70 heads with Chebyshev's inequality and with Hoeffding's inequality.
10. Let $g$ be a standard normal variable. Find $\mathbb{E}[e^{\lambda g}]$, and show that $\mathbb{P}(g \ge t) \le e^{-t^2/2}$ for $t \ge 0$. Now let $g_1, \ldots, g_{1000}$ be standard normal variables, which need not be independent. Show that the probability that one of them is larger than 5.3 is less than $1/1000$.
11. Let $g$ be a standard Gaussian vector in $\mathbb{R}^n$, let $U$ be an orthogonal matrix and let $u$ and $v$ be two vectors. What is the law of $Ug$? What is the covariance of $\langle g, u\rangle$ and $\langle g, v\rangle$, and when are these two variables independent?
12. Let $(B_t)$ be a Brownian motion. Find the norm of $B_t - B_s$ in $L^2$. Is $B_1 - B_{1/2}$ independent of $B_{1/2}$?
13. Let $X$ and $Y$ be independent and integrable with $\mathbb{E}[Y] = 0$, and let $\varphi$ be a convex function with $\mathbb{E}|\varphi(X + Y)| < \infty$ and $\mathbb{E}|\varphi(X)| < \infty$. Show that $\mathbb{E}[\varphi(X)] \le \mathbb{E}[\varphi(X + Y)]$.
14. Draw $10^4$ numbers independently and uniformly from a set with $10^4$ elements. Let $Z$ be the number of different values among them. How much can $Z$ change if one draw changes? Bound the probability that $|Z - \mathbb{E}[Z]| \ge 400$.
15. Let $S_n$ be the sum of $n$ independent random signs. What is the limit of $\mathbb{E}[f(S_n/\sqrt{n})]$ for a bounded continuous function $f$? The function $f(x) = x^2$ is not bounded. What is the limit for this function, and why is it not a direct consequence of the theorem?
