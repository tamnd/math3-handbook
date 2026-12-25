---
title: Summary
---

- Bounded distance decoding of a Reed-Solomon code returns the one codeword at distance at most $t = \lfloor (n - k)/2 \rfloor$, or a failure.
- Berlekamp-Welch: solve $N(\alpha_i) = y_i E(\alpha_i)$ with $E$ monic of degree $t$ and $\deg N < t + k$. With at most $t$ errors every solution has $N/E = f$, and $E$ is zero at the wrong points.
- The syndromes are $S_j = \sum_l Y_l X_l^j$. The error locator and the error evaluator satisfy $\Lambda S \equiv \Omega \pmod{x^{2t}}$.
- Three ways lead to $\Lambda$: the largest invertible Hankel matrix, Euclid's algorithm on $x^{2t}$ and $S$, and the shortest register for the syndromes.
- Forney's formula: $Y_l = -\Omega(X_l^{-1})/\Lambda'(X_l^{-1})$.
- A register of length $L$ that fails at the term $s_M$ forces the length $M + 1 - L$ or more. A sequence of linear complexity at most $L$ is fixed by its first $2L$ terms.
- A Reed-Solomon code corrects $e$ errors and $s$ erasures if $2e + s \le n - k$. The same decoders work for BCH codes up to $\lfloor (\delta - 1)/2 \rfloor$ errors.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $t$, $w$ | the unique decoding radius and the number of errors | @sec:bwd-opening |
| $E$, $N$ | the unknown polynomials of the Berlekamp-Welch algorithm | @sec:bwd-welch |
| $X_l$, $Y_l$ | the location and the value of an error | @sec:bwd-syndromes |
| $S_j$, $S(x)$ | a syndrome and the polynomial of the syndromes | @sec:bwd-syndromes |
| $\Lambda$, $\Omega$ | the error locator polynomial and the error evaluator polynomial | @sec:bwd-syndromes |
| $H_\nu$ | the Hankel matrix of the syndromes $S_1, \dots, S_{2\nu-1}$ | @sec:bwd-pgz |
| $C(x)$, $L$ | the connection polynomial and the length of a register | @sec:bwd-massey |
