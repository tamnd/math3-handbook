---
title: One-way functions and pseudorandomness
---

Can 128 random bits do the work of a million random bits? Shannon's bound says no, if the adversary has unlimited time. This chapter says yes, if the adversary must be efficient and if one problem is hard on average. The problem can be of almost any kind. All that is needed is a function that is easy to compute and hard to invert.

::: figure fig:owfn-map {fig=c9-owfn-map width=1.0}
The implications of this chapter. An arrow from one box to another says that the first object gives the second. The four shaded boxes reach each other, so either all four objects exist or none of them does. The dashed arrow is stated without proof (@prop:owfn-hill). One-way permutations give all the rest, but no way back to them is known.
:::

@fig:owfn-map is the plan. From a one-way permutation we extract one bit that looks random, then many bits, then a function with exponentially many values, and then a permutation. Each arrow is a security reduction with an exact loss, and nearly all of them use the hybrid argument (@thm:secd-hybrid). Nobody has proved that the first box is not empty. So every theorem here has the form: if this is hard, then that is secure.

## Goals

After this chapter you can:

- predict the output of a linear generator from a few terms;
- define a one-way function, and say which candidates are in use;
- find a hidden word from an oracle that is right a little more often than a coin;
- build a secure generator from a one-way permutation, and stretch it, with the exact loss;
- use the equivalence of security and unpredictability of the next bit;
- build a pseudorandom function from a generator, and a pseudorandom permutation from a function;
- compute from a number of queries when a permutation stops looking like a function.

## Prerequisites

From Chapter 1 you need the advantage (@def:secd-advantage, @def:secd-distinguisher), the hybrid argument (@thm:secd-hybrid), efficient adversaries and negligible functions (@def:secd-efficient, @def:secd-negligible), reductions (@def:secd-reduction) and the difference lemma (@lem:secd-difference). From P1 you need [[pairwise-independent|pairwise independent]] events, the [[variance|variance]] (@def:variance), Chebyshev's inequality (@thm:chebyshev-inequality) and the birthday problem (@prop:birthday). From A5 you need the [[linear-feedback-shift-register|linear feedback shift register]] (@def:ffld-lfsr). From T1 you need the order modulo $n$ (@prop:ord-divides), [[primitive-root|primitive roots]] (@thm:ord-primitive-p), [[quadratic-residue|quadratic residues]] with Euler's criterion (@thm:qres-euler-criterion), and the number of square roots modulo $n$ (@prop:qres-mod-n-count).
