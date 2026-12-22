---
title: Summary
---

- The Hamming distance $d(x, y)$ counts the positions where two words of length $n$ differ. It is a metric on $A^n$, the distance in the cube $Q_n$ for binary words. Over a field, $d(x, y) = \operatorname{wt}(x - y)$.
- The Hamming ball of radius $r$ in $A^n$ with $\lvert A \rvert = q$ has $V_q(n, r) = \sum_{i \le r} \binom{n}{i} (q - 1)^i$ words.
- A code with minimum distance $d$ detects $d - 1$ errors, corrects $\lfloor (d - 1)/2 \rfloor$ errors by nearest codeword decoding, and corrects $t$ errors and $e$ erasures together when $2t + e \le d - 1$.
- On the binary symmetric channel with $0 < p < 1/2$, maximum likelihood decoding is nearest codeword decoding. The number of errors in a word of length $n$ is binomial with mean $pn$.
- For $0 \le r \le (1 - 1/q) n$, the ball volume lies between $q^{h_q(r/n) n}/(n + 1)$ and $q^{h_q(r/n) n}$.
- Shannon's theorem: for every rate $R < 1 - h(p)$ there are binary codes of rate at least $R$ whose failure on the binary symmetric channel is less than any $\varepsilon > 0$ for every codeword. Above $1 - h(p)$ the failure stays away from 0.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $A^n$ | the words of length $n$ over the alphabet $A$ | @sec:chan-opening |
| $d(x, y)$ | the Hamming distance of two words | @sec:chan-distance |
| $\operatorname{wt}(x)$ | the Hamming weight of a vector | @sec:chan-distance |
| $B(x, r)$ | the Hamming ball of radius $r$ around $x$ | @sec:chan-distance |
| $V_q(n, r)$ | the number of words in a Hamming ball | @sec:chan-distance |
| $(n, M, d)_q$ | a code of length $n$ with $M$ codewords and minimum distance $d$ over $q$ letters | @sec:chan-codes |
| $d(C)$ | the minimum distance of a code | @sec:chan-codes |
| $R$ | the rate $(\log_q M)/n$ of a code | @sec:chan-codes |
| $\delta$ | the relative distance $d/n$ of a code | @sec:chan-codes |
| $p$ | the crossover or erasure probability of a channel | @sec:chan-channel |
| $\mathbb{P}(y \mid x)$ | the probability that the channel returns $y$ when $x$ is sent | @sec:chan-channel |
| $h(x)$ | the binary entropy function | @sec:chan-entropy |
| $h_q(x)$ | the $q$-ary entropy function | @sec:chan-entropy |
