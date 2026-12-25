---
title: Notes
---

## History

Ralph Hartley measured information by the logarithm of the number of possible messages in 1928 [@hartley1928]. Claude Shannon refers to him on the first page of the paper of 1948 [@shannon1948]. This paper has the formula for unequal chances, the name entropy, the chain rule, the theorem that conditioning cannot increase the entropy, and the characterization of @thm:entr-uniqueness in its second appendix. Shannon writes in this paper that John W. Tukey suggested the word "bit". He also names the older use of the formula in statistical mechanics.

Dmitry Faddeev published a paper on the concept of entropy for finite laws in 1956 [@faddeev1956]. The characterization of @exr:entr-two-letters, with continuity for two letters only, often has his name. John von Neumann's paper with the trick for a biased coin is from 1951 [@vonneumann1951], and Peter Elias's paper on unbiased random sequences is from 1972 [@elias1972]. Donald Knuth and Andrew Yao gave their theory of trees at a symposium in 1976 [@knuthyao1976].

## Where it goes

Chapter 2 measures the distance between two laws with the difference of the two sides of Gibbs' inequality, and it names what two variables share. Chapter 4 shows that a long word has about $2^{nH}$ likely values. Chapter 5 turns the questions of @sec:entr-opening into codes. The binary entropy function also counts words near a given word in D5. The entropy of a partition in N16 is the same formula for the sets of a partition, and a transformation then gets an entropy too. The entropy functional of P8 is a relative of this formula, and not the same.

## Other books

Thomas Cover and Joy Thomas treat this material in their Chapter 2, with many exercises, and the trees of coin flips in their Chapter 5 [@coverthomas2006]. Yury Polyanskiy and Yihong Wu begin with entropy in their Chapter 1 and go faster [@polyanskiywu2025].

## Lean

Mathlib has the function $-x \ln x$ as `Real.negMulLog`, with `Real.negMulLog_nonneg` and its concavity in `Real.concaveOn_negMulLog` [@mathlib2026]. The binary entropy function is `Real.binEntropy`, with the bound `Real.binEntropy_le_log_two`. These use the natural logarithm. The entropy of a law, the chain rule and the characterization are planned as new ties.
