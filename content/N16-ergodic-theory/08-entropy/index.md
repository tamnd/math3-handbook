---
title: "Entropy and the Kolmogorov-Sinai theorem"
---

A fair coin gives two outcomes with the probability $\frac12$ each, and a fair three-sided coin gives three outcomes with the probability $\frac13$ each. Toss one of the two coins forever, in both directions of time. This gives two measure-preserving systems. Are they the same system with different names for the points? Ergodicity, mixing and the spectrum give the same answer for both. In this chapter each system gets one more number, its entropy. It is the mean information of one step: $\log 2$ and $\log 3$ here. So the two systems are different.

The number does more than this. For a random coin with the probabilities $0.9$ and $0.1$ almost all of the mass lies on a small part of the words, as @fig:kse-opening shows. The entropy is the growth rate of the number of these words. It is also the growth rate of the time that a word needs to come back. For a map of an interval it is the mean of the logarithm of the slope. For a continuous map of a compact space the supremum of the entropies of the invariant measures is the topological entropy.

::: figure fig:kse-opening {fig=n16-kse-opening width=0.85}
The number of words of length $n$ that carry $99$ percent of the mass, on a logarithmic scale, for two coins. The dashed line has the slope that the entropy of the second coin gives, $0.469$ bits per symbol.
:::

## Goals

After this chapter you can:

- compute with the entropy and the conditional entropy of partitions;
- find a generator of a system, and compute the entropy of shifts, rotations, toral automorphisms and interval maps;
- prove the theorem of Kolmogorov and Sinai and the theorem of Shannon, McMillan and Breiman;
- estimate the entropy from one long sequence, and say where the estimate goes wrong;
- prove the variational principle, and find the measure of maximal entropy of a subshift of finite type.

## Prerequisites

From this volume you need systems, factors and shifts (@def:mps-system, @def:mps-factor, @def:mps-bernoulli, @def:mps-markov), the natural extension (@thm:mps-natural-extension), Kac's theorem (@thm:prc-kac) and Fekete's lemma (@lem:bkh-fekete). You also need the pointwise ergodic theorem (@thm:bkh-birkhoff) and the set $M(X, T)$ of the invariant measures (@prop:uqe-set). From P3 you need conditional expectations (@thm:cexp-existence-l1, @thm:cexp-properties) and Lévy's upward theorem (@thm:mconv-levy-upward). Section 8.9 uses the topological entropy of N10 (@def:chao-entropy).

In this chapter $\log$ is the natural logarithm, and $0 \log 0 = 0$. An entropy in bits is the entropy divided by $\log 2$. The map $T$ need not be invertible, unless we say so.
