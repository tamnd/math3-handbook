---
title: Summary
---

- A finite set $A$ has size $n$ when there is a bijection from $[n] = \{1, \dots, n\}$ to $A$ (@def:finite-count). A bijection keeps the size (@prop:cnt-same-size), and this is the base of every count in the chapter.
- The sum rule: the size of a union of disjoint finite sets is the sum of their sizes (@thm:sum-rule). The complement rule counts what a set leaves out. Overlaps and missing cases are the two common errors.
- The product rule: $\lvert A \times B \rvert = \lvert A \rvert \cdot \lvert B \rvert$, and in its general form a sequence of $k$ choices, where the $i$-th choice always has $n_i$ options, gives $n_1 n_2 \cdots n_k$ results (@thm:product-rule).
- A word of length $k$ over an alphabet $A$ is an element of $A^k$ (@def:word). There are $n^k$ words of length $k$ over $n$ letters, and $\lvert B \rvert^{\lvert A \rvert}$ functions from $A$ to $B$ (@thm:count-functions).
- A set of $n$ elements has $2^n$ subsets (@thm:count-subsets), by the bijection between subsets and binary words. A program lists them by counting from 0 to $2^n - 1$ in binary (@alg:enumerate-subsets).
- A bijective proof shows that two sets have the same size by a bijection between them. Toggling the element 1 shows that $[n]$ has as many even as odd subsets (@prop:cnt-even-odd).
- Double counting counts one set of pairs by rows and by columns, and the two sums agree (@thm:double-counting). Always name the set that both sides count.
- The handshake count: the sum of the degrees is twice the number of handshakes (@prop:handshake-count), so the number of people with an odd count is even.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $[n]$ | the set $\{1, 2, \dots, n\}$ of the first $n$ positive integers | @sec:what-counting-means |
| $\lvert A \rvert$ | the number of elements of a finite set $A$ | @sec:what-counting-means |
| $A^{k}$ | the set of words of length $k$ over the alphabet $A$ | @sec:functions-subsets-words |
| $B^{A}$ | the set of functions from $A$ to $B$ | @sec:functions-subsets-words |
| $\chi_{S}$ | the indicator function of a subset $S$, with the value 1 on $S$ and 0 off $S$ | @sec:functions-subsets-words |
| $\mathcal{P}(A)$ | the power set of $A$, the set of its subsets | @sec:functions-subsets-words |
| $\lfloor x \rfloor$ | the integer part of $x$, the largest integer at most $x$ | @sec:double-counting |
| $\deg(p)$ | the number of handshakes that contain $p$ | @sec:handshake-count |
