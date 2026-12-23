---
title: Codes on graphs in practice
---

## Encoding in linear time

The expander codes of this chapter have a linear decoder, but we encode them by a matrix, with a quadratic cost. D. A. Spielman removed this gap. He combined graphs in layers, so that the check letters of one layer protect those of another.

::: proposition prop:expc-spielman (Linear time for both directions, stated) {lean="none: the codes of Spielman are not in Mathlib; the book gives no proof"}
There is a family of binary linear codes of rate $1/4$, whose lengths tend to infinity, with the following properties. The codes can be built in polynomial time. Encoding and decoding take $O(n)$ operations, and the decoder corrects every pattern of at most $\varepsilon n$ errors, for some fixed $\varepsilon > 0$.
:::

This is [@spielman1996, Theorem 19]. The paper also treats other rates. We do not prove it.

## Soft decisions

Our decoder knows only bits. A real receiver often knows more: some letters are nearly certain, and others are close to a coin toss. Belief propagation is a decoder that sends such information along the edges of the Tanner graph. In each round a check tells a position what the other letters suggest, and a position tells its checks how sure it is. P19 (Modern Coding Theory) will treat such decoders and the capacity of channels.

LDPC codes with this kind of decoder are in use. They are in standards for Wi-Fi (IEEE 802.11n) and for digital television, and in the 5G standard for mobile phones [@ren2023]. In the graphs of 5G the checks have different degrees.

In theory one can go to the capacity itself. In a spatially coupled code many copies of a small graph stand in a row, and each copy is joined to its neighbours. S. Kudekar, T. Richardson and R. Urbanke proved that such codes achieve capacity under belief propagation. The channels are the binary memoryless symmetric ones, and one choice of the codes works for all channels of the same capacity [@kudekar2013].

The theorem on bit flipping is about the worst pattern of errors, and results on belief propagation are about typical patterns. In our experiment bit flipping also looks much better on typical patterns than its theorem.

## What we did not cover

We did not analyse belief propagation, and we did not prove that explicit expanders exist. Expanders also appear outside coding theory. D16 (Pseudorandomness) will use them to save random bits.

::: check chk:expc-limits
1. Which part of the work with the codes of Section 12.4 is not linear in $n$, and which statement of this section repairs it?
2. A decoder corrects 99.9 percent of random patterns with $n/50$ errors. Does it correct every pattern of $n/50$ errors?
3. Name two inputs that a decoder with soft decisions can use and the bit flipping algorithm cannot.
:::
