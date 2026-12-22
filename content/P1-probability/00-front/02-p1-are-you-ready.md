---
title: Are you ready?
---

This test checks the skills that this book uses from N1 Calculus and D1 Discrete Mathematics, and a few from F1 Proofs. It has 15 questions. Do them with a pencil and no computer. Most people need about 40 minutes. The answers are at the back of the book, in @sec:p1-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1, 2 and 9 are needed from Chapter 1 on, Question 3 from Chapter 2, and Question 8 from Chapter 3. Questions 4 and 5 are needed for Chapter 4, and Question 11 for Chapters 3, 4 and 6. Question 10 is needed for Chapters 5 and 9, Question 12 for Chapter 6, and Question 13 for Chapters 5 and 11. Question 14 is needed for Chapters 10 and 11, Question 15 for Chapters 11 and 12, and Questions 6 and 7 for Chapter 12.

## Counting and finite probability

1. Five fair coins are tossed. What is the probability of exactly two heads?
2. How many of the integers $1, 2, \ldots, 100$ are divisible by 2 or by 3?
3. Two fair dice are rolled. Given that the sum is 8, what is the probability that the first die shows 6? Are the events "the first die is even" and "the sum is 7" independent?
4. A random permutation of $\{1, 2, \ldots, n\}$ is chosen, with all $n!$ permutations equally likely. A fixed point is a number $i$ that the permutation sends to $i$. Find the expected number of fixed points, with indicator variables.
5. A fair coin is tossed 100 times, and $X$ is the number of heads. Find the variance of $X$. Use Chebyshev's inequality to bound $\mathbb{P}(|X - 50| \ge 10)$.

## Recurrences and graphs

6. Solve the recurrence $a_n = a_{n - 1} + 2 a_{n - 2}$ for $n \ge 2$, with $a_0 = 0$ and $a_1 = 1$.
7. In the cycle graph $C_6$, how many walks of length 2 go from a fixed vertex back to itself? Does $C_6$ have a closed walk of odd length? Which of $C_5$ and $C_6$ is bipartite?

## Sets and functions

8. Let $f : A \to B$ be a function, and let $T, U \subseteq B$ and $S, S' \subseteq A$. Show that $f^{-1}(T \cap U) = f^{-1}(T) \cap f^{-1}(U)$ and $f^{-1}(B \setminus T) = A \setminus f^{-1}(T)$. Is $f(S \cap S') = f(S) \cap f(S')$ for every $f$? Prove it or give a counterexample.

## Series, integrals and limits

9. Which of the series $\sum_{k \ge 1} \frac{1}{k^2}$, $\sum_{k \ge 1} \frac{1}{k}$ and $\sum_{k \ge 1} \frac{(-1)^{k + 1}}{k}$ converge? Which converge absolutely?
10. For $|x| < 1$, find the sum of $\sum_{k \ge 1} k x^{k - 1}$. Deduce the value of $\sum_{k \ge 1} k \left(\frac{1}{2}\right)^k$.
11. Compute $\int_0^\infty x e^{-2x} \, dx$.
12. Given $\int_{-\infty}^\infty e^{-x^2} \, dx = \sqrt{\pi}$, compute $\int_{-\infty}^\infty e^{-x^2 / 2} \, dx$.
13. Find $\lim_{n \to \infty} \left(1 - \frac{3}{n}\right)^n$.
14. Write the Taylor expansion of $\ln(1 + x)$ at 0 up to the term in $x^2$, with a remainder $o(x^2)$. Use it to find the limit of $\left(1 + \frac{t}{\sqrt{n}}\right)^n e^{-t \sqrt{n}}$ as $n \to \infty$, for a fixed real $t$.
15. Use Stirling's formula to show that $\binom{2n}{n} / 4^n$ is close to $\frac{1}{\sqrt{\pi n}}$ for large $n$. Estimate the probability of exactly 50 heads in 100 tosses of a fair coin.
