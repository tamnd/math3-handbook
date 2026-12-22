---
title: Cyclic codes
---

Write the seven bits of a codeword of the $[7, 4]$ Hamming code on a circle, in a good order of the positions. Turn the circle by one step (@fig:cycc-opening). The new word is again a codeword. Why?

::: figure fig:cycc-opening {fig=d5-cycc-opening width=0.8}
The codeword $1101000$ on a circle of 7 positions, clockwise from the top, and the word $0110100$ after one step. Filled points are 1s. Both words lie in the code of @ex:cycc-seven.
:::

The answer turns words into polynomials. A code that is closed under rotation is an ideal of a ring, and one polynomial describes it. From this polynomial we read a check matrix and a fast encoder in hardware.

## Goals

After this chapter you can:

- describe a cyclic code by its generator polynomial, its check polynomial, its zeros or its idempotent, and go from one to another;
- list all cyclic codes of length $n$ over $\mathbb{F}_q$ when $\gcd(n, q) = 1$;
- encode and compute syndromes with a shift register;
- prove that a cyclic code detects every short burst of errors;
- build the binary quadratic residue codes and prove the square root bound.

## Prerequisites

From A4 you need the [[quotient-ring|quotient ring]], ideals, division in $F[x]$ (@thm:pring-division) and the Chinese remainder theorem for rings (@thm:rcrt-crt). From Chapter 2 you need the dual code and the syndrome, and from Chapter 3 the Hamming and Golay codes. From Chapter 5 you need the cyclotomic cosets with the factors of $x^n - 1$ (@thm:ffc-xn-factor) and the transform $V_j = v(\alpha^j)$ (@def:ffc-fourier).
