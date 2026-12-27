---
title: Summary
---

- A code for words of length $n$ and a law on these words are the same up to 2 bits. The mean extra cost is the redundancy, and the extra cost on one text is the regret (@def:lziv-regret).
- Counting first has a regret of at most $\log (n + 1)$ (@prop:lziv-two-part). It is the same law as the rule that adds 1 to each count.
- The estimator that adds $\frac12$ has a regret of at most $\frac12 \log n + 1$ on each text of $n$ bits (@thm:lziv-kt). With contexts of $k$ bits this price occurs $2^k$ times (@prop:lziv-contexts).
- Each law pays at least $\frac12 \log n - 1.9$ bits at some coin (@thm:lziv-minimax-lower).
- The Lempel-Ziv parsing cuts a text into phrases, each one an old phrase and a new letter. A text of $n$ letters has at most $(1 + \delta_n) \frac n{\log_m n}$ phrases (@lem:lziv-phrase-count).
- On each text $c \log c$ is at most the cost of each model of order $k$ plus $n \, \eta_k(n)$ (@prop:lziv-individual). So the code reaches the entropy rate of each ergodic source (@thm:lziv-optimal).
- The mean time until a letter comes back is 1 over its probability, for an ergodic source (@thm:lziv-kac). A pointer to the last place of a word has about as many bits as the logarithm of 1 over its probability (@thm:lziv-past).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $p_\theta$ | the law of $n$ flips of a coin with the chance $\theta$ for a 1 | @sec:lziv-redundancy |
| $q^*$ | the law that chooses the count first, equal to the mean of all $p_\theta$ | @sec:lziv-redundancy |
| $\kappa(a, b)$ | the product of the chances for $a$ zeros and $b$ ones | @sec:lziv-kt |
| $c(x^n)$ | the number of phrases of $x^n$ | @sec:lziv-parsing |
| $L(x^n)$ | the length of the Lempel-Ziv code word in bits | @sec:lziv-parsing |
| $\delta_n$ | the correction in the bound of the number of phrases | @sec:lziv-parsing |
| $C_Q(x^n)$ | the cost of $x^n$ for a model $Q$ of order $k$ | @sec:lziv-optimal |
| $c_{\ell, s}$ | the number of phrases with $\ell$ letters and the state $s$ | @sec:lziv-optimal |
| $\eta_k(n)$ | the loss for each letter against models of order $k$ | @sec:lziv-optimal |
| $R$ | the time until a letter or a word comes back | @sec:lziv-recurrence |
| $E(k)$ | the code word of the integer $k$ | @sec:lziv-recurrence |
