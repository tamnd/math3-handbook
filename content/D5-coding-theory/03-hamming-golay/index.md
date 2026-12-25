---
title: Hamming and Golay codes
---

Draw three circles that overlap, and write four data bits in the four places where circles meet. Then write a check bit in the free part of each circle, so that every circle holds an even number of 1s. This is the $[7, 4]$ Hamming code of A1. If one bit of the seven changes, some circles become odd, and they point to the wrong bit (@fig:hgol-opening).

::: figure fig:hgol-opening {fig=d5-hgol-opening width=0.8}
The $[7, 4]$ code in three circles, with the positions in small type. The word shown is $y = 0110111$. The circles of the checks 1 and 4 hold an odd number of 1s, and the circle of the check 2 holds an even number. Only position 5 lies in the two odd circles and outside the third.
:::

The three answers, odd or even, have $2^3 = 8$ combinations, one for each of 8 cases: no error, and an error at one of the 7 positions. This chapter looks for all codes with this property. There are two families, the trivial codes and the Hamming codes, and two exceptions, which M. J. E. Golay published in 1949. The exceptions correct three errors in 23 bits, and two errors in 11 letters of a ternary alphabet.

## Goals

After this chapter you can:

- say what a perfect code is, and test the count that it needs;
- build the Hamming code over any finite field, and decode it without a table;
- extend, puncture and shorten a code, and say what happens to $n$, $k$ and $d$;
- describe the dual of a Hamming code, where all nonzero words have the same weight;
- build the two extended Golay codes from squares modulo 11 and modulo 5, and prove their minimum distances;
- state which parameters perfect codes can have, and what the theorem leaves open.

## Prerequisites

From Chapter 1 you need @def:chan-min-distance, @thm:chan-correct-detect and @thm:chan-ball-volume. From Chapter 2 you need [[generator-matrix|generator matrices]], [[parity-check-matrix|parity check matrices]] and their columns (@thm:lcod-columns), dual codes (@thm:lcod-dual-dimension), [[self-dual-code|self-dual codes]] with @prop:lcod-even-weights, and the [[syndrome]].

From A1 you need the Hamming code (@eq:hamming-matrix, @alg:hamming). From A5 you need the field with $q$ elements (@thm:ffld-existence). In this chapter $q$ is a prime power whenever $\mathbb{F}_q$ appears, and the programs use prime fields.
