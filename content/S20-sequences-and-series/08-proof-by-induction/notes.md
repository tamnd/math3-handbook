---
title: Notes
---

## History

Florian Cajori traced the method of this chapter to Francesco Maurolico, Blaise Pascal, Pierre de Fermat and Jakob Bernoulli, and he noted that none of them gave it a special name [@cajori1918, pages 197 to 198]. Maurolico, a teacher in Sicily, wrote his book on arithmetic in 1557, and it was printed in 1575. It contains a proof by induction that has been called the first genuine one. Its Proposition XV is the fact of @prop:dmn-odd: the sum of the first $n$ odd numbers is the $n$-th square [@oconnor2010ma].

John Wallis, in his Arithmetica Infinitorum of 1656, found a rule for sums of squares from a few cases and called this "per modum inductionis", by way of induction [@cajori1918, page 198; @wallis1656]. That was induction in the sense of a guess from examples, the method that @sec:dmn-patterns warns against. Jakob Bernoulli, in 1686, improved it with the argument that a rule true for $n$ is true for $n + 1$ [@cajori1918, page 199].

The name came later. In 1838 Augustus De Morgan wrote the article "Induction (Mathematics)" for the Penny Cyclopaedia of London. He proposed the name "successive induction", and at the end of the article he used the words "mathematical induction". Cajori found no earlier use of this name. Isaac Todhunter made it popular in his textbooks, and Richard Dedekind wrote "vollständige Induktion", complete induction, in 1887 [@cajori1918, pages 200 to 201].

Leonhard Euler remarked in a letter, printed in 1774, that $41 - x + x^2$ is a prime for each $x$ from 0 to 40 [@euler1772]. With $x = n + 1$ this is $n^2 + n + 41$. Pierre de Fermat guessed that every number $2^{2^k} + 1$ is prime, and Euler showed in a paper written in 1732 that $2^{32} + 1$ is divisible by 641 [@euler1738; @oconnor2018p].

## Further reading

The short book of Sominskii is a whole course in proofs by induction, with sums, divisibility and inequalities like those of this chapter [@sominskii1961]. Hammack gives a chapter to induction and strong induction at the level of a first university course [@hammack2018, Chapter 10]. Graham, Knuth and Patashnik solve the tower puzzle by a guess and a proof by induction [@graham1994, section 1.1]. In the proof assistant Lean, a proof by induction on the whole numbers uses the rule `Nat.rec`, and induction from a start value $m$ is the lemma `Nat.le_induction` of the library Mathlib [@mathlib2026].

## Where it goes

Chapter 9 finds the sums $1^2 + 2^2 + \dots + n^2$ and $1^3 + 2^3 + \dots + n^3$, and induction is one way to prove them. Chapters 10 and 11 study sums without end, and they use inequalities between powers like those of @sec:dmn-divisibility. S21 Counting and Probability proves facts about the numbers of arrangements by induction. F1 Proofs studies induction, strong induction and the least element of a set of whole numbers with full care, and it proves that a prime factorization is unique. D1 Discrete Mathematics solves rules like $M_{n + 1} = 2M_n + 1$ in general, and F3 Set Theory proves the principle of induction from the axioms of sets.
