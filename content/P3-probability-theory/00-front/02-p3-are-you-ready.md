---
title: Are you ready?
---

This test checks the skills that this book uses from P1 Probability and N6 Measure. It has 15 questions. Do them with a pencil and no computer. Most people need about 45 minutes. The answers are at the back of the book, in @sec:p3-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1 to 9 are needed from Chapter 1 on. Question 10 is needed for Chapters 1 and 3. Questions 11 and 12 are needed for Chapters 2, 3 and 4. Questions 13 and 14 are needed for Chapters 2 and 9. Question 15 is needed for Chapters 8, 9 and 11.

## Events and laws

1. On $\Omega = \{1, 2, 3, 4, 5, 6\}$, let $\mathcal{A}$ be the smallest σ-algebra that contains the events $\{1, 2\}$ and $\{1, 3\}$. Find the smallest nonempty events of $\mathcal{A}$, and count the events of $\mathcal{A}$.
2. Let $U$ be uniform on $(0, 1)$ and $\lambda > 0$. Find the distribution function of $X = -\frac{1}{\lambda} \log U$. Which law is it?
3. Let $X$ be geometric with $\mathbb{P}(X = k) = (1 - p)^{k - 1} p$ for $k = 1, 2, \ldots$, where $0 < p < 1$. Compute $\mathbb{E}[X]$ from the formula $\mathbb{E}[X] = \sum_{k \ge 0} \mathbb{P}(X > k)$.
4. Let $A_1, A_2, \ldots$ be events with $\mathbb{P}(A_n) = \frac{1}{n^2}$. What is the probability that infinitely many of them happen? Which theorem says so?

## Sums and limits

5. Let $X_1, X_2, \ldots$ be independent with mean $\mu$ and variance $\sigma^2$, and let $S_n = X_1 + \cdots + X_n$. Give an upper bound for $\mathbb{P}(|S_n / n - \mu| \ge \varepsilon)$, and deduce the weak law of large numbers.
6. Find the moment generating function of a Bernoulli variable with parameter $p$, and of a sum of $n$ independent such variables. Which law has the second moment generating function?
7. A fair coin is tossed 10 000 times. Use the central limit theorem to estimate the probability of at least 5100 heads.
8. Roll a fair die and let $N$ be the number shown. Then toss $N$ fair coins and let $H$ be the number of heads. Compute $\mathbb{E}[H]$ by conditioning on $N$.
9. A Markov chain on $\{1, 2\}$ has transition matrix $\begin{pmatrix} 1 - a & a \\ b & 1 - b \end{pmatrix}$ with $0 < a, b < 1$. Find its stationary distribution. Does the law of $X_n$ converge to it from every start?

## Measure and integral

10. Two probability measures $\mu$ and $\nu$ on the Borel sets of $\mathbb{R}$ give the same value to each half-line $(-\infty, x]$. Explain why $\mu = \nu$ on all Borel sets. Which property of the half-lines does the proof use?
11. Find $\lim_{n \to \infty} \int_0^\infty e^{-x} \cos(x / n) \, dx$ and name the theorem that lets you take the limit inside. Then let $f_n = n \cdot 1_{(0, 1/n)}$ on $[0, 1]$. Find $\lim f_n(x)$ at each point and $\lim \int_0^1 f_n \, dx$. Why does the same theorem not apply?
12. Let $X$ and $Y$ be independent and uniform on $[0, 1]$. Compute $\mathbb{E}[\max(X, Y)]$ as an integral over the unit square, and justify the iterated integral.
13. For which $p \ge 1$ is $f(x) = x^{-1/3}$ in $L^p(0, 1)$? Use Hölder's inequality to show that $\mathbb{E}|X| \le (\mathbb{E}[X^2])^{1/2}$ for every random variable $X$.
14. For $k \ge 0$ and $0 \le j < 2^k$, let $f_{k, j}$ be the indicator of $[j 2^{-k}, (j + 1) 2^{-k}]$ on $[0, 1]$, and list these functions in the order $f_{0,0}, f_{1,0}, f_{1,1}, f_{2,0}, \ldots$. Does the sequence converge to 0 in measure? At which points does it converge to 0? Find a subsequence that converges to 0 almost everywhere.
15. On $[0, 1]$ with Lebesgue measure $m$, let $\nu(A) = \int_A 2x \, dx$. Is $\nu$ absolutely continuous with respect to $m$, and what is $d\nu / dm$? Is the point mass $\delta_0$ absolutely continuous with respect to $m$?
