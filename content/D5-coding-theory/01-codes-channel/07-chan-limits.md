---
title: What a good code needs
---

A good code has a high rate, a large minimum distance and a fast decoder, and these demands pull against each other. The table lists the codes that we met.

| Code | $(n, M, d)$ | rate $R$ | relative distance $\delta$ |
|:--|:--|:--|:--|
| parity code of length 3 | $(3, 4, 2)$ | $0.67$ | $0.67$ |
| repetition code of length $n$ | $(n, 2, n)$ | $1/n$ | $1$ |
| the code of length 6 found by search | $(6, 8, 3)$ | $0.5$ | $0.5$ |
| Hamming code of A1 | $(7, 16, 3)$ | $0.57$ | $0.43$ |
| Hamming code of length $2^r - 1$ | $(2^r - 1, 2^{n - r}, 3)$ | $1 - r/n$ | $3/n$ |

Each family gives up one demand. The repetition codes keep $\delta = 1$, but their rate tends to 0. The Hamming codes have a rate near 1 and a fast decoder, but $\delta \to 0$ (@ex:chan-hamming-family). For the random codes of @thm:chan-shannon-bsc we know no fast decoder.

## The plane of rate and distance

Draw each code as the point $(\delta, R)$ of the unit square. Which points can codes of every large length reach? Chapter 4 answers in part. No code of length $n$ lies above the line $R = 1 - \delta + 1/n$, by the Singleton bound, so long codes come close to the line $R = 1 - \delta$ at best. The count of disjoint balls in @ex:chan-no-six becomes the Hamming bound $R \le 1 - h(\delta/2)$ for long binary codes, by @thm:chan-ball-entropy. In the other direction, a greedy choice of codewords reaches $R \ge 1 - h(\delta)$ for every $\delta < 1/2$, the bound of Gilbert and Varshamov. The best curve lies somewhere between these bounds, and nobody knows where.

The plane also separates errors chosen by an adversary from errors chosen by chance. To correct every pattern of $pn$ errors, a code needs $d \ge 2pn + 1$, so $\delta > 2p$. The Hamming bound then caps its rate at about $1 - h(p)$, and the bounds of Chapter 4 push the cap lower. Random errors are kinder: @thm:chan-shannon-bsc reaches every rate below $1 - h(p)$, since the decoder may fail on rare patterns.

## Fast decoding

Nearest codeword decoding by search (@alg:chan-nearest) takes about $Mn = n 2^{Rn}$ steps for a binary code, which is hopeless for length 1000. The Hamming code of A1 escapes the search: its syndrome names the wrong bit. The rest of this volume builds codes with enough algebra to decode them fast. Chapter 2 starts with linear codes and their syndromes. Part II builds Reed-Solomon, BCH and Reed-Muller codes with algebraic decoders, and Part IV builds expander codes that decode in linear time and list decoders that go beyond half the minimum distance.

## Entropy and capacity {#sec:chan-information}

The function $h$ of @sec:chan-entropy is the entropy of a random bit that is 1 with probability $x$. P5 (Information Theory) defines the entropy of any random variable, the mutual information of two random variables, and the capacity of any channel. It proves Shannon's theorem and its converse in that general form, and the converse of @prop:chan-shannon-converse is the case of the binary symmetric channel.

## Codes that compress {#sec:chan-link-d12 link=D12}

Source coding removes redundancy to save space, the opposite of this chapter. D12 builds [[prefix-code|prefix codes]], in which no codeword begins another, and proves that [[huffman-code|Huffman codes]] give the least mean length for given letter frequencies. A prefix code has codewords of different lengths, so it is not a block code.

## Distances in analysis {#sec:chan-link-n3 link=N3}

N3 meets the [[hamming-distance|Hamming distance]] (@def:ms-hamming-distance) as one of its first examples of a metric space, next to the edit distance (@def:ms-edit-distance). The edit distance also counts insertions and deletions, and suits channels that lose or add symbols.

::: check chk:chan-limits
1. Place the codes of the table in the plane of $\delta$ and $R$. Which of them lie above the line $R = 1 - \delta$, and which lie on it?
2. A binary code must correct every pattern of 10 errors in words of length 100. What is the least minimum distance it can have?
3. Why does the Hamming decoder of A1 not need the search of @alg:chan-nearest?
:::
