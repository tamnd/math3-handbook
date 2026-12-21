---
title: Milestone check
---

This check tests the milestone of the book. At the milestone you can count finite objects and prove the first theorems on graphs. You can also measure the cost of an algorithm with the master theorem, and prove that Dijkstra's algorithm is correct. It has 17 questions, one for each chapter and two for the last chapter, in the four parts of the book. Do them with a pencil, and use the programs of the book only to check an answer. Most people need about 90 minutes. The answers are in @sec:d1-milestone-answers, and each answer names the sections to read again.

## Counting

1. A password has 6 characters, each a letter from the 26 letters or a digit from the 10 digits. How many passwords contain at least one digit? Name the rules that you use.
2. How many words can you make from all nine letters of COMMITTEE? How many solutions does $x_1 + x_2 + x_3 = 15$ have in integers with $x_1 \ge 2$, $x_2 \ge 3$ and $x_3 \ge 0$?
3. Prove by counting that $\sum_{k=0}^{n} k^2 \binom{n}{k} = n(n + 1) \, 2^{n-2}$ for $n \ge 2$. Then count the lattice paths from $(0, 0)$ to $(5, 3)$ with unit steps right and up, and the ones among them that do not pass through $(2, 2)$.
4. Prove that every sequence of 17 distinct real numbers has an increasing or a decreasing subsequence of length 5. Give a sequence of 16 distinct numbers that has neither.
5. Compute the number $D_5$ of derangements of $[5]$. How many integers in $\{1, \dots, 105\}$ are divisible by none of 3, 5 and 7?

## Recurrences and generating functions

6. Solve the recurrence $a_n = 5a_{n-1} - 6a_{n-2}$ with $a_0 = 1$ and $a_1 = 4$. Then solve $b_n = 4b_{n-1} - 4b_{n-2}$ with $b_0 = 1$ and $b_1 = 4$. Check each formula at $n = 2$.
7. In how many ways can a convex polygon with 7 corners be cut into triangles by diagonals that do not cross? Then list the partitions of 7 into distinct parts and the partitions of 7 into odd parts, and name the theorem that says that the two counts agree.
8. Compute $S(6, 4)$ with the recurrence for the Stirling numbers of the second kind. Count the surjections from $[6]$ to $[4]$ by inclusion and exclusion, and explain why the answer is $4! \, S(6, 4)$. What is the Bell number $B_5$?

## Graphs

9. Use the Havel-Hakimi test to decide whether the lists $(6, 6, 5, 4, 3, 2, 2)$ and $(4, 3, 3, 2, 2)$ are the degree lists of simple graphs. Draw a graph for each list that is one.
10. Does $K_{2,3}$ have an Eulerian circuit, an Eulerian trail, a Hamiltonian cycle or a Hamiltonian path? Prove each answer.
11. Find the Prüfer code of the tree on $[6]$ with the edges $12$, $13$, $34$, $35$ and $56$. Which tree on $[6]$ has the code $(4, 4, 4, 4)$? How many trees are there on the vertex set $[5]$?
12. The bipartite graph $G$ has the parts $\{x_1, x_2, x_3, x_4\}$ and $\{y_1, y_2, y_3, y_4\}$, and the edges $x_1 y_1$, $x_1 y_2$, $x_2 y_1$, $x_3 y_1$, $x_4 y_2$, $x_4 y_3$ and $x_4 y_4$. Find a set that fails Hall's condition. Find a largest matching and a smallest vertex cover, and check Kőnig's theorem on them.
13. A connected plane graph has 8 vertices, and each of its faces is bounded by a triangle. How many edges and faces does it have? Prove that if $G$ is a simple graph with 11 vertices, then $G$ or its complement is not planar. The wheel $W_n$ is the cycle $C_n$ with one more vertex joined to all $n$ vertices of the cycle. Find the chromatic numbers of $W_5$ and $W_6$.
14. Prove that $R(3, 3) = 6$. Then use the split at a vertex to prove that $R(3, 4) \le 10$.

## Chance and cost

15. A fair coin is tossed 10 times. Find the expected number of $i \in \{1, \dots, 9\}$ such that the tosses $i$ and $i + 1$ both show heads. Then let $X$ be the number of heads in 100 tosses, and use Chebyshev's inequality to bound $\mathbb{P}(\lvert X - 50 \rvert \ge 10)$.
16. Use the master theorem to find the growth of $T(n)$ for $T(n) = 4T(n/2) + n^2$, $T(n) = 3T(n/2) + n$, $T(n) = 2T(n/2) + n^2$ and $T(n) = T(n/2) + 1$. Which of these is the cost of binary search?
17. The graph has the vertices $s, a, b, c, t$ and the edges $sa$, $sb$, $ab$, $ac$, $bc$, $at$ and $ct$, with the weights $w(sa) = 4$, $w(sb) = 1$, $w(ab) = 2$, $w(ac) = 1$, $w(bc) = 5$, $w(at) = 6$ and $w(ct) = 3$. Run Dijkstra's algorithm from $s$. Give the order in which it finishes the vertices, the distances, and a shortest path from $s$ to $t$. Which step of the proof of correctness uses that the weights are not negative?

## Where to start

If you get 13 or more right, you have reached the milestone. Then go on to the books in @sec:d1-where-next. If you miss questions in one part, read again the sections that their answers name, and do the questions of that part again a week later.
