---
title: Milestone check
---

This check tests the milestone of the book: you can invert a power series with the Lagrange inversion formula, and you can count plane trees, labelled forests and trees with given degrees with it. It also tests the methods that lead there. It has 15 questions, one or two for each chapter, in the five parts of the book. Do them with a pencil, and use the programs of the book only to check an answer. Most people need about 90 minutes. The answers are in @sec:d2-milestone-answers, and each answer names the sections to read again.

## Bijections and paths

1. Use the toggle of $n$ to prove that $\sum_{k=0}^{m} (-1)^k \binom{n}{k} = (-1)^m \binom{n-1}{m}$ for $n \ge 1$ and $0 \le m < n$. Which sets does the toggle fix? Then use the cycle lemma to count the words with seven letters $+1$ and three letters $-2$ whose partial sums are all positive.
2. The paths below use unit steps east and north. Use the Lindström-Gessel-Viennot lemma to count the pairs of paths, one from $A_1 = (0, 1)$ to $B_1 = (2, 3)$ and one from $A_2 = (1, 0)$ to $B_2 = (3, 2)$, that have no point in common. Why does a path from $A_1$ to $B_2$ always meet a path from $A_2$ to $B_1$? Compare your count with MacMahon's box formula for $a = b = c = 2$.
3. Compute $\det(C_{i+j})_{i,j=0}^{2}$ and $\det(C_{i+j+2})_{i,j=0}^{1}$, where $C_k$ is a Catalan number. For the first determinant, describe the only nonintersecting family of paths that the lemma counts.

## Permutations and partitions

4. For $w = 31524$, find $\operatorname{inv}(w)$, the Lehmer code $L(w)$, the descent set and $\operatorname{maj}(w)$. How many permutations of $[4]$ have exactly one descent, and how many have exactly one excedance? How many $w \in S_4$ have $\operatorname{maj}(w) = 2$? Use a theorem, not a list.
5. Compute the Gaussian binomial coefficient $\binom{4}{2}_q$ as a polynomial in $q$. Read its coefficients as counts of partitions in a box, and list the partitions. Then find the number of subspaces of dimension 2 of $\mathbb{F}_2^4$.
6. List the partitions of 7 into distinct parts, and of 8 into distinct parts. In each case, compare the number with an even number of parts and the number with an odd number of parts, and explain the result by the pentagonal number theorem. Then compute $p(10)$ from $p(0), \dots, p(9) = 1, 1, 2, 3, 5, 7, 11, 15, 22, 30$ by Euler's recurrence.

## Generating functions

7. Let $t_n$ be the number of domino tilings of a $3 \times n$ strip. Why is $t_n = 0$ for odd $n$? Compute $t_4$ and $t_6$ from the recurrence $t_n = 4 t_{n-2} - t_{n-4}$, and find the growth rate of $t_{2m}$ as $m$ grows.
8. Use the symbolic method to find the generating function of the compositions of $n$ into odd parts, and the number of them for $n = 6$. Then find the generating function of the partitions of $n$ with all parts at most 3, and the number of them for $n = 6$.
9. Find the exponential generating function of the involutions of $[n]$, and the number of involutions of $[5]$. Then use the logarithm of the series of all labelled graphs to find the number of connected labelled graphs on $[4]$.

## Order and symmetry

10. Find $\mu(1, 12)$ and $\mu(1, 30)$ in the order of the divisors, and $\mu(\hat{0}, \hat{1})$ in the partition lattice $\Pi_4$. Then use Möbius inversion to count the Lyndon words of length 6 over two letters.
11. Count the necklaces of 6 beads in 2 colours, where two necklaces that differ by a turn are the same. Then count the bracelets, where a reflection is also allowed.
12. Write the cycle index of the action of $S_4$ on the 6 pairs of vertices. Use it to count the graphs on 4 vertices up to isomorphism, and the graphs on 4 vertices with 3 edges up to isomorphism.

## Asymptotics and inversion

13. The compositions of $n$ into parts 1 and 2 have the generating function $1/(1 - x - x^2)$. Find its dominant pole, and give an asymptotic formula for the number of compositions. Then compare the number $a_4$ of ordered set partitions of $[4]$ with the estimate $n! / \bigl(2 (\log 2)^{n+1}\bigr)$. Finally, use the saddle point bound for $e^x$ to prove that $n! \ge (n/e)^n$.
14. Let $T(x) = x \, (1 + T(x))^3$. Use the Lagrange inversion formula to find $[x^n] \, T$ and $[x^3] \, T^2$, and say what $[x^n] \, T$ counts. Then count the plane trees with two nodes with 3 children, one node with 1 child, and no other nodes with children.
15. Use the equation $T = x e^T$ and the Lagrange inversion formula to prove Cayley's formula again. Then count the rooted forests on $[5]$ with 2 trees, and the trees on $[6]$ in which the vertices $1, \dots, 6$ have the degrees $3, 2, 2, 1, 1, 1$.

## Where to start

If you get 12 or more right, you have reached the milestone. Then go on to the books in @sec:d2-where-next. If you miss questions in one part, read again the sections that their answers name, and do the questions of that part again a week later.
