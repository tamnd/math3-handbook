---
title: "Weight enumerators and the MacWilliams identity"
---

A receiver tests each block of 7 bits with the three checks of the Hamming code. If a check fails, it asks for the block again. How often does a wrong block pass all three checks?

::: figure fig:macw-opening {fig=d5-macw-opening width=0.8}
The probability that a wrong block passes all checks, against the crossover probability $p$ of the channel. For the $[7, 4]$ Hamming code it grows to $15/128$ at $p = 1/2$. For the code $\{0000000, 1000000\}$ the maximum is at $p = 1/7$.
:::

The answer in @fig:macw-opening depends on the number of codewords of each weight. A long code with few checks has too many codewords for a list. The main theorem of this chapter computes these numbers from the dual code, which is small.

## Goals

After this chapter you can:

- compute the probability of an undetected error from the weights of a code;
- prove the MacWilliams identity with characters, and find the weights of a dual code;
- use the Krawtchouk polynomials, and find the weights of MDS codes;
- bound the minimum distance of a self-dual code with Gleason's theorem;
- prove an upper bound for $A_q(n, d)$ by a linear program, and check its certificate.

## Prerequisites

You need the dual code (@def:lcod-dual, @thm:lcod-dual-dimension), the Hamming, simplex and Golay codes of Chapter 3, MDS codes (@def:cbd-mds) and the trace (@thm:ffc-trace-functionals). From A1 you need subspaces and linear maps, from A2 the discrete Fourier transform (@def:cip-dft), and from D2 Lagrange inversion (@thm:lgi-lagrange-powers).

For a polynomial or a power series $F$ in $z$, $[z^k] F$ is the coefficient of $z^k$.
