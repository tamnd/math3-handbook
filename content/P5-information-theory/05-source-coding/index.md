---
title: "Lossless source coding: Kraft's inequality, Huffman and arithmetic codes"
---

A machine sends the letters $a, b, c, d, e$ with the chances 0.4, 0.2, 0.2, 0.1 and 0.1. We store its letters as bits, and we must read each letter back without an error. How many bits for each letter do we need?

A fixed length needs 3 bits, since there are only four words of 2 bits. @fig:srcd-trees shows two codes that give short words to likely letters. The first has the lengths 2, 2, 2, 3, 3 and the second has 1, 2, 3, 4, 4. They look different, but both cost 2.2 bits for each letter in the mean. The entropy is 2.12 bits.

::: figure fig:srcd-trees {fig=p5-srcd-trees panels=2 width=1.0}
Two codes for five letters with the chances 0.4, 0.2, 0.2, 0.1 and 0.1. An edge to the left writes 0, and an edge to the right writes 1. The code word of a letter is the list of digits on the way from the root to its leaf. Both codes need 2.2 bits for each letter in the mean.
:::

Chapter 4 allowed a small error and stored only the likely words. This chapter allows no error, and the code words can have different lengths. Two questions guide us. Which lists of lengths are possible, if the text must be readable? And which list is the best for a given law? Kraft's inequality answers the first question, and Huffman's algorithm answers the second one. The entropy is the lower bound for all codes.

The last part of the chapter codes a whole text at once. An arithmetic code cuts the unit interval into one piece for each text. It costs at most 2 bits more than the entropy for the whole text, not for each letter. The final section shows how to do this with integers of 32 bits.

## Goals

After this chapter you can:

- test with the rests of its words whether a finite code can be read back;
- decide with Kraft's inequality which lists of lengths belong to a code, and construct the code;
- prove that the mean length is at least the entropy, and that $\log(1/p(x))$ is nearly a lower bound for each single word;
- find the cost of a wrong guess of the law;
- construct a best code with Huffman's algorithm for two or more digits, and prove that it is best;
- code a text as an interval, and read it back;
- write an arithmetic coder with integers, handle its carries, and bound its loss.

## Prerequisites

Chapter 1: @def:entr-law, @def:entr-entropy, @lem:entr-gibbs, @def:entr-conditional, @eq:entr-word, @thm:entr-chain-rule and @ex:entr-no-fewer. Chapter 2: @def:mutu-divergence and @eq:mutu-cross, for the cost of a wrong law, and @lem:mutu-log-sum. Chapter 4: @def:aepr-stationary, @thm:aepr-rate-exists and @thm:aepr-iid. P1: @thm:borel-cantelli-first, once.

As before, $\log$ is the logarithm to the base 2, and $H(X)$ is in bits. Code words have digits from $\{0, 1, \ldots, D - 1\}$ with $D \ge 2$, and we write $H_D(X) = H(X)/\log D$ for the entropy to the base $D$. We write $\lceil t \rceil$ for the least whole number that is at least $t$, and $\lfloor t \rfloor$ for the largest whole number that is at most $t$. An interval $[s, t)$ contains $s$ and not $t$.

The programs are in `examples/P5/coding/`.
