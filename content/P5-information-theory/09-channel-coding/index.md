---
title: Shannon's channel coding theorem and source-channel separation
---

Imagine a space probe that sends a picture to the Earth. The signal is so weak that one bit in ten arrives wrong. The engineers can repeat each bit many times. Then the picture arrives nearly right, but it needs weeks. Or they can accept a picture full of errors. A trade of this kind looks like a law of nature. The points in @fig:ccth-repetition show it: more copies lower the error, and they lower the rate too.

In 1948 Claude Shannon proved that there is a better way. Each channel has a number $C$, its capacity. Below $C$ the errors can be made as small as we like *without* a lower rate. We only need longer codewords. Chapter 8 showed that above $C$ this is impossible. This chapter proves the good news.

::: figure fig:ccth-repetition {fig=p5-ccth-repetition width=1.0}
Error of a bit against the rate for the noise 0.1, on a logarithmic scale. The points are repetitions with 1, 3, 5, 7, 9 and 11 copies. The shaded strip holds all rates below the capacity 0.531. By the theorem, codes with these rates can have errors as small as you like.
:::

Shannon's proof is a surprise. It chooses the code by coin tosses and shows that the average code is good. So good codes exist in great numbers, but the proof does not hand you one that a machine can decode. We therefore go on in two directions. We ask how fast the error falls and how long the words must be. And we make the codes simpler, until we have a code with a fast encoder and a fast decoder for the erasure channel.

The last section joins the two halves of the book. A source is compressed as in Chapter 5, the result is protected as in this chapter, and for long words no other plan can do better.

## Goals

After this chapter you can:

- decide whether two words are jointly typical, and bound the chance that two independent words are;
- prove that each rate below capacity is achievable, and pass from a small average error to a small maximal error;
- compute a bound for the error of the best code with a given length, and estimate the loss in the rate for short words;
- derive Gallager's bound and read off how fast the error falls;
- explain why linear codes are good enough for the binary symmetric channel;
- build a polar code for the erasure channel, run its decoder, and prove that it reaches capacity;
- say when a source can be sent through a channel, and why compression and protection can be planned apart.

## Prerequisites

Chapter 1: @thm:entr-chain-rule, @thm:entr-conditioning. Chapter 2: @def:mutu-information, @prop:mutu-forms, @thm:mutu-concave-convex, @def:mutu-markov-triple, @thm:mutu-data-processing. Chapter 4: @def:aepr-varentropy, @eq:aepr-chebyshev, @def:aepr-typical, @thm:aepr-rate-exists, @thm:aepr-markov-aep, @thm:aepr-markov-rate, @thm:aepr-smb. The exercises also use @cor:aepr-ball and @lem:aepr-type-class. Chapter 7: @def:cpty-dmc, @def:cpty-capacity, @thm:cpty-exists, @prop:cpty-examples, @thm:cpty-n-letters. Chapter 8: @def:cnvs-code, @def:cnvs-achievable, @thm:cnvs-fano, @prop:cnvs-ml, @thm:cnvs-weak-converse, @prop:cnvs-bit-error, @thm:cnvs-strong-converse. P1: @thm:union-bound, @thm:markov-inequality, @thm:chebyshev-inequality, @thm:hoeffding, @thm:clt-mgf. N1: @prop:jensen-finite. An exercise uses @thm:ms-packing-bound of N3.

All alphabets are finite and not empty, $\log$ has the base 2, and $\ln$ is the natural logarithm. The function $h$ is the binary entropy, and $I(p, W)$ is the mutual information of the channel $W$ with the input law $p$. In formulas with bits, sums are taken modulo 2 where the text says so.

The programs are in `examples/P5/coding2/`.
