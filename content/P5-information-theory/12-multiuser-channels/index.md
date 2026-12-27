---
title: Multiple access and broadcast channels
---

Two people talk to you at the same time. Can you understand both? Two people listen to you, one near and one far away. Can you tell each of them something of its own? So far a channel had one sender and one receiver. This chapter adds a third partner.

The smallest example has two bits that are added, as in @fig:mbch-adder.

::: figure fig:mbch-adder {fig=p5-mbch-adder width=1.0}
Two senders and one receiver. Each sender puts in one bit, and the receiver sees the sum. For fair bits the sums 0, 1 and 2 have the chances $\frac14$, $\frac12$ and $\frac14$. Only for the sum 1 are the two bits not known.
:::

One number no longer describes what is possible. If one sender talks faster, the other one may have to slow down. The answer is a set of pairs of rates, a region in the plane. For two senders we find it for each channel without memory. For two receivers we find it if one of them hears a noisy copy of what the other one hears.

The tools are the ones of Chapters 7 to 10: random codes, typical words and Fano's inequality. New are three counts of errors in place of one, codewords in clouds, and a lemma on the entropy of noisy bits.

## Goals

After this chapter you can:

- compute the three bounds for a channel with two senders, and draw its pentagon;
- prove the coding theorem and the converse for two senders;
- find the region of two senders with normal noise, and decode them one after the other;
- tell whether a broadcast channel is degraded;
- build a superposition code, and compute its two rates;
- prove Mrs. Gerber's lemma and use it for two binary symmetric channels;
- say which regions with three partners are not known.

## Prerequisites

Chapter 1: @lem:entr-gibbs, @thm:entr-chain-rule, @thm:entr-conditioning. Chapter 2: @ex:mutu-two-bits, @eq:mutu-star, @eq:mutu-conditional-forms, @eq:mutu-independent-condition, @thm:mutu-chain-rule, @prop:mutu-continuous, @thm:mutu-data-processing. Chapter 7: @prop:cpty-examples. Chapter 8: @thm:cnvs-fano, @thm:cnvs-feedback. Chapter 9: @def:ccth-jointly-typical, @thm:ccth-joint-aep, @rem:ccth-many. Chapter 10: @sec:gchn-channel, @lem:gchn-levels, @lem:gchn-output, @thm:gchn-coding, @lem:gchn-product-bound, @eq:gchn-sign-sum, @eq:gchn-normal-divergence, @eq:gchn-epi, @exr:gchn-time-slots. P1: @thm:union-bound, @thm:markov-inequality, @thm:chebyshev-inequality, @thm:clt-mgf. N1: @thm:intermediate-value, @prop:convex-second-derivative, @prop:jensen-finite. N3: @thm:cpt-heine-borel, @thm:mcont-compact-image.

The function $\log$ has the base 2, and $\ln$ is the natural logarithm. For a number $p$ in $[0, 1]$ we write $h(p)$ for the binary entropy, and for a random variable $X$ with a density $h(X)$ is its differential entropy. For two numbers $a * b = a (1 - b) + (1 - a) b$, as in @eq:mutu-star. The function $C(t) = \frac12 \log(1 + t)$ occurs in @sec:mbch-gaussian-mac and @sec:mbch-open. The letters $P$ and $N$ are powers there. The capital $U$ is a letter that helps to build a code and is not sent. A small $u^n$ or $x^n$ is a word of $n$ letters.

The programs are in `examples/P5/networks/`.
