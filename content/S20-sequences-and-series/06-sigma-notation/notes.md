---
title: Notes
---

## History

Leonhard Euler introduced the sign $\Sigma$ for a sum in his textbook of the differential calculus of 1755 [@euler1755, Chapter 1, section 26]. In that section he has already written the difference of a function $y$ as $\Delta y$. He then says that he will write the sum with the sign $\Sigma$, so that $z = \Delta y$ turns into $y = \Sigma z$ [@euler1755bruce, section 26]. For Euler, the sum is the inverse of the difference, as in @sec:sig-telescoping.

Florian Cajori, in his history of mathematical notations, quotes the Latin words "summam indicabimus signo $\Sigma$", "we shall indicate the sum by the sign $\Sigma$" [@cajori1928, Volume 2, section 438]. He reports that Lagrange used the sign, but that it otherwise received little attention in the eighteenth century. Many writers used the capital letter S for the sum of a series. Euler wrote no limits on his sign. In the nineteenth century the sign appears in the Theory of Heat of Joseph Fourier (1822) and in the work of Carl Jacobi (1829). Cauchy wrote the limits of the index at the sign [@cajori1928, Volume 2, section 438].

The integral sign $\int$ of N1 Calculus is a sign for a sum too. Gottfried Wilhelm Leibniz wrote it as a long letter S, for the Latin word summa, in a manuscript of 29 October 1675 [@cajori1928, Volume 2, section 570].

## Further reading

Graham, Knuth and Patashnik give a full chapter to sums, with many ways to compute them and a calculus of finite differences [@graham1994, Chapter 2]. The free OpenStax text treats series and their notation with many worked examples [@abramson2021, section 11.4]. Gelfand and Shen [@gelfand1993] and Rusczyk and Crawford [@rusczyk2008] give problems on sums and telescoping at the level of this book. In the proof assistant Lean, the library Mathlib writes these sums as `Finset.sum`, and the telescoping rule of @thm:sig-telescope is the lemma `Finset.sum_range_sub` [@mathlib2026].

## Where it goes

Chapter 8 proves formulas for sums by induction, and it uses the step $\sum_{k=1}^{n+1} a_k = \sum_{k=1}^{n} a_k + a_{n+1}$ of @sec:sig-counting in its proofs. Chapter 9 finds $\sum k^2$ and $\sum k^3$, and one of its methods is a telescoping sum. Chapters 10 and 11 let the upper limit go on without end, and the sum of @ex:sig-unit-fractions becomes the first infinite series with a sum. S21 Counting and Probability uses the sign for sums of probabilities, and S22 Statistics writes the mean as $\frac1n \sum_{k=1}^{n} x_k$. In N1 Calculus, the area under a curve is the limit of a sum of thin bars. D1 Discrete Mathematics and F1 Proofs use sums with two indices and change the order of summation.
