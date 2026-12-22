---
title: Summary
---

- A stochastic process is a family of random elements indexed by a set $T$, and so a random element of $E^T$ with the product σ-algebra (@def:kext-process). The measurable cylinders form an algebra that generates this σ-algebra (@def:kext-cylinder-sigma, @prop:kext-cylinder-product).
- The finite-dimensional distributions fix the law of a process (@def:kext-fdd, @prop:kext-fdd-determine). They form a projective family (@def:kext-projective-family). Gaussian laws with a positive semidefinite covariance and the laws of Markov chains are examples (@prop:kext-gaussian-consistent, @ex:kext-markov-family).
- On a Polish space each projective family is the family of images of exactly one probability on $S^T$ (@thm:kext-extension). The proof makes $\mu_0$ a premeasure with compact sets from Ulam's lemma (@lem:kext-ulam, @lem:kext-compact-class).
- The canonical process realizes the family on $S^T$ (@def:kext-canonical-process). This gives independent families, Gaussian processes and Markov chains (@cor:kext-existence), and the canonical process is a model of each process with the same laws (@prop:kext-unique).
- Each event of the product σ-algebra depends on countably many coordinates (@thm:kext-countable-coordinates). So for $T = [0, 1]$ the continuous paths and the bounded paths do not form events (@prop:kext-continuous-not-measurable, @exr:kext-not-measurable-sets).
- A start law and kernels that use the whole past define one law on the sequences, with the kernels as conditional laws (@thm:kext-ionescu-tulcea). Pólya's urn is an example.
- An exchangeable sequence is a mixture of independent sequences with one law, by de Finetti's theorem (@prop:kext-de-finetti).

## Symbols

| Symbol | Meaning | Section |
|---|---|---|
| $T$ | the index set of a process | @sec:kext-processes |
| $(E, \mathcal{E})$ | the state space of a process | @sec:kext-processes |
| $E^T$ | the set of all functions from $T$ to $E$ | @sec:kext-processes |
| $\pi_t$, $\pi_J$ | the coordinate at $t$, and the restriction to $J \subseteq T$ | @sec:kext-processes |
| $\pi_{JI}$ | the restriction from $E^J$ to $E^I$ for $I \subseteq J$ | @sec:kext-processes |
| $\mathcal{E}^{\otimes T}$ | the product σ-algebra on $E^T$ | @sec:kext-processes |
| $\mu_X$ | the law of a process on $E^T$ | @sec:kext-processes |
| $\mu_J$ | the finite-dimensional distribution on $E^J$, or a member of a projective family | @sec:kext-processes |
| $\nu_{t_1 \ldots t_k}$ | a law on $E^k$ for the list $t_1, \ldots, t_k$ of distinct times | @sec:kext-projective |
| $K$, $K_J$ | a covariance function, with $K_J$ its matrix on $J$ | @sec:kext-projective |
| $S$ | a Polish state space | @sec:kext-extension |
| $\mathcal{A}$, $\mu_0$ | the algebra of measurable cylinders and the function on it | @sec:kext-extension |
| $X_t$ | the canonical process, $X_t(\omega) = \omega(t)$ | @sec:kext-canonical |
| $T_0$ | a countable set of coordinates on which an event depends | @sec:kext-countable |
| $P_n$ | the kernel of step $n$, from $E^{n+1}$ to $E$ | @sec:kext-ionescu |
| $\lambda_n$ | the law of the first $n + 1$ terms of a sequence | @sec:kext-ionescu |
| $\mathcal{E}_X$ | the exchangeable σ-algebra of a sequence | @sec:kext-uses |
| $\Lambda_\omega$ | the random law of de Finetti's theorem | @sec:kext-uses |
