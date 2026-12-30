---
title: Are you ready?
---

This test checks the skills that this book uses from N4 Differential Equations, N9 Partial Differential Equations, N10 Dynamical Systems and P4 Stochastic Processes, and from A2 and P3 behind them. It has 15 questions. Do them with a pencil and no computer. Most people need about 60 minutes. The answers are at the back of the book, in @sec:c23-answers, and each answer names the section that teaches the skill.

If you get 11 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1 to 5 are on N4. Question 1 is needed for Chapters 1 and 4, and Question 2 for Chapters 2, 8 and 12. Question 3 is needed for Chapters 2 and 8, Question 4 for Chapters 2, 4 and 7, and Question 5 for Chapters 9 and 10.

Questions 6 and 7 are on N10, for Chapters 1 and 8. Question 8 is on A2, for Chapters 3 and 4. Questions 9 to 11 are on N9, and Part IV needs them. Questions 12 to 14 are on P4, and Question 15 is on P3. Question 12 is needed for Chapters 5 and 6, Question 13 for Chapters 1, 5 and 7, Question 14 for Chapters 3 and 4, and Question 15 for Chapters 5 and 7.

## Differential equations

1. Let $x' = x(1 - x)(x - \frac14)$. Find the equilibria and say which of them attract nearby solutions. What happens for large $t$ if $x(0) = 0.2$, and if $x(0) = 0.3$?
2. Let $x' = x(2 - x - y)$ and $y' = y(x - 1)$. Find the equilibrium with $x > 0$ and $y > 0$, and the matrix of the linear system there. Is the equilibrium asymptotically stable? Do solutions near it turn around it?
3. Multiply the right sides of the system of Question 2 by $1/(xy)$. What does the divergence of the new field say about closed orbits in the region $x > 0$, $y > 0$?
4. Let $x' = y$ and $y' = -x - y$, and let $V(x, y) = x^2 + y^2$. Compute the derivative of $V$ along a solution. It is 0 at some points other than the origin. Which theorem still shows that each solution tends to the origin?
5. For which numbers $\lambda$ does $-u'' = \lambda u$ on $[0, L]$ with $u(0) = u(L) = 0$ have a solution $u \ne 0$? What is the least value of $\int_0^L (u')^2 \, dx \big/ \int_0^L u^2 \, dx$ over all such $u \in C^1[0, L]$ with $u(0) = u(L) = 0$ and $u \ne 0$?

## Dynamical systems and matrices

6. Let $f_a(x) = ax(1 - x)$ on $[0, 1]$. For $a = 2.5$ find the fixed points and say which of them attract. What happens to the fixed point $1 - 1/a$ when $a$ grows past 3?
7. Let $x' = \mu x - y - x(x^2 + y^2)$ and $y' = x + \mu y - y(x^2 + y^2)$. Write the system in polar coordinates. For which $\mu$ is there a closed orbit, and does it attract? What is the name of the change at $\mu = 0$?
8. Let $A$ be the matrix with the rows $(1, 2)$ and $(1, 0)$. Find its eigenvalues, and find positive vectors $w$ and $v$ with $Aw = 2w$ and $v^{\mathsf T}A = 2v^{\mathsf T}$. What is the limit of $2^{-t}A^t x$ for a vector $x = (x_1, x_2)$, as the whole number $t$ grows?

## Partial differential equations

9. Let $D > 0$. The function $e^{-x^2/(4D)}$ is the start of a solution of $u_t = Du_{xx}$ on $\mathbb{R}$. Find this solution. Then find a solution of $u_t = Du_{xx} + ru$ with the same start.
10. Let $u$ and $v$ be continuous on $[0, 1] \times [0, T]$. Both solve $u_t = u_{xx}$ for $0 < x < 1$ and $0 < t \le T$, and both are 0 at $x = 0$ and at $x = 1$. At $t = 0$ they differ by at most $\delta$. How far apart can they be later? Which principle gives the answer?
11. Write a formula with the heat kernel for the solution of $u_t = u_{xx} + f(x, t)$ on $\mathbb{R}$ with $u(x, 0) = 0$. Check it for $f = 1$.

## Stochastic processes

12. In a branching process an individual has 0, 1 or 2 children with the probabilities $\frac14$, $\frac14$ and $\frac12$. Find the mean number of children. Find the probability that the line of one individual dies out.
13. Two clocks ring after independent exponential times with the rates $a$ and $b$. Find the law of the time of the first ring, and the probability that the first clock rings first. A population of $n$ individuals grows to $n + 1$ at the rate $\lambda n$. What is its mean size at the time $t$, if it starts with one individual?
14. A lamp is replaced when it fails. The times of life are independent, with the uniform law on $[0, 2]$ in years. About how many lamps fail between year 100 and year 101, on average? For which laws of the time of life does this kind of answer fail?
15. A fair game changes your capital by $+1$ or $-1$. You start with 3 and stop at 0 or at 10. Find the probability that you stop at 10. Now let the step $+1$ have the probability $p \ne \frac12$. What is the probability then?
