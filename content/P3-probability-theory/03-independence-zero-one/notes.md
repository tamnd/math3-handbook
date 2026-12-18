---
title: Notes
---

## History

Émile Borel proved in 1909 that almost every number is normal [@borel1909]. On the way he showed that infinitely many of independent events happen when their probabilities have an infinite sum, and that only finitely many happen when the sum is finite. Francesco Paolo Cantelli saw in 1917 that the second half needs no independence [@cantelli1917]. Kolmogorov built the measures on infinite products in the Grundbegriffe of 1933, with his extension theorem, and proved the 0-1 law in its appendix [@kolmogorov1933].

Paul Erdős and Alfréd Rényi proved in 1959 that the second lemma holds when the events are only pairwise independent, in a paper on Cantor's series [@erdosrenyi1959]. In 1970 they found that the longest run of heads in $n$ fair tosses is close to $\log_2 n$ [@erdosrenyi1970]. Nasrollah Etemadi proved in 1981 that pairwise independence is also enough for the strong law [@etemadi1981]. Edwin Hewitt and Leonard Savage proved their 0-1 law in 1955, in a paper on symmetric measures that extends de Finetti's theorem [@hewittsavage1955]. Simon Broadbent and John Hammersley introduced percolation in 1957 [@broadbent1957], and Harry Kesten found its critical value on the square lattice in 1980 [@kesten1980].

Pairwise independent bits from a few random bits became a tool of computer science in the 1980s. They save random bits in algorithms such as the large cut of @ex:indep-max-cut, and they are the start of the study of derandomization.

## Where it goes

Chapter 4 proves the strong law of large numbers in general and Kolmogorov's three series theorem, which decides the convergence of the random series of @ex:indep-sign-series. Their events are tail events, so this chapter says that the probability is $0$ or $1$, and Chapter 4 says which. Chapter 9 defines conditional expectation, and the 0-1 laws come back in Chapter 11 as theorems on martingales. Lévy's 0-1 law says that $\mathbb{P}(A \mid X_1, \ldots, X_n) \to \mathbf{1}_A$, and it gives a second proof of Kolmogorov's law. The proof of the strong law by backward martingales uses the Hewitt-Savage law to show that the limit is a constant. Chapter 13 states Blumenthal's 0-1 law for Brownian motion, a 0-1 law for the start of the path. P4 proves the extension theorem of Kolmogorov.

## Further reading

Rick Durrett (2019) treats independence, the lemmas of Borel and Cantelli, and both 0-1 laws in his second and fourth chapters [@durrett2019, Sections 2.1, 2.3, 2.5 and 4.1]. The longest run of heads is one of his examples. David Williams (1991) gives a short and clear account of the π-system lemma, of independence and of Kolmogorov's law [@williams1991, Chapter 4]. Patrick Billingsley (1995) builds infinite sequences of independent variables on the unit interval and proves both lemmas and the 0-1 law with many examples on runs [@billingsley1995, Sections 4 and 5].

## Lean

In Mathlib, `ProbabilityTheory.Indep m₁ m₂ μ` says that two σ-algebras are independent, and `ProbabilityTheory.iIndep m μ` says it for a family. For events and functions the names are `IndepSet`, `iIndepSet`, `IndepFun` and `iIndepFun`, and `iIndepSet_iff_iIndep` turns independent events into independent σ-algebras. The π-system criterion of @thm:indep-pi-system is `ProbabilityTheory.IndepSets.indep`. The rule for the mean of a product of @prop:indep-mean-product is `ProbabilityTheory.IndepFun.integral_mul_eq_mul_integral`.

Kolmogorov's 0-1 law is in `Mathlib.Probability.Independence.ZeroOne`. There `indep_limsup_atTop_self` says that the tail σ-algebra `limsup m atTop` is independent of itself, `measure_eq_zero_or_one_of_indepSet_self` turns this into the values $0$ and $1$, and `measure_zero_or_one_of_measurableSet_limsup_atTop` is the whole law; @exr:indep-lean uses these names. The lemmas of Borel and Cantelli are `MeasureTheory.measure_limsup_atTop_eq_zero` and, for independent events, `ProbabilityTheory.measure_limsup_eq_one`.
