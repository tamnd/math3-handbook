---
title: Are you ready?
---

This test checks the skills that this book uses from P4 Stochastic Processes, P3 Probability Theory, P1 Probability, C1 Numerical Analysis and N6 Measure. It has 16 questions. Do them with a pencil and a pocket calculator, with no program. Most people need about an hour. The answers are at the back of the book, in @sec:c13-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 8, 9, 10, 14 and 16 are needed for Chapter 1. Question 12 is needed for Chapter 2, Question 7 for Chapters 3 and 10, Question 11 for Chapter 4, and Question 14 again for Chapter 5. Questions 1, 2, 4 and 5 are needed for Chapter 6, and Question 13 for Chapter 7. Questions 3, 6 and 10 are needed for Chapter 8, and Question 15 for Chapter 11.

## Chains on a countable set

Questions 1 to 4 use one chain on the states $0, 1, 2, \ldots$. From a state $k \ge 1$ it moves to $k + 1$ with probability $\frac13$ and to $k - 1$ with probability $\frac23$. From the state 0 it moves to 1 with probability $\frac13$ and stays at 0 with probability $\frac23$.

1. Find the invariant law $\pi$ of this chain. It is a birth and death chain.
2. The chain starts at 0. Find the almost sure limit of the fraction of the times $n < N$ with $X_n = 0$, as $N \to \infty$. Find the almost sure limit of $\frac1N \sum_{n < N} X_n$. Which theorem gives these limits?
3. Use Foster's criterion with the function $V(k) = k$ and the set $F = \{0\}$ to show that the chain is positive recurrent. What bound on the mean time to reach 0 from $k$ does the proof give?
4. Find the mean return time $m_0$ to the state 0 by Kac's formula. Check the value by a direct computation from the first step.
5. The server of a queue is busy and idle in turn. The busy periods are independent with the mean 3 hours, and the idle periods are independent with the mean 1 hour. The server earns 20 for each busy hour, and it costs 5 for each hour, busy or idle. Find the long-run fraction of time in which the server is busy, and the long-run profit per hour.
6. A chain on the states $\{0, 1\}$ moves to the other state with probability $\frac14$ and stays with probability $\frac34$. Let $f(x) = x$. Cut the path at the returns to 0, and use the cycles to find the variance $\sigma^2$ in the central limit theorem for $\frac{1}{\sqrt{n}} \sum_{k < n} (f(X_k) - \frac12)$. Compare it with the variance for independent values with the law $\pi$.

## Limit theorems and martingales

7. Let $X$ and $Y$ be independent and uniform on $[0, 1]$, and let $S = X + Y$. Find $\mathbb{E}[X \mid S]$ and $\mathbb{E}[XY \mid X]$.
8. Let $X_1, X_2, \ldots$ be independent with the density $2x^{-3}$ on $[1, \infty)$. Find the mean and the variance of $X_1$. Does $\frac1n (X_1 + \cdots + X_n)$ converge almost surely, and to what?
9. Let $Y_1, Y_2, \ldots$ be independent, with $Y_k$ uniform on $[-k, k]$. Let $S_n = Y_1 + \cdots + Y_n$ and $s_n^2 = \operatorname{Var} S_n$. Compute $s_n^2$, check the condition of Lindeberg, and give the limit law of $S_n/s_n$.
10. A random walk starts at 0, and each step is $+1$ with probability $\frac23$ and $-1$ with probability $\frac13$. Let $\tau$ be the first time at which the walk reaches 3. Show that $\mathbb{E}\tau < \infty$, and find $\mathbb{E}\tau$ by optional stopping.
11. Let $X_1, X_2, \ldots$ be independent and exponential with the mean 1, and let $S_n = X_1 + \cdots + X_n$. Find the log of the moment generating function $\Lambda(\lambda)$ of $X_1$, and the tilted law of $X_1$ with the parameter $\lambda < 1$. Which $\lambda$ gives the tilted mean 2? Write $\mathbb{P}(A)$, for an event $A$ that depends on $X_1, \ldots, X_n$, as a mean under the tilted law.

## Sampling

12. Use rejection from the uniform law on $[0, 1]$ to sample the beta law with the density $6x(1 - x)$ on $[0, 1]$. Give the smallest constant $M$, the test for acceptance, the probability of acceptance, and the mean number of proposals for one sample.
13. Let $\pi = (\frac12, \frac13, \frac16)$ on the states $\{1, 2, 3\}$. From each state, the proposal picks one of the two other states, each with probability $\frac12$. Write the transition matrix of the Metropolis chain, and check detailed balance.

## Quadrature, differential equations and integrals

14. Compute the composite trapezoidal rule $T_4$ with four intervals for $\int_0^1 e^x \, dx$, and its error. Compare the error with the bound from the error formula of the rule. How many intervals make the bound at most $10^{-6}$?
15. Apply Euler's method with the step $h = 0.1$ to $y' = -y$, $y(0) = 1$, up to the time 1. Compare $y_{10}$ with $e^{-1}$. What is the order of the method? What happens for the step $h = 3$?
16. A pair $(X, Y)$ has the density $4xy$ on $[0, 1]^2$. Compute $\mathbb{P}(X + Y \le 1)$ and $\mathbb{E}[XY^2]$ as iterated integrals, and name the theorem that allows each step.
