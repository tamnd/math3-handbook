---
title: Are you ready?
---

This test checks the skills that this book uses from D1 Discrete Mathematics, D3 Graph Theory, P1 Probability and P3 Probability Theory. It has 15 questions. Do them with a pencil and no computer; a calculator for $e^x$ and $\ln x$ helps in questions 4, 6 and 14. Most people need about 45 minutes. The answers are at the back of the book, in @sec:d4-answers, and each answer names the section of D1, D3, P1 or P3 that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1, 2, 7, 10, 11 and 13 are needed from Chapter 1 on. Questions 8, 9 and 12 are needed for Chapters 2 and 6, and questions 3, 14 and 15 for Chapters 3, 4, 9 and 11. Question 4 is needed from Chapter 4 on, and questions 5 and 6 for Chapters 7 to 11.

## Means and variances

1. Each of the 45 pairs among 10 people is a pair of friends with probability 1/2, independently of the other pairs. Find the mean number of triples of people in which all three are friends. Write the count as a sum of indicator variables.
2. Let $X$ be a binomial variable with $n = 48$ and $p = 1/4$. Find its mean and its variance. Bound $\mathbb{P}(X \ge 24)$ by Markov's inequality and by Chebyshev's inequality. Which bound is better?
3. Let $B_1$ and $B_2$ be independent fair bits, and let $B_3 = B_1 + B_2 \bmod 2$. Show that $B_1$, $B_2$, $B_3$ are pairwise independent but not independent. Find the variance of $B_1 + B_2 + B_3$ in two ways: from the law of the sum, and as a sum of variances.

## Tails and martingales

4. Toss 100 fair coins, and let $S$ be the number of heads. Bound $\mathbb{P}(S \ge 60)$ by Chernoff's bound $e^{-n D(a \| p)}$, where $D(a \| p) = a \ln(a/p) + (1 - a) \ln((1 - a)/(1 - p))$. Compare it with the bound of Chebyshev's inequality.
5. Toss three fair coins. Let $X$ be the number of heads, and let $X_1$ be 1 if the first coin shows heads and 0 if not. Find $\mathbb{E}(X \mid X_1)$ and $\mathbb{E}(X^2 \mid X_1)$ as functions of $X_1$.
6. A martingale has $M_0 = 0$ and $|M_k - M_{k-1}| \le 1$ for $k = 1, \dots, 100$. Use the inequality of Azuma and Hoeffding to bound $\mathbb{P}(M_{100} \ge 30)$ and $\mathbb{P}(|M_{100}| \ge 30)$.

## Graphs and tournaments

7. Show that every coloring of the edges of $K_6$ in red and blue has a triangle with all three edges of one color. Give a coloring of the edges of $K_5$ with no such triangle. What does this say about the Ramsey number $R(3, 3)$?
8. Find the clique number $\omega$, the independence number $\alpha$ and the chromatic number $\chi$ of the cycle $C_5$. Check that $\chi \ge n/\alpha$.
9. What is the largest number of edges of a graph on 9 vertices with no $K_4$? Which graph has this many edges, and what does Turán's bound $(1 - 1/r) n^2/2$ give here?
10. Is $(0, 2, 2, 3, 3)$ the score sequence of a tournament on 5 players? Is $(0, 1, 1, 4, 4)$? Give a tournament for each sequence that is one.
11. A king of a tournament is a player who reaches every other player by a directed path of length at most 2. Show that a player with the largest score is a king.
12. The Petersen graph has the 2-subsets of $\{1, 2, 3, 4, 5\}$ as vertices, with two subsets adjacent when they are disjoint. Show that it has no cycle of length 3 or 4, and find a cycle of length 5. What is its girth?
13. Show that the cycle $C_4 = K_{2,2}$ can be colored from any lists of 2 colors at its vertices, so that its choice number is 2. Then give lists of 2 colors on $K_{3,3}$ from which it cannot be colored.

## Limits

14. Let $X$ be a binomial variable with $n = 1000$ and $p = 0.002$. Which Poisson law approximates it? Compare $\mathbb{P}(X = 0)$ with its Poisson approximation.
15. Events $A_1, A_2, \dots$ have $\mathbb{P}(A_n) = 1/n^2$. Show that with probability 1 only finitely many of them occur. Do you need the events to be independent? What can you say when $\mathbb{P}(A_n) = 1/n$?
