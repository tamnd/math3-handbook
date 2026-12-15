---
title: Notes
---

## History

In 1873 Francis Galton put a question in a magazine: if each man of a family has a fixed chance of 0, 1, 2, ... sons, what is the probability that the family name dies out? Henry William Watson answered it, and in 1875 the two men published the answer together [@watson1875]. Watson wrote the generating function $G$ of the number of sons, and he saw that the generation $n$ has the generating function $G_n$, the $n$-th iterate of $G$. He also saw that the probability of extinction is a root of $G(s) = s$. But he took the root 1, and he concluded that every family name dies out in the end. This error stood for decades. The full answer, with the smallest root and the condition $\mu > 1$ for survival, appeared later. David Kendall (1966) tells this history, and he describes how the branching process grew into a large field [@kendall1966].

Generating functions are older than the theory of probability. They count paths, partitions and sums of dice, and the method of @ex:gf-three-dice is a classic of combinatorics. Ronald Graham, Donald Knuth and Oren Patashnik (1994) give many examples [@graham1994].

## Where it goes

Chapter 10 builds on the Chernoff bound of @sec:gf-forward and proves Hoeffding's inequality. Chapter 11 proves the central limit theorem for laws with an mgf near 0. The proof uses the series of @thm:mgf-moments and a continuity theorem for mgfs. P3 Chapter 6 defines the characteristic function, proves @thm:mgf-uniqueness and removes the condition on the mgf. Branching processes return in the study of Markov chains in Chapter 12, and in models of epidemics, of nuclear chain reactions and of the spread of genes.

## Further reading

William Feller (1968) treats generating functions and branching processes in Chapters 11 and 12 [@feller1968]. Geoffrey Grimmett and David Stirzaker (2020) prove the theorems of this chapter with the same tools, and they add many exercises on branching processes [@grimmett2020]. Joseph Blitzstein and Jessica Hwang (2019) use mgfs to find laws of sums [@blitzstein2019]. Graham, Knuth and Patashnik (1994) teach the algebra of generating functions in Chapter 7 [@graham1994].

## Lean

Mathlib has the mgf as `ProbabilityTheory.mgf X μ t`, the integral of $e^{tX}$ under the measure $\mu$, and its logarithm `ProbabilityTheory.cgf`. The product rule of @thm:mgf-sum-independent is `ProbabilityTheory.IndepFun.mgf_add`, and `ProbabilityTheory.iIndepFun.mgf_sum` handles $n$ variables. The moments come from `ProbabilityTheory.deriv_mgf_zero` and `ProbabilityTheory.iteratedDeriv_mgf_zero`, which need 0 in the interior of the set where $e^{tX}$ is integrable, as in @thm:mgf-moments. @prop:mgf-normal is `ProbabilityTheory.mgf_gaussianReal`, used in @exr:gf-lean-mgf-normal. Mathlib proves that the complex mgf $\mathbb{E}[e^{zX}]$ fixes the law, in `MeasureTheory.Measure.ext_of_complexMGF_eq`. We found no version for the real mgf in the form of @thm:mgf-uniqueness. Mathlib has no pgf, so the book's Lean library defines its own.
