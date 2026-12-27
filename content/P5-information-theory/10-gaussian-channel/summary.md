---
title: Summary
---

- The differential entropy is $h(X) = -\int f \log f$. It can be negative, and $h(aX + b) = h(X) + \log |a|$. A value rounded to cells of the width $\Delta$ has the entropy $h(X) - \log \Delta$, up to an error that goes to 0 (@thm:gchn-quantization).
- Among all laws with $\mathbb{E} X^2 \le \sigma^2$ the normal law $\mathcal{N}(0, \sigma^2)$ has the largest entropy, $\frac12 \log(2 \pi e \sigma^2)$ (@thm:gchn-gaussian-maximum).
- *Capacity formula.* With the noise power $N$ and the power constraint $P$ one use carries at most $C = \frac12 \log(1 + \frac PN)$ bits, and only a normal input reaches it (@thm:gchn-capacity-formula).
- *Coding theorem.* Each rate below $C$ is achievable (@thm:gchn-coding). The proof uses finitely many levels from sums of fair signs and a random code.
- *Strong converse.* If each word satisfies the power constraint, then above $C$ the error tends to 1 (@thm:gchn-strong-converse). If only the mean power over the messages is limited, no rate above $C$ is achievable, but the average error can stay below 1.
- @lem:gchn-product-bound bounds the size of a code by the divergences from any product law.
- *Water-filling.* The best shares of a power among independent channels are $\max(\nu - N_j, 0)$, with one level $\nu$ (@thm:gchn-water-filling).
- A band of the width $W$ leaves $2W$ samples in a second and carries $W \log(1 + \frac P{N_0 W})$ bits. Each bit needs more than $N_0 \ln 2$ of energy (@cor:gchn-band).
- For independent variables with tame densities $h(X + Y) \ge \max(h(X), h(Y))$ (@prop:gchn-sum). The entropy power inequality, stated here, is stronger.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $h(X)$ | the differential entropy of $X$, in bits | @sec:gchn-entropy |
| $X^\Delta$ | the cell of the width $\Delta$ in which $X$ lies | @sec:gchn-entropy |
| $D(f \,\Vert\, g)$ | the divergence of two densities | @sec:gchn-maximum |
| $\varphi_N$ | the density of $\mathcal{N}(0, N)$ | @sec:gchn-channel |
| $P$, $N$ | the power of the signal and of the noise | @sec:gchn-channel |
| $C$ | the capacity of the Gaussian channel, in bits for each use | @sec:gchn-channel |
| $V$ | the number in the strong converse; $nV$ bounds the variance of the whole sum | @sec:gchn-converse |
| $\nu$ | the water level | @sec:gchn-parallel |
| $W$ | the width of a band, in Hz | @sec:gchn-parallel |
| $N_0$ | the power of the noise in a band of 1 Hz | @sec:gchn-parallel |
| $C_W$ | the largest number of bits in a second for the band $W$ | @sec:gchn-parallel |
| $E_b$ | the energy for one bit | @sec:gchn-parallel |
