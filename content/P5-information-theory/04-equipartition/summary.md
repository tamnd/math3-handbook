---
title: Summary
---

- For independent letters, $\frac1n \log \frac1{p(X^n)} \to H(p)$ with probability one, and Chebyshev's inequality bounds the error for each $n$ (@thm:aepr-iid).
- The typical set has nearly all of the probability and about $2^{nH}$ words (@thm:aepr-typical-set). It is not the set of the most likely words (@pit:aepr-most-likely).
- For each fixed error $\delta$ in $(0, 1)$, blocks of $n$ letters need $nH + o(n)$ bits (@thm:aepr-source-coding). The next term is $\sqrt{nV} \, Q^{-1}(\delta)$ (@thm:aepr-second-order).
- A type class has $2^{nH(P)}$ words and the probability $2^{-nD(P \,\Vert\, q)}$, up to a power of $n$ (@lem:aepr-type-class). One list of $2^{nR}$ words, up to such a factor, serves all sources with $H < R$ (@thm:aepr-universal).
- A stationary source has an entropy rate, the limit of $\frac1n H(X^n)$ and of $H(X_n \mid X^{n-1})$ (@thm:aepr-rate-exists).
- For a Markov chain the rate is the mean entropy of a row (@thm:aepr-markov-rate), and the equipartition property holds from each start (@thm:aepr-markov-aep). A function of a chain has bounds from both sides (@prop:aepr-hidden).
- Without ergodicity the limit can be random (@ex:aepr-mixture). For ergodic sources it is the entropy rate (@thm:aepr-smb, stated).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $V(p)$, $V$ | the varentropy of the law $p$ | @sec:aepr-theorem |
| $T_\varepsilon^n$ | the typical set of words of length $n$ | @sec:aepr-typical |
| $N_n(\delta)$ | the least number of words with at least the probability $1 - \delta$ together | @sec:aepr-typical |
| $Q(t)$, $Q^{-1}(\delta)$ | the chance that a standard normal variable exceeds $t$, and its inverse | @sec:aepr-speed |
| $T(P)$ | the type class of $P$, the words of length $n$ with the type $P$ | @sec:aepr-types |
| $\overline H$ | the entropy rate of a stationary source | @sec:aepr-rate |
