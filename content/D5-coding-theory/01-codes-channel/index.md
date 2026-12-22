---
title: Codes, distance and the noisy channel
---

You want to send 4 bits over a wire that sometimes flips a bit, and the receiver must recover them even when one bit arrives wrong. Sending each bit three times costs 12 bits. The Hamming code of A1 does the same work with 7 bits (@fig:chan-opening).

::: figure fig:chan-opening {fig=d5-chan-opening width=1}
The data word 1011 is encoded by the Hamming code of A1 (@alg:hamming), which puts 4 data bits in 7, into the codeword 0110011. The wire flips bit 5, so the receiver gets 0110111. The syndrome of the received word is 101, which is 5 in base two, so the receiver flips bit 5 back and reads the data at the places 3, 5, 6 and 7. This is the run of @ex:hamming-run.
:::

Can 6 bits do it? A search by computer says no, and @sec:chan-codes gives the reason: the code needs room around each codeword, and length 6 does not have it. This chapter makes "room" and "around" exact with the Hamming distance, and then adds probability. When each bit flips with probability $p$, how much of each word must be spent on checks? Shannon's theorem answers: any rate below $1 - h(p)$ is reached with failure as small as you like, where $h$ is the binary entropy function.

## Goals

After this chapter you can:

- compute distances, weights, minimum distances and the volume of a Hamming ball;
- say how many errors and erasures a code with minimum distance $d$ detects and corrects;
- model the binary symmetric and erasure channels as product spaces, and compute how often a code fails;
- prove that maximum likelihood decoding is nearest codeword decoding on the binary symmetric channel;
- bound the volume of a Hamming ball by the $q$-ary entropy function;
- prove Shannon's theorem for the binary symmetric channel with random codes;
- run the programs in `examples/D5/channel` and compare them with the formulas.

## Prerequisites

From D1 you need [[word|words]] over an alphabet (@def:word), the [[hypercube-graph|hypercube]] and the [[graph-distance|distance]] in a graph, and [[finite-probability-space|finite probability spaces]] with products (@def:dp-product-space). You also need the binomial law (@prop:dp-binomial), [[expectation-finite|expectation]] with its linearity (@thm:linearity-expectation-finite), and the inequalities of Markov (@prop:dp-markov) and Chebyshev (@thm:chebyshev-finite). From F1 you need [[binomial-coefficient|binomial coefficients]] and the binomial theorem. From N1 you need limits, continuity and the sign of a derivative, and from S18 the laws of logarithms. From A1 you need the field $\mathbb{F}_2$ and the Hamming code of Section 4.7 (@eq:hamming-matrix, @alg:hamming).
