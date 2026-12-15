---
title: Summary
---

- The natural numbers $\mathbb{N} = \{0, 1, 2, \dots\}$ start at 0 in this book. Their last property, the induction axiom, says that a subset of $\mathbb{N}$ that contains 0 and is closed under the successor $n \mapsto n + 1$ is all of $\mathbb{N}$ (@def:natural-numbers).
- A proof by induction proves $P(0)$, the base case, and $P(k) \Rightarrow P(k + 1)$ for each $k$, the inductive step; then $P(n)$ holds for each $n$ (@thm:induction). The start can be any $m$ in place of 0 (@cor:ind-start-at-m).
- Induction proves sums such as $1 + 2 + \dots + n = n(n + 1)/2$ (@prop:gauss-sum) and the geometric sum (@prop:finite-geometric-sum), inequalities such as Bernoulli's (@prop:bernoulli-inequality), divisibility facts and the tromino tilings. A stronger statement can be easier to prove, because it gives a stronger induction hypothesis.
- A wrong proof by induction often fails at the first step where the argument is used, as in the horses of @pit:ind-horses, or misses a base case.
- Strong induction assumes $P(0), \dots, P(k)$ to prove $P(k + 1)$ (@thm:strong-induction). It follows from ordinary induction, and it proves that each $n \geq 2$ is a product of primes. The number of base cases is set by how far back the step reaches.
- Each nonempty subset of $\mathbb{N}$ has a least element (@thm:well-ordering), and this principle gives induction back. It is the basis of the method of the least counterexample, as in the proof that $\sqrt{2}$ is irrational by the least denominator.
- A recursive definition gives a start value and a rule for the next value from the earlier ones; it defines at most one sequence (@prop:recursion-unique). Sum and product notation, powers, the factorial and the Fibonacci numbers have definitions of this kind, with the empty sum 0 and the empty product 1.
- The recursion for $F_n$, run as written, makes $2F_{n+1} - 1$ calls; the iteration of @alg:fib-iter makes $n$ additions. Induction proves a loop invariant.
- Pascal's rule defines the binomial coefficients (@def:binomial-coefficient). They equal $n!/(k!(n - k)!)$, they count the subsets with $k$ elements, and they are the numbers in $(a + b)^n = \sum_{k} \binom{n}{k} a^k b^{n-k}$ (@thm:binomial-theorem).
- In Lean, `induction n with | zero => ... | succ k ih => ...` gives the base case and the inductive step with its hypothesis `ih`; `Finset.sum_range_succ` is the recursive rule of the sum.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbb{N}$ | the set of the natural numbers 0, 1, 2, and so on | @sec:natural-numbers |
| $\sum_{i=1}^{n} a_i$ | the sum of the terms $a_i$ for $i$ from 1 to $n$, with the empty sum 0 | @sec:recursive-definitions |
| $\prod_{i=1}^{n} a_i$ | the product of the terms $a_i$ for $i$ from 1 to $n$, with the empty product 1 | @sec:recursive-definitions |
| $n!$ | the factorial of $n$, the product of the numbers 1 to $n$, with $0! = 1$ | @sec:recursive-definitions |
| $F_n$ | the Fibonacci number with index $n$ | @sec:recursive-definitions |
| $\binom{n}{k}$ | the binomial coefficient $n$ choose $k$ | @sec:binomial-theorem |
