---
title: Notes
---

## History

Valiant defined the class #P in 1979 and proved that the permanent of a matrix of zeros and ones is #P-complete [@valiant1979; @jerrum2003, Theorem 2.2]. So counting the perfect matchings of a bipartite graph is hard, although finding one is easy. Karp and Luby gave the estimator of @sec:cntg-karp-luby for formulas in disjunctive normal form and for unions of sets, and their journal paper with Madras treats it in full [@karplubymadras1989]. Jerrum, Valiant and Vazirani proved in 1986 that for self-reducible problems approximate counting and almost uniform sampling are equivalent [@jerrumvaliantvazirani1986; @jerrum2003, Section 3.2]. Jerrum proved the bound for colourings with $q > 2\Delta$ that @thm:cntg-colourings uses [@jerrum1995]. Dyer, Frieze and Kannan gave the first approximation scheme for the volume of a convex body in 1991 [@dyerfriezekannan1991]. Kasteleyn counted the domino tilings of a board in 1961 [@kasteleyn1961].

## The versions we read

- For [@jerrum2003] we read the PDF of the book of 2003. We cite Theorem 1.11 and Lemma 1.13 for Kasteleyn's method, and Theorem 2.2 for Valiant's theorem. We cite Remarks 3.2 for the different roles of $\varepsilon$ and $\delta$, Section 3.2 for the theorem of Jerrum, Valiant and Vazirani, and Proposition 3.4 for the reduction of counting matchings to sampling. We cite Corollary 4.6 for colourings, and Chapter 6 and Section 6.7 for the volume. For the hardness of approximate counting we cite Fact 7.3, Remark 7.4, Fact 7.5, Proposition 7.7, Theorem 7.9 and Proposition 7.11.
- Jerrum's Proposition 3.4 uses the same tolerance $\varepsilon/(6m)$ as @thm:cntg-jvv-counting but only $\lceil 74 m/\varepsilon^2 \rceil$ samples for each ratio. Our constant $1152$ comes from a cruder count through @thm:cntg-product-estimator, which we chose for a shorter proof.
- For [@dyerfriezekannan1991] and [@stockmeyer1983] we read the abstracts only.
- We did not obtain [@valiant1979], [@jerrumvaliantvazirani1986], [@karplubymadras1989], [@kasteleyn1961] and [@jerrum1995]. We cite them for what [@jerrum2003] and Chapter 9 say about them.
- For [@openai2026contsample] and [@openai2026contfpras] we read the PDF files of 24 September 2026 in the repository of OpenAI: the abstracts, the statements of Theorem 1.1 and the first pages of the introductions.

## Two preprints

As of 2026-12-31, the two preprints of @sec:cntg-known are not refereed, and we did not check their proofs.

The first preprint, on exact sampling, works with tables of nonnegative integers with $m$ rows, $n$ columns, the row sums $r$ and the column sums $c$, all written in binary. Its Theorem 1.1 has two parts. A sampler that runs for a bounded time gives, for each integer $k \ge 1$, a table whose law lies within $2^{-k}$ of uniform in total variation, in time polynomial in $m$, $n$, $\log(N + 1)$ and $k$. A second sampler gives an exactly uniform table, stops with probability $1$, and has an expected running time polynomial in $m$, $n$ and $\log(N + 1)$. The first part is a fully polynomial almost uniform sampler in the sense of @def:cntg-fpaus. The authors say that their exponents are deliberately large, and that the exact sampler has a rare branch that does an exhaustive computation [@openai2026contsample].

The second preprint, on counting, adds an upper bound $b_{ij}$ for each entry, and allows $b_{ij} = 0$ to forbid an entry. Its Theorem 1.1 claims one randomized algorithm that, given the data and rational numbers $\varepsilon, \delta \in (0, 1)$, outputs an estimate within the factor $1 \pm \varepsilon$ with probability at least $1 - \delta$, and outputs $0$ when there are no tables. One polynomial in the length $L$ of the input, $1/\varepsilon$ and $\log(1/\delta)$ bounds its bit operations on every run. It uses only fair random bits and no oracle for counting or sampling [@openai2026contfpras].

## Where it goes

Chapter 11 gives a Markov chain on the matchings of a graph and proves that it mixes in polynomial time by canonical paths. With @thm:cntg-jvv-counting this gives an approximation scheme for the number of matchings. Chapter 12 approximates the permanent. Chapter 2 gave the median trick (@prop:bins-median-trick), which every scheme of this chapter uses, and Chapter 9 gave the sampler for colourings. P1 Chapter 13 treats the plain Monte Carlo method and its error, the method that fails for small counts (@pit:cntg-additive). D3 Chapter 10 has Kasteleyn's formula for the grid. D14 Chapter 7 defines approximation schemes and the class #P, and it proves the scheme of Karp and Luby in the form with fair coins.

## Other books

Jerrum's lectures [@jerrum2003] are the main source of this chapter. Chapter 3 treats the equivalence of counting and sampling, Chapter 4 colourings, Chapter 5 matchings and Chapter 7 the hardness of approximate counting.

Mathlib has `PMF` and `PMF.map`, the right types for the law of a sampler, and the bound `ProbabilityTheory.HasSubgaussianMGF.measure_sum_ge_le_of_iIndepFun` of Hoeffding's kind for sums of independent variables, which proves the median trick. We checked these names at the pinned version [@mathlib2026]. We did not find the product estimator or a theorem on self-reducible problems in it.
