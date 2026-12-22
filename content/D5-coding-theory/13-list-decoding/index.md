---
title: "List decoding: the Sudan and Guruswami-Sudan algorithms"
---

A word of $\operatorname{RS}_{32}[32, 4]$ arrives, and 20 of its 32 letters are wrong. The decoders of Chapter 8 stop at 14 errors. What can the receiver still find out about the message?

::: figure fig:ldec-opening {fig=d5-ldec-opening width=0.85}
The number of errors that the Guruswami-Sudan algorithm corrects for $\operatorname{RS}_{32}[32, 4]$, for each multiplicity $r$. The dashed line is the unique decoding radius 14, and the solid line is $32 - \sqrt{96} \approx 22.2$.
:::

The receiver can ask for a list of all codewords within some distance of the received word. We show that the list is short well beyond half the minimum distance, and that a polynomial in two variables finds it.

## Goals

After this chapter you can:

- bound the number of codewords in a Hamming ball, and prove the Elias-Bassalygo bound from this;
- say how many errors a list decoder can correct at a given rate, and why no code does better;
- find all codewords of a Reed-Solomon code near a received word by interpolation in two variables;
- use zeros of high multiplicity to reach the radius $n - \sqrt{n(k - 1)}$, and choose the parameters;
- find the factors $y - f(x)$ of a polynomial in two variables.

## Prerequisites

From this volume you need Hamming balls (@def:chan-ball), the entropy function (@def:chan-entropy), the asymptotic bounds (@thm:cbd-asymptotic), Reed-Solomon codes (@def:rsb-rs) and the Berlekamp-Welch algorithm (@alg:bwd-welch). From A1 you need the Cauchy-Schwarz inequality (@thm:cauchy-schwarz) and rank-nullity (@thm:rank-nullity-maps). From A5 you need division by a monic polynomial (@thm:pring-division). The multiplicity of a root is in S17 (@def:pgr-multiplicity).

As in Chapter 8, the polynomial 0 has the degree $-\infty$. The code $\operatorname{RS}_q[n, k]$ has the points $\alpha_1, \dots, \alpha_n$, and its letters are numbered from 1 to $n$.
