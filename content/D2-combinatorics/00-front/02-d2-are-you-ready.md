---
title: Are you ready?
---

This test checks the skills that this book uses from D1 Discrete Mathematics and A1 Linear Algebra. It has 15 questions. Do them with a pencil and no computer. Most people need about 45 minutes. The answers are at the back of the book, in @sec:d2-answers, and each answer names the section of D1 or A1 that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1 to 5 are needed from Chapter 1 on. Questions 6 to 9 are needed for Part III and Chapter 5, and question 7 again for Chapter 12. Questions 10 and 11 are needed for Chapters 8, 9 and 12. Questions 12 and 13 are needed for Chapters 1 to 3, and questions 14 and 15 for Chapter 6.

## Counting

1. Let $n \ge 1$. Find a bijection from the subsets of $\{1, \dots, n\}$ with an even number of elements to the subsets with an odd number of elements. How many subsets of each kind are there?
2. Count the pairs $(x, S)$ with $x \in S \subseteq \{1, \dots, n\}$ in two ways, and deduce that $\sum_{k=0}^{n} k \binom{n}{k} = n \, 2^{n-1}$.
3. How many lattice paths with steps E and N go from $(0, 0)$ to $(4, 3)$? How many of them pass through the point $(2, 2)$?
4. How many integers from 1 to 100 are divisible by none of 2, 3 and 5?
5. A derangement is a permutation with no fixed point. Give the formula of D1 for the number $D_n$ of derangements of $\{1, \dots, n\}$, and compute $D_4$ and $D_5$.

## Generating functions

6. Let $a_0 = 0$, $a_1 = 1$ and $a_n = 5a_{n-1} - 6a_{n-2}$ for $n \ge 2$. Find the generating function $A(x) = \sum_{n \ge 0} a_n x^n$ as a quotient of two polynomials, and then a formula for $a_n$.
7. How many words with four letters U and four letters D have, in each initial part, at least as many letters U as letters D? Give the formula for the Catalan number $C_n$, and the equation that its generating function $C(x)$ satisfies.
8. List the partitions of 6 into odd parts and the partitions of 6 into distinct parts. Write the generating function of the partitions of $n$ as an infinite product.
9. Every permutation of $\{1, \dots, n\}$ is a set of fixed points together with a derangement of the other elements. Use this to show that $n! = \sum_{k=0}^{n} \binom{n}{k} D_{n-k}$, and that the exponential generating function of the derangement numbers is $\hat{D}(x) = E(-x) / (1 - x)$, where $E(x) = \sum_{n \ge 0} x^n / n!$.

## Partitions and trees

10. Compute the Stirling numbers of the second kind $S(4, k)$ for $k = 1, 2, 3, 4$, and the Bell number $B_4$. State the recurrence for $S(n, k)$.
11. How many trees have the vertex set $\{1, 2, 3, 4\}$? Find the Prüfer code of the tree with the vertex set $\{1, 2, 3, 4, 5\}$ and the edges $12$, $23$, $24$ and $45$.

## Linear algebra

12. Write the determinant of a $3 \times 3$ matrix as a signed sum over the six permutations of $\{1, 2, 3\}$. Use this sum to compute the determinant of the matrix with 0 on the diagonal and 1 in all other places, and say which permutations give the terms that are not zero.
13. The permutation $w$ of $\{1, 2, 3, 4\}$ has $w(1), \dots, w(4)$ equal to $2, 4, 1, 3$. Count its inversions, find its sign, and write it in cycle notation.
14. Let $A$ be the adjacency matrix of the path with the vertices 1, 2 and 3 and the edges $12$ and $23$. Compute $A^2$ and $A^3$. How many walks of length 3 go from vertex 1 to vertex 2? List them.
15. Find the eigenvalues of $M = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix}$. Prove by induction that $M^n = \begin{bmatrix} F_{n+1} & F_n \\ F_n & F_{n-1} \end{bmatrix}$ for $n \ge 1$, where $F_0 = 0$, $F_1 = 1$ and $F_{n+1} = F_n + F_{n-1}$ are the Fibonacci numbers.
