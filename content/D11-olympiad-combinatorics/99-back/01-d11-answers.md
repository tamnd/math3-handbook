---
title: Answers to the test
---

## Are you ready?

These are the answers to @sec:d11-are-you-ready at the start of the book. After each answer, the brackets name the section of F1 or D1 that teaches the skill. If you missed a question, read that section, and then do the question again.

1. For $n = 1$ both sides are 1. If $1 + 3 + \dots + (2n - 1) = n^2$, then adding $2n + 1$ gives $n^2 + 2n + 1 = (n + 1)^2$, which is the statement for $n + 1$. (F1, Sections 7.1 and 7.2.)
2. The cases $12 = 4 + 4 + 4$, $13 = 4 + 4 + 5$, $14 = 4 + 5 + 5$ and $15 = 5 + 5 + 5$ hold. Let $n \ge 16$, and suppose that the statement holds for all integers from 12 to $n - 1$. Then $n - 4 \ge 12$ is a sum of fours and fives, and one more four gives $n$. (F1, Section 7.3.)
3. Suppose that $x^2 - y^2 = 1$ with $x, y \ge 1$. Then $(x - y)(x + y) = 1$. The factor $x + y$ is a positive integer, so $x - y$ is positive too, and both factors are positive integers with the product 1. So $x + y = 1$. But $x + y \ge 2$, a contradiction. (F1, Section 3.4.)
4. The set of divisors of $n$ that are greater than 1 contains $n$, so it is not empty, and by the well-ordering principle it has a least element $d$. If $d$ were not prime, then $d = ab$ with $1 < a < d$. Then $a$ divides $n$ and $a < d$, which contradicts the choice of $d$. So $d$ is a prime divisor of $n$. (F1, Sections 7.4 and 9.1.)
5. $2^3 = 8 \equiv 1 \pmod 7$, so $2^{99} = (2^3)^{33} \equiv 1$ and $2^{100} \equiv 2$. The remainder is 2. (F1, Section 9.4.)
6. Write $n = a_k 10^k + \dots + a_1 10 + a_0$ with digits $a_i$. Since $10 \equiv 1 \pmod 9$, each $10^i \equiv 1$, so $n \equiv a_k + \dots + a_1 + a_0 \pmod 9$. (F1, Sections 8.6 and 9.4.)
7. There are five remainders after division by 5, and six integers. By the pigeonhole principle two of the integers have the same remainder, and their difference is divisible by 5. (F1, Section 10.2; D1, Section 4.1.)
8. $\binom{10}{3} = \frac{10 \cdot 9 \cdot 8}{3 \cdot 2 \cdot 1} = 120$. A set with $n$ elements has $2^n$ subsets, since each element is in the subset or not. Counted by size, there are $\binom{n}{k}$ subsets with $k$ elements, for $k = 0, 1, \dots, n$. The two counts are equal. (D1, Sections 1.5, 3.1 and 3.2.)
9. With 20 people, yes. The sum of the degrees is $20 \cdot 3 = 60$, which is even, and such a graph exists. Put 10 people on each of two circles. Each person shakes hands with the two neighbours on the same circle and with the person in the same place on the other circle. With 21 people, no. The sum of the degrees would be $63$, but by the handshake lemma it is twice the number of handshakes, so it is even. (D1, Sections 1.6 and 9.3.)
10. The last tile covers one square or two, so $a_n = a_{n-1} + a_{n-2}$ for $n \ge 3$, with $a_1 = 1$ and $a_2 = 2$. The values are $1, 2, 3, 5, 8, 13, 21, 34, 55, 89$, so $a_{10} = 89$. These are the Fibonacci numbers, shifted by one place. (D1, Section 6.1; F1, Section 7.5.)
11. A path has 8 steps, of which 4 go to the right, so there are $\binom{8}{4} = 70$ paths. The paths that never go above the line are counted by the Catalan number $C_4 = \frac{1}{5} \binom{8}{4} = 14$. (D1, Sections 3.5 and 7.4.)
12. A tree with $n$ vertices has $n - 1$ edges, so this tree has 9 edges, and the sum of its degrees is 18. Each vertex has degree at least 1, since the tree is connected and has more than one vertex. If at most one vertex had degree 1, the sum of the degrees would be at least $1 + 2 \cdot 9 = 19$. So at least two vertices are leaves. (D1, Sections 11.1 and 11.2.)
13. The cube graph is bipartite: put the strings with an even number of ones on one side and the others on the other side. An edge changes one bit, so it changes the number of ones by 1 and joins the two sides. $K_4$ is not bipartite, since it contains a triangle, and a bipartite graph has no cycle of odd length. (D1, Sections 9.4 and 10.7.)
14. No. The three students A, B and C can do only the two jobs 1 and 2 between them. Hall's condition asks that every set of students can do at least as many jobs as it has members, and this set breaks it. (D1, Section 12.2.)
15. Take one person $p$. Of the other five, at least three know $p$ or at least three do not know $p$, by the pigeonhole principle. Say that $a$, $b$ and $c$ know $p$; the other case is the same with the words exchanged. If two of $a$, $b$ and $c$ know each other, they form with $p$ three people who all know each other. If not, then $a$, $b$ and $c$ all do not know each other. (D1, Section 14.1.)
