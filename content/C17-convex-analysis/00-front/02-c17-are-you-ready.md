---
title: Are you ready?
---

This test checks the skills that this book uses from C4 Optimization and N7 Functional Analysis, and from N2, N3 and G1 behind them. It has 15 questions. Do them with a pencil and no computer. Most people need about 60 minutes. The answers are at the back of the book, in @sec:c17-answers, and each answer names the section that teaches the skill.

If you get 11 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1 and 2 are needed for Chapters 1 and 7, Question 3 for Chapters 2 and 3, and Question 4 for Chapters 4, 6 and 9. Question 5 is needed for Chapter 7, Question 6 for Chapters 11 and 12, and Question 7 for Chapters 5 and 7.

Questions 8 to 12 are on N7. Parts I and II need them, and so do the sections of Parts III and IV that use Part I. You can read Chapter 7, or Sections 11.2 to 11.4 and 12.2 to 12.4, without them. Question 8 is needed for Chapters 1 to 3, Question 9 for Chapters 1 and 2, and Question 10 for Chapters 1, 2 and 5. Question 11 is needed for Chapters 4 and 6, and Question 12 for Chapters 2, 4 and 5. Question 13 is needed for Chapters 6 and 11, Question 14 for Chapters 1 and 2, and Question 15 for Chapters 1 and 4.

## Convexity and optimization

1. Let $C$ be the closed unit disc of the plane, and let $y = (3, 4)$. Find the point of $C$ that is nearest to $y$. Then find a vector $a$ and a number $\beta$ such that $\langle a, x \rangle < \beta < \langle a, y \rangle$ for all $x \in C$.
2. Show with nonnegative multipliers that the system $x_1 + x_2 \le 2$, $x_1 \ge 2$, $x_2 \ge 1$ has no solution.
3. Find the conjugates of $f(x) = x^2/2$ and $g(x) = \lvert x \rvert$ on $\mathbb{R}$. What is the subdifferential of $g$ at 0, and what is it at 2?
4. Minimize $x_1^2 + x_2^2$ under the condition $x_1 + x_2 \ge 2$. Compute the dual function $q(\lambda)$ and its maximum. Which condition guarantees that the values of the problem and of its dual agree, before you compute them?
5. Maximize $x_1 + x_2$ under the conditions $x_1 + 2x_2 \le 4$, $3x_1 + x_2 \le 6$ and $x_1, x_2 \ge 0$. Write the dual program, and prove your answer with a point of it.
6. For $t > 0$ let $\varphi_t(x) = tx - \log x$ on $(0, \infty)$. Find its minimizer. How far is the value $x$ at this point from the infimum of $x$ over $(0, \infty)$? Compute the step of Newton's method for $\varphi_1$ from $x = 1/2$, and the Newton decrement there.
7. The proximal operator of $\lvert x \rvert$ sends $v$ to the minimizer of $\lvert x \rvert + \frac{1}{2}(x - v)^2$. Compute it at $v = 3$, $v = 1/2$ and $v = -2$. Why does it never increase the distance between two points?

## Functional analysis

8. Let $F(f) = \int_0^1 x f(x) \, dx$ on $L^3[0, 1]$. Find the norm of $F$ and a function at which it is attained. Now let $G(x) = \sum_{n \ge 1} \left(1 - \frac{1}{n}\right) x_n$ on $\ell^1$. Find its norm. Is it attained?
9. Let $e_n$ be the unit vectors of $\ell^2$. Show that $e_n$ tends to 0 weakly but not in norm. Find convex combinations of the $e_n$ that tend to 0 in norm.
10. Let $f$ be a continuous convex function on a closed ball of a Hilbert space. Why does $f$ have a minimizer, although the ball is not compact in general?
11. Let $T_n$ be bounded operators from a Banach space $X$ to a normed space $Y$ such that $T_n x$ converges for each $x \in X$. What can you say about the norms of the $T_n$ and about the limit? On the space of the finite sequences with the norm $\max_k \lvert x_k \rvert$, let $T_n x = n x_n$. What goes wrong?
12. Write the weak form of $-u'' + u = f$ on $(0, 1)$ with $u(0) = u(1) = 0$, for $f \in L^2(0, 1)$. Which theorem gives a unique solution, and in which space?

## Analysis and topology

13. Let $f(x_1, x_2) = \log(e^{x_1} + e^{x_2})$. Find its gradient and its Hessian matrix at 0, and write Taylor's formula of the second order there. Is the quadratic form in it positive definite?
14. Let $C$ be a closed convex subset of a Banach space $X$ such that $X$ is the union of the sets $nC$ for $n = 1, 2, 3, \ldots$. Show that $C$ has an interior point.
15. Let $K$ be a compact space that is not empty. Let $f \colon K \to \mathbb{R}$ be a function such that $\{f \le a\}$ is closed for each real $a$. Show that $f$ has a minimum.
