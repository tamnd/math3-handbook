---
title: Beyond weights
---

A complete weight enumerator has one variable for each letter of $\mathbb{F}_q$, and a joint weight enumerator counts pairs of words from two codes. Both have identities like @eq:macw-identity, with the same proof [@macwilliams1977]. P. Delsarte put the pairs of words at distance $0, 1, \dots, n$ into a general theory of association schemes, with other numbers in place of the $K_k(i)$ [@delsarte1973].

In Lean, Mathlib has additive characters as `AddChar`, and the statement of @prop:macw-character-sum is `AddChar.sum_eq_zero_iff_ne_zero`. For $\mathbb{Z}/n$ there is `ZMod.stdAddChar`. The exchange of the two sums is `Finset.sum_comm`. We found no weight enumerators and no Krawtchouk polynomials there in December 2026.

This chapter did not prove Gleason's theorem or the asymptotic bounds. It did not treat codes over rings, nor bounds from semidefinite programs.

## Weights as a random variable {#sec:macw-link-p1 link=P1}

Choose a codeword with equal probabilities. Its weight is a random variable, and its [[moment]] of order $r$ is $\sum_i i^r A_i / |C|$. By @prop:macw-pless the first $r$ moments are those of a [[binomial-distribution]] with the parameters $n$ and $1 - 1/q$, if the dual code has no nonzero word of weight at most $r$.
