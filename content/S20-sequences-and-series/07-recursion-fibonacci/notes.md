---
title: Notes
---

## History

Leonardo of Pisa, known today as Fibonacci, finished the Liber Abaci in 1202, and a second edition followed in 1228 [@oconnor1998fi]. The problem of the rabbits is in the third section of the book [@oconnor1998fi]. Laurence Sigler's English translation gives the problem and Leonardo's list of counts in the margin [@sigler2002, pages 404 and 405]. Édouard Lucas studied the sequence and its relative 1, 3, 4, 7, 11 at length in 1878 [@lucas1878].

The numbers are older than the rabbits. Parmanand Singh shows that Indian scholars of metre counted the rhythms of short and long syllables with these numbers. Virahanka, between 600 and 800, Gopala, before 1135, and Hemacandra, about 1150, all gave the rule that each count is the sum of the two before it [@singh1985].

Euclid defined the division of a line in extreme and mean ratio, our golden ratio. Kepler connected it with the ratios of the Fibonacci numbers in a letter of 1609, and the name "golden section" appears in print in 1835 [@oconnor2001gr]. The explicit formula of @thm:rcs-binet carries the name of Jacques Binet, who published it in 1843 in a memoir on linear difference equations [@binet1843]. De Moivre had found it in 1718 [@oconnor2015bi].

## Further reading

Graham, Knuth and Patashnik give a full section to the Fibonacci numbers, with Cassini's identity, the cut identity of @sec:rcs-counting and many more [@graham1994, Section 6.6]. The free OpenStax text treats recursive formulas and the Fibonacci numbers with worked examples [@abramson2021, section 11.1]. Gelfand and Shen [@gelfand1993] and Rusczyk and Crawford [@rusczyk2008] give problems on sequences and recursion at the level of this book. In the proof assistant Lean, the library Mathlib defines the Fibonacci numbers as `Nat.fib`, with $F_0 = 0$. It proves Cassini's identity, the cut identity of @sec:rcs-counting, Binet's formula and the limit of the ratios. The golden ratio is `Real.goldenRatio` [@mathlib2026].

## Where it goes

Chapter 8 turns the domino argument of @prop:rcs-same-start into the principle of proof by induction, and it proves Cassini's identity and Binet's formula in that form. Chapters 10 and 11 make precise what it means for the ratios $F_{n+1} / F_n$ to settle near $\phi$. D1 Discrete Mathematics solves every linear recurrence with fixed coefficients by the method of @thm:rcs-binet, and F1 Proofs uses recursive definitions for sets and functions. In N1 Calculus, a rule $a_{n+1} = f(a_n)$ appears again in the method of Newton for the roots of an equation. A1 Linear Algebra writes the step $(F_n, F_{n+1}) \mapsto (F_{n+1}, F_{n+1} + F_n)$ as a matrix, and its powers give the Fibonacci numbers.
