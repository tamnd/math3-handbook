---
title: String algorithms
---

Search for the word $a^{31}b$ in the text $a^{63}b$. A program that tries each position and compares letter by letter until the first mismatch makes 1056 comparisons. At each of the 33 positions it reads 31 letters a before the b fails. A matcher that never moves back in the text makes at most 128 comparisons, twice the length of the text. @fig:str-opening shows both counts for patterns of length 1 to 32.

::: figure fig:str-opening {fig=d12-str-opening width=0.85}
Letter comparisons to find $p = a^{m-1}b$ in the text $t = a^{63}b$, against the length $m$ of the pattern. The naive matcher makes $m(n - m + 1)$ comparisons, with $n = 64$. The matcher of Knuth, Morris and Pratt stays under the dashed line $2n = 128$ for every $m$.
:::

The second matcher uses what the comparisons have already shown. After a mismatch, the letters that matched are known, and they are letters of the pattern. So the program can compute in advance, from the pattern, how far the pattern may move. This table is the prefix function, and it comes from the borders of the prefixes of the pattern: words that are both a prefix and a suffix. The same borders give the periods of a word, and the theorem of Fine and Wilf on two periods.

The chapter treats two kinds of question. In the first, a text is searched once for one pattern. The naive matcher, the fingerprints of Karp and Rabin, and the algorithm of Knuth, Morris and Pratt answer it. In the second, one text is searched many times. Then it pays to sort all suffixes of the text once. This gives the suffix array, and a binary search in it finds a pattern in $O(m \log n)$ steps. The suffix array is built by prefix doubling with radix sort as in Chapter 2, and the longest common prefixes of its neighbours follow in linear time. The chapter ends with prefixes, suffixes and periods of lists in Lean.

The Go package `examples/D12/strings` holds all algorithms of the chapter, with tests against the standard library and against brute force on random texts over small alphabets.

## Goals

After this chapter you can:

- state the string-matching problem, and bound the naive matcher in the worst case and on random texts;
- compute rolling fingerprints modulo a prime, and bound the chance of a false match of the Rabin-Karp algorithm;
- compute the prefix function of a pattern in $O(m)$ steps, and run the Knuth-Morris-Pratt algorithm with at most $2n$ comparisons;
- find all periods of a word from its borders, and state and prove the theorem of Fine and Wilf;
- build a suffix array by prefix doubling, search it for a pattern, and compute its lcp array by the method of Kasai and others;
- count the distinct substrings of a word and find its longest repeated substring from the lcp array.

## Prerequisites

From D1 you need words over an alphabet (@def:word), and the strings of school programs are enough for the notation. From F1 you need the greatest common divisor (@def:gcd), primes (@def:prime), congruences (@def:congruence) and inverses modulo a prime (@prop:inverse-mod-n). From P1 you need expectation (@def:expectation-discrete) and its linearity (@thm:linearity-expectation). From this volume you need the word RAM (@def:amz-word-ram), the potential method (@def:amz-potential, @thm:amz-potential-method), and counting sort and radix sort (@alg:srt-counting-sort, @alg:srt-radix-sort, @prop:srt-radix-correct).
