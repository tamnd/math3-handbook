---
title: Summary
---

1. A pattern that holds in many cases can fail later. The number $n^2 + n + 41$ is prime for $n = 0$ to $39$ but $p(40) = 41^2$, and $2^{32} + 1$ is divisible by 641. Checks can refute a statement but never prove it for all $n$.
2. The principle of induction: if $P(1)$ is true, and $P(n)$ implies $P(n + 1)$ for every $n \ge 1$, then $P(n)$ is true for every $n \ge 1$. It follows from the fact that every non-empty set of whole numbers has a least element.
3. A proof by induction has a base case, the proof of $P(1)$, and an induction step, the proof that $P(n)$ implies $P(n + 1)$. In the step, the assumption $P(n)$ is the induction hypothesis.
4. Write the step in this order: assume $P(n)$, write the target $P(n + 1)$ in full, start from one side of the target, use the hypothesis, and reach the other side. Never assume the target.
5. For a sum, the sum up to $n + 1$ is the sum up to $n$ plus the term with $n + 1$ in place of $n$. Induction proves the Gauss sum, the sum of odd numbers, the geometric sum and $\frac12 + \dots + \frac1{2^n} = 1 - \frac1{2^n}$.
6. Induction proves a formula but does not find it. Compute the first values, guess, then prove. The tower puzzle has $M_{n + 1} = 2M_n + 1$, and induction proves $M_n = 2^n - 1$.
7. For divisibility, write the expression for $n + 1$ as the expression for $n$ plus a multiple of the divisor: $n^3 + 2n$ is divisible by 3, and $5^n - 1$ by 4.
8. A row of dominoes can start at any whole number $m$. So $2^n > n^2$ for $n \ge 5$ and $1 \cdot 2 \cdots n > 2^n$ for $n \ge 4$.
9. Both parts are needed. "$n^2 + n$ is odd" has a step but no base case. Euler's primes have a base but no step. The horses fail because the step does not work for $n = 1$.
10. In strong induction the step may use all of $P(m), \dots, P(n)$. It proves that every $n \ge 2$ is a product of primes, and with two base cases it proves facts about the Fibonacci numbers. The proofs of Chapter 7 for the tower puzzle and for the formula of Binet are proofs by induction, and induction proves the identity of Cassini $F_{n + 1}F_{n - 1} - F_n^2 = (-1)^n$.
