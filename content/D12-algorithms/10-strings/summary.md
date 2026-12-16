---
title: Summary
---

- The naive matcher tries every shift and makes at most $m(n - m + 1)$ comparisons. On a random text it makes at most $\frac{\sigma}{\sigma - 1}(n - m + 1)$ comparisons on average (@alg:str-naive, @prop:str-naive-expected).
- Rabin-Karp compares fingerprints modulo a prime $q$ and updates them in $O(1)$ steps per window. Two different words of length $m$ collide with probability at most $(m - 1)/q$ for a random base (@def:str-fingerprint, @alg:str-rabin-karp, @thm:str-rabin-karp).
- A border is a proper prefix that is also a suffix. The borders of a word form the chain of its longest borders, and the prefix function gives them for all prefixes of a pattern in $O(m)$ steps (@def:str-border, @prop:str-border-chain, @def:str-prefix-function, @alg:str-prefix-function, @prop:str-prefix-function-linear).
- Knuth-Morris-Pratt reads each letter of the text once, follows the prefix function on a mismatch, and makes at most $2n$ comparisons (@alg:str-kmp, @thm:str-kmp). The prefix function stores the automaton of the pattern in $O(m)$ space, without its table of $(m + 1)\sigma$ entries.
- The periods of a word are its length minus the lengths of its borders. By the theorem of Fine and Wilf, two periods $p$ and $q$ give the period $\gcd(p, q)$ when $n \ge p + q - \gcd(p, q)$, and the bound is sharp (@def:str-period, @prop:str-period-border, @thm:str-fine-wilf).
- The suffix array lists the suffixes in sorted order. Prefix doubling with radix sort builds it in $O(n \log n)$ steps, and two binary searches find the occurrences of a pattern with $O(m \log n)$ comparisons (@def:str-suffix-array, @thm:str-prefix-doubling, @alg:str-suffix-array, @alg:str-sa-search, @prop:str-sa-search).
- The lcp array gives the longest repeated factor and the number $n(n + 1)/2 - \sum_i \mathrm{lcp}[i]$ of distinct factors. Kasai's method computes it in $O(n)$ steps, since the lcp falls by at most 1 from one position to the next (@def:str-lcp, @thm:str-kasai, @alg:str-kasai, @prop:str-distinct-substrings). The suffix tree carries the same information.
- In Lean, `List.IsPrefix`, `List.IsSuffix` and `List.IsInfix` describe the factors, `List.HasPeriod.gcd` is the theorem of Fine and Wilf, and small cases are checked by `decide`.
