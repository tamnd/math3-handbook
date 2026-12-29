---
title: Are you ready?
---

This test checks the skills that this book uses from P1 Probability, P3 Probability Theory, D12 Algorithms, D4 Probabilistic Method, D1 Discrete Mathematics, A1 Linear Algebra and P4 Stochastic Processes. It has 16 questions. Do them with a pencil, and use a calculator only for a last decimal number. Most people need about 75 minutes. The answers are at the back of the book, in @sec:d15-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1 to 5 are needed from Chapter 1 on, and Questions 6 and 7 for Chapter 1. Questions 8 and 9 are needed for Chapter 8, Question 10 for Chapters 4 and 11, Question 11 for Chapter 1, and Question 12 for Chapters 4 and 12. Questions 13 to 16 are needed for Parts III and IV only, that is, from Chapter 8 on.

## Probability

1. Let $\sigma$ be a uniform random permutation of $\{1, \dots, 10\}$. Find the expected number of $i$ with $\sigma(i) = i$. Then find the expected number of $i \le 9$ with $\sigma(i + 1) = \sigma(i) + 1$.
2. A program always gives a correct answer, and its mean running time is 2 seconds on each input. Bound the probability that one run takes 10 seconds or more. You stop the program after 10 seconds and start it again with new random bits. Bound the probability that the first three tries are all stopped.
3. You toss a fair coin 100 times. Use the inequality of Chebyshev to bound the probability that the number of heads differs from 50 by 10 or more.
4. Let $S_n$ be the number of heads in $n$ tosses of a fair coin. Use the bound of Chernoff, $\mathbb{P}(S_n \ge a) \le e^{-ta}\, \mathbb{E}[e^{t S_n}]$ for $t \ge 0$, to prove $\mathbb{P}(S_n \ge 0.6\, n) \le e^{-nD}$ with $D = 0.6 \ln 1.2 + 0.4 \ln 0.8$. Compute the bound for $n = 100$.
5. A walk on the integers starts at 3. In each step it moves to the right or to the left by 1, each with probability $\frac12$, independently. It stops when it reaches 0 or 10. Find the probability that it stops at 10, and the mean number of steps.

## Running times

6. Randomized quicksort chooses each pivot uniformly at random. Find by hand the mean number of comparisons on 3 distinct keys. Check your answer with the formula $2(n + 1)H_n - 4n$.
7. Solve the recurrence $T(n) = 2T(n/\sqrt 2) + n^2$ up to a constant factor.

## The probabilistic method

8. Each clause of a formula has exactly 10 literals with 10 different variables. Each clause shares a variable with at most $d$ other clauses. Find the largest $d$ for which the symmetric local lemma proves that the formula is satisfiable.
9. Prove that the edges of the complete graph $K_{100}$ can be coloured red and blue so that no 10 vertices span a complete graph of one colour.

## Graphs

10. A bipartite graph has the vertices $a, b, c, d$ on the left and $1, 2, 3, 4$ on the right. The neighbours are $a: \{1, 2\}$, $b: \{1\}$, $c: \{1, 2\}$ and $d: \{3, 4\}$. Is there a matching that covers the left side? Answer with the theorem of Hall, and find a largest matching.
11. A cut of a graph with the vertex set $V$ is the set of edges between $S$ and $V \setminus S$, for a set $S$ with $\emptyset \ne S \ne V$. The sets $S$ and $V \setminus S$ give the same cut. Find the smallest size of a cut of the complete graph $K_4$ and of the cycle $C_6$, and the number of cuts of each graph with this size.

## Determinants

12. Compute the determinant of the 3 by 3 matrix with zeros on the diagonal and ones off the diagonal. Then compute the same sum over the six permutations without the signs. Do the same for the 3 by 3 matrix of ones.

## Markov chains

Questions 13 to 16 are needed for Parts III and IV only.

13. The lazy random walk on the star $K_{1,3}$ stays where it is with probability $\frac12$, and otherwise moves to a uniform neighbour. Find its stationary law.
14. Find the distance in total variation between the laws $\mu = (\frac12, \frac12, 0)$ and $\nu = (\frac13, \frac13, \frac13)$ on three points.
15. The lazy walk on the hypercube $\{0, 1\}^{10}$ chooses a uniform coordinate and sets it to a fair random bit. Couple two copies of the walk, and use the coupling to bound the mixing time $t_{\mathrm{mix}}(\frac14)$.
16. A chain has $t_{\mathrm{mix}}(\frac14) = 50$. Bound $t_{\mathrm{mix}}(0.001)$.
