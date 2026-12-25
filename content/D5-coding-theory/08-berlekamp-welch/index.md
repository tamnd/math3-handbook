---
title: "Decoding Reed-Solomon codes: the Berlekamp-Welch algorithm"
---

A packet of 255 bytes arrives, and 16 of the bytes are wrong. Nobody says which ones. The code guarantees that only one codeword is so near. How can the receiver find it quickly, when the 16 positions can be chosen in about $10^{25}$ ways?

::: figure fig:bwd-opening {fig=d5-bwd-opening width=0.62}
Nine received values over $\mathbb{F}_{13}$. Six of them lie on the graph of a polynomial of degree 2. The other three are wrong, and the hollow points show what was sent there.
:::

@fig:bwd-opening shows a small case. The idea of this chapter is to make the wrong positions the zeros of an unknown polynomial. That polynomial then satisfies linear equations.

## Goals

After this chapter you can:

- decode a Reed-Solomon code up to half its minimum distance by one linear system, and prove that the answer is right;
- state the key equation for the syndromes, and solve it by a matrix, by Euclid's algorithm and by a shift register;
- compute the error values with Forney's formula;
- handle erasures and BCH codes with the same decoders.

## Prerequisites

You need decoding up to half the minimum distance (@thm:chan-correct-detect), Euclid's algorithm with degrees (@prop:ffc-euclid-degrees) and the transform (@def:ffc-fourier). From Chapter 7 you need Reed-Solomon codes by points and by zeros (@def:rsb-rs, @thm:rsb-cyclic-rs) and BCH codes (@def:rsb-bch). From A5 you need the formal derivative (@def:sepn-formal-derivative).

In this chapter the polynomial 0 has the degree $-\infty$.
