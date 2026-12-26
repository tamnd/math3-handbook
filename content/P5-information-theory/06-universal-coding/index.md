---
title: Universal coding and the Lempel-Ziv algorithms
---

A program that makes files smaller gets a file from a stranger. It does not know who wrote the file, in which language, or with which chances the letters follow each other. The codes of Chapter 5 need these chances. Still, such programs work well. How can a code be good for a source that nobody has described to it?

The answer is that the text itself describes its source. @fig:lziv-opening shows a coder that guesses the next bit from the bits that it has seen. The reader has seen the same bits, so he makes the same guess, and no table of chances is sent. After 60 bits the guess is 0.24, not far from the true chance 0.3.

::: figure fig:lziv-opening {fig=p5-lziv-opening width=1.0}
The guess of a learning code along 60 flips of a coin with the chance 0.3 for a 1. The dots at the top and at the bottom are the flips 1 and 0. The line shows the guessed chance of a 1 before each flip, and the dashed line is the true chance. The whole text costs 50.3 bits, and a code that knows the coin needs 48.0.
:::

The chapter has two parts. The first part has a class of sources with a few unknown numbers, for example all coins. There we find the exact price for not knowing: about $\frac12 \log n$ bits for each unknown number, in a text of $n$ letters. We give a code that pays no more, and we prove that no code pays less.

The second part has no class with numbers at all. The method of Lempel and Ziv cuts the text into pieces that it has seen before, and it sends pointers to them. We prove that its cost for each letter tends to the entropy rate for each ergodic source, whatever its memory is.

## Goals

After this chapter you can:

- turn a code into a law and a law into a code, and compute redundancy and regret;
- code bits with the estimator of Krichevsky and Trofimov, and prove that its regret is at most $\frac12 \log n + 1$;
- prove that no code has a smaller price than $\frac12 \log n - 2$ for all coins;
- cut a text into the phrases of Lempel and Ziv, and write a coder and a decoder;
- prove that the Lempel-Ziv code reaches the entropy rate of each ergodic source;
- find the mean time until a letter or a word comes back, and use it for a code with pointers into the past.

## Prerequisites

Chapter 1: @lem:entr-gibbs, @thm:entr-bounds and @thm:entr-chain-rule. Chapter 2: @def:mutu-divergence and @thm:mutu-nonnegative. Chapter 4: @def:aepr-stationary, @thm:aepr-rate-exists, @thm:aepr-markov-aep and @def:aepr-ergodic. Chapter 5: @thm:srcd-entropy-bound, @thm:srcd-competitive and @thm:srcd-arithmetic. P1: @thm:jensen, @thm:markov-inequality, @prop:cl-beta-function, @thm:normal-density-integrates and @thm:continuity-of-probability.

As before, $\log$ has the base 2. The word $x^n$ is $x_1 x_2 \ldots x_n$, and $h(t)$ is the entropy of a coin with the chance $t$. We read $0^0$ as 1.

The programs are in `examples/P5/universal/`.
