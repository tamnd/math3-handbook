---
title: Summary
---

- Two words are jointly typical if both words and the pair have nearly the probability that the entropies suggest. A true pair passes this test nearly always. Two independent words pass it with a chance of about $2^{-n I(X; Y)}$ (@thm:ccth-joint-aep).
- *Channel coding theorem.* Each rate $R < C$ is achievable with maximal errors that go to 0 (@thm:ccth-coding). With the converse, $C$ is the supremum of the achievable rates (@cor:ccth-capacity). The code is drawn at random, and its worse half is thrown out.
- For one use there is a code with an average error of at most $\mathbb{E} \, 2^{-\max(0, \, i(X; Y) - t)}$, where $t = \log \frac{M - 1}2$ (@thm:ccth-one-shot). For $n$ uses this gives $\log M \ge nC - \sqrt{nV} \, Q^{-1}(\delta) - a \sqrt n$ (@cor:ccth-dispersion).
- *Gallager's bound.* The error is at most $2^{-n E_r(R)}$, and $E_r(R) > 0$ for each $R < C$ (@thm:ccth-gallager, @prop:ccth-exponent-positive).
- Linear codes reach the capacity of the binary symmetric channel (@thm:ccth-linear). The proof needs only pairs of independent words.
- One step of a polar code turns two erasure channels into a worse and a better one. After many steps nearly all channels are useless or nearly perfect. The code that uses the good ones reaches capacity with $O(N \log N)$ steps (@thm:ccth-polar-bec).
- *Separation.* A source with the entropy rate $H < C$ can be sent with a source code and a channel code that know nothing of each other. For a stationary source with $\overline H > C$ no method works (@thm:ccth-separation). For short words and for networks a joint method can win.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $A_\varepsilon^n$ | the set of the jointly typical pairs of words | @sec:ccth-joint |
| $i(x; y)$ | the information density $\log \frac{W(y \mid x)}{q(y)}$ | @sec:ccth-one-shot |
| $V(p, W)$ | the variance of $i(X; Y)$ for the input law $p$ | @sec:ccth-one-shot |
| $V$ | the dispersion of the channel, the least $V(p, W)$ over the best laws $p$ | @sec:ccth-one-shot |
| $Q^{-1}(\delta)$ | the number that a standard normal variable exceeds with the chance $\delta$ | @sec:ccth-one-shot |
| $M^*(n, \delta)$ | the largest size of a code of length $n$ with an average error of at most $\delta$ | @sec:ccth-one-shot |
| $E_0(\rho, p)$ | Gallager's function | @sec:ccth-exponent |
| $E_r(R)$ | the random coding exponent | @sec:ccth-exponent |
| $T_n(u)$ | the polar transform of a word $u$ of $2^n$ bits | @sec:ccth-polar |
| $Z_n(i)$ | the chance that the place $i$ is lost | @sec:ccth-polar |
| $\overline H$ | the entropy rate of a stationary source | @sec:ccth-separation |
