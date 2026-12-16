---
title: Are you ready?
---

This test checks the skills that this book uses from D1 Discrete Mathematics, P1 Probability, N1 Calculus, F1 Proofs and school. It has 15 questions. Do them with a pencil and no computer. Most people need about 40 minutes. The answers are at the back of the book, in @sec:d12-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1 to 4 and 6 are needed from Chapter 1 on. Question 5 is needed for Chapter 2, questions 7 to 9 for Chapters 4, 6 and 9, question 10 for Chapters 5 and 7, and question 11 for Chapter 9. Questions 12 to 14 are needed for Chapters 1, 2, 4 and 10, and question 15 for Chapter 3.

## Growth and cost

1. Put these functions in order of growth, from the slowest to the fastest: $n^2$, $n \log_2 n$, $2^n$, $\sqrt{n}$, $n^3/1000$ and $\log_2 n$. Then prove that $3n^2 + 10n + 5 = \Theta(n^2)$.
2. Run the binary search of D1 on the list $2, 3, 5, 7, 11, 13, 17, 19, 23, 29$ (positions 0 to 9), first for $x = 19$ and then for $x = 4$. Which elements does it compare with $x$? State a property of $\mathit{lo}$ and $\mathit{hi}$ that holds before each round of the loop.
3. Merge the sorted lists $2, 5, 8$ and $1, 3, 9, 10$ as merge sort does. How many comparisons does the merge make? Write the recurrence for the number of comparisons of merge sort on $n$ numbers in the worst case.
4. Use the master theorem to find the order of growth of $T(n) = 4T(n/2) + n$, of $T(n) = 2T(n/2) + n$ and of $T(n) = T(n/2) + 1$.
5. Explain why each method that sorts three numbers by comparisons needs 3 comparisons in the worst case.
6. Let $T(1) = 1$ and $T(n) = 2T(n/2) + n$ for $n = 2, 4, 8, \dots$. Prove by induction on $k$ that $T(2^k) = 2^k (k + 1)$.

## Graphs

The graph $G$ has the vertices $a, b, c, d, e, f$ and the edges $ab$, $ac$, $bd$, $be$, $cd$ and $ef$.

7. Run breadth-first search on $G$ from $a$, and give the distance of each vertex from $a$.
8. Run depth-first search on $G$ from $a$, and take the neighbours of each vertex in alphabetical order. In which order does the search reach the vertices? Which edge of $G$ is not an edge of the search tree?
9. In another graph, the vertices are $s, a, b, c, t$ and the edges have the weights $w(sa) = 4$, $w(sb) = 1$, $w(ab) = 2$, $w(ac) = 1$, $w(bc) = 5$ and $w(ct) = 3$. Run Dijkstra's algorithm from $s$. In which order does it fix the vertices, and what is the distance from $s$ to $t$?
10. Run Kruskal's algorithm on the graph of question 9. Which edges does it take, and what is the weight of the tree? Which unions of sets does the union-find structure make?
11. Four workers and four jobs are given. Worker 1 can do the jobs $p$ and $q$, worker 2 can do $p$, worker 3 can do $p$ and $q$, and worker 4 can do $q$, $r$ and $s$. Use Hall's theorem to show that the workers cannot all get different jobs. Then give each of three workers a different job.

## Probability and sums

12. A permutation of $1, 2, \dots, n$ is chosen uniformly at random. Use indicator variables and the linearity of expectation to find the expected number of positions $i$ with $\pi(i) = i$, and the expected number of positions $i < n$ with $\pi(i) > \pi(i + 1)$.
13. A fair die is rolled until it shows a six. What is the probability that more than $k$ rolls are needed? What is the expected number of rolls?
14. Let $H_n = 1 + 1/2 + \dots + 1/n$. Compare the sum with an integral to prove that $\ln(n + 1) \le H_n \le 1 + \ln n$. Check the two bounds for $n = 4$.

## Complex numbers

15. Let $\omega = \cos(2\pi/8) + i \sin(2\pi/8)$. Write the eight numbers $\omega^0, \omega^1, \dots, \omega^7$ in the form $x + iy$. Show that their squares are the four numbers $1, i, -1, -i$, each one twice, and that $\omega^0 + \omega^1 + \dots + \omega^7 = 0$.
