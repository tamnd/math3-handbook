---
title: Are you ready?
---

This test checks the skills that this book uses from P3 Probability Theory. It has 15 questions. Do them with a pencil and no computer, with a table of the normal law at hand. Most people need about 45 minutes. The answers are at the back of the book, in @sec:p4-answers, and each answer names the section of P3 that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1 and 2 are needed from Chapter 1 on, and Question 2 again in Chapters 11 and 13. Question 3 is needed for Chapters 2, 7 and 13. Questions 4 and 5 are needed for Chapter 13, and Question 6 for Chapter 5. Question 7 is needed for Chapter 9. Question 8 is needed for Chapters 3 and 12, and Question 9 for Chapters 12 and 13. Question 10 is needed for Chapter 8, and Question 11 for Chapters 2 and 4. Questions 12 and 13 are needed for Chapters 5, 6 and 7. Questions 14 and 15 are needed for Chapters 9 to 13.

## Independence and the strong law

1. Let $X$ and $Y$ be independent and uniform on $(0, 1)$. What is the law of the pair $(X, Y)$? Compute $\mathbb{P}(X + Y \le \frac12)$, and $\mathbb{P}(\max(X, Y) \le t)$ for $0 \le t \le 1$.
2. Let $A_1, A_2, \ldots$ be independent events with $\mathbb{P}(A_n) = \frac1n$. What is the probability that infinitely many of them happen? What is it if $\mathbb{P}(A_n) = \frac{1}{n^2}$ instead? Which of the two answers needs the independence?
3. Let $X_1, X_2, \ldots$ be independent with the exponential law of mean 2. Find the almost sure limits of $\frac1n (X_1 + \cdots + X_n)$ and of $\frac1n (X_1^2 + \cdots + X_n^2)$. Which theorem gives them?

## Weak convergence and transforms

4. Let $\mu_n$ be the uniform law on the points $\frac1n, \frac2n, \ldots, 1$. Show that $\mu_n$ converges weakly to the uniform law on $[0, 1]$. Each $\mu_n$ gives the set of rational numbers the mass 1, and the limit gives it the mass 0. Why is this no contradiction?
5. Let $\mu_n = \delta_{(-1)^n}$, the point mass at $(-1)^n$. Is the family $(\mu_n)$ tight? Does $\mu_n$ converge weakly? Is the family of normal laws $N(n, 1)$, for $n \ge 1$, tight?
6. Compute the characteristic function of the Poisson law with mean $\lambda$. Use it to find the law of $X + Y$, where $X$ and $Y$ are independent and Poisson with means $\lambda$ and $\nu$.

## Conditioning and martingales

7. Let $X$ and $Y$ be independent with the law $N(0, 1)$, and let $S = X + Y$. Find $\mathbb{E}[X \mid S]$ and the conditional law of $X$ given $S = s$.
8. A simple symmetric random walk on $\{0, 1, \ldots, 10\}$ starts at 3 and stops when it first reaches 0 or 10. Use martingales and optional stopping to find the probability that it stops at 10, and the mean time until it stops.
9. Let $S_n$ be the simple symmetric random walk with $S_0 = 0$. Use Doob's maximal inequality to bound $\mathbb{P}(\max_{k \le 100} \lvert S_k \rvert \ge 20)$. Which submartingale do you use?
10. A branching process starts with $Z_0 = 1$, and each individual has 0 children with probability $\frac14$ and 2 children with probability $\frac34$. Let $m$ be the mean number of children. Show that $W_n = Z_n / m^n$ is a martingale, and say why it converges almost surely. Find the probability that the process dies out, and deduce a lower bound for $\mathbb{P}(\lim W_n = 0)$.

## Markov processes and Brownian motion

11. A chain on the states $\{1, 2, 3\}$ has the transition matrix
$$ P = \begin{pmatrix} \frac12 & \frac12 & 0 \\ \frac14 & \frac12 & \frac14 \\ 0 & \frac12 & \frac12 \end{pmatrix} . $$
Find its stationary law. Does the law of $X_n$ converge to it from every start?
12. Let $N_t$ be a Poisson process of rate 2, and let $T_1$ be the time of its first arrival. Find the law of $T_1$ and its mean. Compute $\mathbb{P}(N_1 = 3)$. Given $N_1 = 1$, what is the law of $T_1$?
13. An M/M/1 queue has the arrival rate $\lambda = 1$ and the service rate $\mu = 2$. Find the stationary law of the number of customers in the system, and its mean. Granting Little's law, find the mean time that a customer spends in the system.
14. Let $(B_t)$ be a Brownian motion. Compute $\operatorname{Cov}(B_s, B_t)$ for $s, t \ge 0$, and the variance of $B_1 + B_4$.
15. For $0 \le s < t$, what is the law of $B_t - B_s$, and is it independent of $B_s$? Compute $\mathbb{P}(B_3 - B_1 > 2)$.
