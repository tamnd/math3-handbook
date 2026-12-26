---
title: Summary
---

- The capacity of a channel is the largest information over all input laws. The maximum exists, and it is at most $\log \min(|\mathcal{X}|, |\mathcal{Y}|)$ (@thm:cpty-exists).
- Each law $r$ on the outputs gives the upper bound $\max_x D(W_x \,\Vert\, r)$, from the identity @lem:cpty-compensation.
- An input law is best exactly if each letter in use has the same divergence from the output law and no letter has a larger one (@thm:cpty-kkt). This number is $C$.
- So $C$ is the radius of the rows around one center $q^*$, the output law of each best input law (@cor:cpty-minimax).
- For a symmetric channel the uniform law is best (@thm:cpty-symmetric). The capacities are $1 - h(\varepsilon)$ for the binary symmetric channel, $1 - \alpha$ for the erasure channel and $\log 13$ for the typewriter (@prop:cpty-examples).
- The Blahut-Arimoto algorithm multiplies each weight by 2 to the power of its divergence. Its error after $t$ steps is at most $\frac1t \log |\mathcal{X}|$, and each step gives bounds from both sides (@thm:cpty-blahut-arimoto).
- For $n$ uses without memory and without feedback the information is at most the sum over the uses (@thm:cpty-n-letters). Side by side capacities add (@cor:cpty-product). For a choice the numbers $2^C$ add (@prop:cpty-sum).
- The zero-error capacity is the limit of $\frac1n \log \alpha_n$ (@prop:cpty-zero-limit). It lies between 0 and $C$, and it depends only on which letters can be confused.
- The least price for not knowing which of finitely many sources wrote a text is the capacity of the channel from the sources to the texts (@thm:cpty-redundancy).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $W^n$ | the channel for words, $n$ uses of $W$ without memory | @sec:cpty-channels |
| $C(W)$, $C$ | the capacity, in bits for each use | @sec:cpty-capacity |
| $q^*$ | the output law of all best input laws | @sec:cpty-kkt |
| $p_t$, $q_t$, $Z_t$ | input law, output law and sum of the weights in step $t$ | @sec:cpty-blahut |
| $\alpha_n$ | the largest number of words of length $n$ of which no two can be confused | @sec:cpty-composition |
| $C_0(W)$ | the zero-error capacity | @sec:cpty-composition |
| $R(\Theta)$ | the price for not knowing which source in $\Theta$ is at work | @sec:cpty-redundancy |
