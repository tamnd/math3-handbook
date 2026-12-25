---
title: Are you ready?
---

This test checks the skills that this book uses from P1 Probability, N3 Real Analysis, N1 Calculus and D1 Discrete Mathematics. It has 15 questions. Do them with a pencil and a simple calculator. Most people need about 60 minutes. The answers are at the back of the book, in @sec:p5-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1, 2, 3, 7, 11 and 12 are needed for Chapter 1. Questions 13 and 14 are needed for Chapters 2 and 7, and Question 15 for Chapter 3. Questions 4, 6, 8 and 10 are needed for Chapter 4, Question 5 for Chapter 9, and Question 9 for Chapter 10.

## Random variables and means

1. The pair $(X, Y)$ has $X \in \{1, 2\}$ and $Y \in \{1, 2, 3\}$. For $X = 1$ the joint probabilities are 0.3, 0.1 and 0.1, and for $X = 2$ they are 0.05, 0.25 and 0.2. Find the law of $X$ and the law of $Y$. Find the conditional law of $X$ given $Y = 2$. Are $X$ and $Y$ independent?
2. A random letter $X$ is a, b or c with the probabilities $p(a) = \frac12$, $p(b) = \frac14$ and $p(c) = \frac14$. Find the mean of $\frac{1}{p(X)}$ and the mean of $\log_2 \frac{1}{p(X)}$.
3. The variable $X$ is 1 or 3, each with probability $\frac12$. Compute $\mathbb{E} \ln X$ and $\ln \mathbb{E} X$. Which of the two is larger for each positive random variable with a finite mean? When are they equal, for a variable with finitely many values?

## Many trials

4. A coin shows a one with probability 0.1. It is tossed 1000 times, and $S$ is the number of ones. Find the mean and the variance of $S$. Bound $\mathbb{P}(\lvert S - 100 \rvert \ge 30)$ with Chebyshev's inequality and then with Hoeffding's inequality. Do the same for 100 in place of 30.
5. There are $2^{20}$ events, and each has probability at most $2^{-30}$. Bound the probability that at least one of them happens. Did you need that the events are independent?
6. Let $X_1, X_2, \ldots$ be independent letters with the same law on a finite set, and let $f$ be a real function on this set. In which two senses do the means $\frac1n \sum_{i \le n} f(X_i)$ converge, and to what? The events $A_1, A_2, \ldots$ have $\mathbb{P}(A_n) \le \frac{1}{n^2}$. What is the probability that infinitely many of them happen?
7. You roll a fair die and see the number $N$. Then you toss $N$ fair coins. Find the mean number of heads, and name the rule that you use.
8. Take $S$ from Question 4. Find $\mathbb{P}(S \le 115)$ approximately with the central limit theorem. You may use $\Phi(1.63) \approx 0.948$ for the standard normal distribution function $\Phi$.
9. The variables $X$ and $Z$ are independent and normal with mean 0, with the variances $P$ and $N$. What is the law of $X + Z$? Write its density. What is the mean of $(X + Z)^2$?
10. A chain has two states. From state 1 it goes to 1 with probability 0.9 and to 2 with probability 0.1. From state 2 it goes to 1 with probability 0.4 and to 2 with probability 0.6. Find its stationary law. In the long run, which part of the steps goes from state 1 to state 2?

## Functions, series and compact sets

11. Let $f(t) = t \ln t$ for $t > 0$. Show that $f$ is convex. Find the limit of $f(t)$ for $t \to 0$. Show that $\ln t \le t - 1$ for all $t > 0$, with equality only at $t = 1$.
12. Show that $\sum_{k \ge 1} k \, 2^{-k} = 2$. Write each term as a sum of $k$ equal numbers, and add in another order. Why is this allowed?
13. Let $\Delta$ be the set of all points $(p_1, p_2, p_3)$ of $\mathbb{R}^3$ with $p_i \ge 0$ and $p_1 + p_2 + p_3 = 1$. Why does each continuous real function on $\Delta$ have a largest value? Does this stay true if you ask for $p_i > 0$?
14. Let $g(t) = -t \ln t$ for $0 < t \le 1$, and $g(0) = 0$. Is $g$ uniformly continuous on $[0, 1]$? Is it a Lipschitz map?

## Graphs

15. An independent set is a set of vertices without an edge between any two of them. The empty set is one. How many independent sets does the cycle graph $C_6$ have? How many perfect matchings does it have? Why is it a bipartite graph?
