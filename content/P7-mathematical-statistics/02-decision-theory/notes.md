---
title: Notes
---

## History

Abraham Wald made decisions the subject of statistics, in papers from 1939 on and in a book of 1950. He proved that the Bayes rules, with their limits, form a complete class [@wald1949a]. Joseph Hodges and Erich Lehmann found the minimax estimate of a proportion [@hodgeslehmann1950]. In 1951 they proved from the Cramér-Rao bound that the mean of normal data is admissible in one dimension [@hodgeslehmann1951], and Colin Blyth proved it with his sequence of priors [@blyth1951]. Charles Stein gave a general condition for admissibility in 1955 [@stein1955].

In 1956 Stein proved that the mean is not admissible in three or more dimensions [@stein1956a]. The formula @eq:dcsn-james-stein is from a paper of Willard James and Stein in 1961, which also proves the admissibility in two dimensions. The proof with an integration by parts was published in 1981 [@stein1981]. Lawrence Brown linked the admissibility in $\mathbb{R}^d$ with the question whether a random motion comes back near its start [@brown1971a]. Brownian motion does so in dimensions one and two only. E. J. G. Pitman's paper on location and scale is from 1939 [@pitman1939].

## Where it goes

Chapter 4 looks for tests that are best under a condition of symmetry. Chapter 8 bounds the minimax risk from below for functions and densities. In Chapter 12 the risks of a smooth model are compared near one point. There a minimax theorem holds for all rules, and shrinkage helps only on a small set.

## Other books

Lehmann and Casella treat equivariance, Bayes rules, minimax rules and shrinkage in Chapters 3 to 5 [@lehmann1998]. The article of Bradley Efron and Carl Morris in Scientific American tells the story of the players without formulas [@efronmorris1977].

## Lean

Mathlib has `ProbabilityTheory.bayesRisk`, `ProbabilityTheory.minimaxRisk` and the inequality `ProbabilityTheory.iSup_bayesRisk_le_minimaxRisk`, which is @eq:dcsn-prior-bound. An estimator that minimizes the posterior loss is `ProbabilityTheory.IsBayesEstimator`, and `ProbabilityTheory.posterior` is the posterior kernel [@mathlib2026]. Admissible rules, Stein's identity and the minimax theorem for a finite $\Theta$ are not there.
