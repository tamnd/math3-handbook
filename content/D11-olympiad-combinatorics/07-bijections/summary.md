---
title: Summary
---

- A bijection proves that two sets have the same size, and a map that is $k$ to 1 proves $\lvert A \rvert = k \lvert B \rvert$. The compositions of $n$ into $k$ parts match the sets of $k - 1$ gaps between $n$ dots (@ex:bij-compositions). In the lamps of IMO 2008, a map that is $2^{k-n}$ to 1 gives $N = 2^{k-n} M$ without computing $N$ or $M$ (@prop:bij-lamps).
- Dyck paths, binary trees, bracketings and triangulations are one object in four forms. The triangle on the base of a polygon is the root of the tree, and the diagonals carry the products of the bracketing.
- Integers at most 1 around a circle with the sum $k \ge 1$ have exactly $k$ good starts (@thm:bij-cycle-lemma). So $\frac{a - b}{a + b} \binom{a+b}{a}$ words with $a$ letters $+1$ and $b$ letters $-1$ have only positive partial sums (@prop:bij-good-words), and $C_n = \binom{2n+1}{n}/(2n + 1)$ (@ex:bij-catalan-rotation).
- An involution that reverses the sign outside its fixed points leaves only the fixed points in a signed sum (@lem:bij-involution). Toggling one element proves alternating sums of binomial coefficients (@ex:bij-partial-alternating), and toggling the least index proves inclusion and exclusion and the formula for $D_n$.
- Two kinds of derangements, by the length of the cycle through $n$, give $D_n = (n - 1)(D_{n-1} + D_{n-2})$ (@prop:bij-derangement-recurrence).
- Splitting the parts and merging equal parts by the base-$k$ digits of their numbers is a bijection between partitions with no part divisible by $k$ and partitions with no part $k$ or more times (@thm:bij-glaisher).
- Franklin's move between the base and the slope of a diagram is a sign-reversing involution on the partitions into distinct parts. Only the partitions of the pentagonal numbers $j (3j \mp 1)/2$ resist it, so $e(n) - o(n)$ is $(-1)^j$ or 0 (@thm:bij-pentagonal).
- An injection proves an inequality, and a set outside its values makes the inequality strict. Moving the first number next to its partner proves that most permutations of IMO 1989 have the property P (@prop:bij-imo1989).
- A shift splits a set into orbits. When each orbit has $p$ elements and holds one good element, the count is a division. This gives $\frac1p \bigl( \binom{2p}{p} - 2 \bigr) + 2$ subsets in IMO 1995 (@prop:bij-imo1995).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $e(n)$ | the number of partitions of $n$ into an even number of distinct parts | @sec:bij-partitions |
| $o(n)$ | the number of partitions of $n$ into an odd number of distinct parts | @sec:bij-partitions |
