---
title: The asymptotic equipartition property
---

A coin shows $1$ with the probability $0.1$. We toss it $1000$ times and write down the word of $1000$ bits. There are $2^{1000}$ such words. How many of them do we have to take seriously?

@fig:aepr-histogram shows the law of the number of ones. Nearly all of its weight is close to $100$. With the probability $0.898$ the word has from $85$ to $115$ ones, and only about $2^{510}$ words are of this kind. All other words together have the probability $0.102$, although nearly all of the $2^{1000}$ words are among them.

::: figure fig:aepr-histogram {fig=p5-aepr-histogram width=1.0}
The law of the number of ones in $1000$ tosses of a coin with the chance $0.1$. The words with $85$ to $115$ ones, in the shaded band, have the probability $0.898$ together.
:::

This is not special to coins. A long word from a source of independent letters with the law $p$ almost always has a probability near $2^{-nH(p)}$. So about $2^{nH(p)}$ words share almost all of the probability, and they share it nearly equally on the scale of exponents. This is the asymptotic equipartition property, and it is the law of large numbers for the logarithm of a probability.

The chapter proves this property and draws the first consequence: a word of $n$ letters can be written with about $nH(p)$ bits, and not with fewer. It then asks how fast this happens, and what to do if the law $p$ is not known. The second half leaves independent letters. A text or a machine has a memory, and then the entropy of one letter is replaced by the entropy rate of the source.

## Goals

After this chapter you can:

- state and prove the asymptotic equipartition property, with bounds for each finite $n$;
- describe the typical set, count its words, and explain why it is not the set of the most likely words;
- prove that $nH$ bits are enough and necessary for blocks, and compute the correction of the order $\sqrt n$;
- count words by their type, and build one set of words that serves all sources below a given entropy;
- define the entropy rate of a stationary source, and compute it for a Markov chain;
- enclose the entropy rate of a function of a chain between two sequences of bounds;
- say what an ergodic source is, and show with a mixture of two coins what goes wrong without this condition.

## Prerequisites

Chapter 1: @def:entr-entropy, @lem:entr-gibbs, @thm:entr-bounds, @def:entr-conditional, @thm:entr-chain-rule, @thm:entr-conditioning, @cor:entr-subadditivity, @prop:entr-functions. Chapter 2: @def:mutu-divergence and @thm:mutu-nonnegative. P1: @thm:chebyshev-inequality, @thm:weak-law, @thm:strong-law-fourth-moment, @thm:clt-mgf for the speed, and @def:markov-chain, @def:irreducible-chain, @thm:stationary-exists-unique, @thm:markov-ergodic for sources with memory. N3: @thm:cpt-heine-borel and @thm:mcont-extreme-value, once.

As before, $\mathcal{X}$ is a finite nonempty set, the alphabet, and $\log$ is the logarithm to the base $2$. The word $x_1 x_2 \ldots x_n$ is $x^n$, and $x_i^j$ is the word $x_i \ldots x_j$. If $X_1, \ldots, X_n$ are independent with the law $p$, then $p(x^n) = p(x_1) \cdots p(x_n)$ is the probability of the word $x^n$, and $p^n(A)$ is the probability of a set $A \subseteq \mathcal{X}^n$ of words. "With probability one" and "in probability" have the meaning of @def:almost-sure-convergence and @def:convergence-in-probability.

The programs are in `examples/P5/typical/`.
