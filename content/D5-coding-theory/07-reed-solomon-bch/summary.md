---
title: Summary
---

- A Reed-Solomon code consists of the values of the polynomials of degree less than $k$ at $n \le q$ distinct points. It is an $[n, k, n - k + 1]_q$ code, so it is MDS.
- The dual of a generalized Reed-Solomon code is one with the same points and other multipliers.
- For the points $1, \alpha, \dots, \alpha^{q-2}$ a Reed-Solomon code is cyclic with the zeros $\alpha, \dots, \alpha^{n-k}$.
- BCH bound: a cyclic code other than $\{0\}$ with $\delta - 1$ consecutive exponents in its defining set has minimum distance at least $\delta$. The true distance can be larger.
- The BCH code of length $q^m - 1$ is the subfield subcode of a Reed-Solomon code. The dual of a subfield subcode is the trace of the dual code.
- Concatenation multiplies the dimensions and the lengths, and its distance is at least the product $dD$. Interleaving spreads a burst over several codewords.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{RS}_q[n, k]$ | the Reed-Solomon code with $n$ points and dimension $k$ over $\mathbb{F}_q$ | @sec:rsb-rs |
| $\alpha_i$, $v_i$, $u_i$ | the points, the multipliers and the multipliers of the dual | @sec:rsb-rs |
| $\alpha$, $g$ | an element of order $n$, and the generator polynomial | @sec:rsb-cyclic |
| $\delta$, $b$ | the designed distance and the first exponent of a BCH code | @sec:rsb-bch |
| $C\vert_{\mathbb{F}_q}$ | the subfield subcode of $C$, the codewords with all letters in $\mathbb{F}_q$ | @sec:rsb-subfield |
| $\operatorname{Tr}(D)$ | the words $(\operatorname{Tr}(y_1), \dots, \operatorname{Tr}(y_n))$ with $y \in D$ | @sec:rsb-subfield |
| $I$ | the depth of interleaving | @sec:rsb-practice |
