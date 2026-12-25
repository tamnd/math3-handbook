---
title: How large can a code be
---

A designer fixes the length $n$ and the number of errors to correct. This fixes the least distance $d$ that the code needs, and the question is how many codewords fit.

::: definition def:cbd-aqnd (The largest size of a code)
Let $q \ge 2$ and $1 \le d \le n$, and let $Q$ be an alphabet with $q$ letters. Then $A_q(n, d)$ is the largest number of words in a set $C \subseteq Q^n$ in which any two different words have distance at least $d$.
:::

::: lean def:cbd-aqnd
:::

The set $\{aa \dots a : a \in Q\}$ has $q$ words at distance $n$, so $A_q(n, d) \ge q$. A code of size $A_q(n, d)$ may have a minimum distance larger than $d$. But then some code of the same size has minimum distance exactly $d$ (@exr:cbd-exact-distance). So $A_q(n, d)$ is also the largest $M$ for which an $(n, M, d)_q$ code exists.

Two cases are easy. For $d = 1$ all words are allowed, and $A_q(n, 1) = q^n$. For $d = n$ the words must differ in the first coordinate, so $A_q(n, n) = q$.

::: example ex:cbd-search (Distance 3)
A computer search gives $A_2(n, 3) = 2, 2, 4, 8, 16$ for $n = 3, 4, 5, 6, 7$. We may add a fixed word to all codewords, so we can assume that $0$ is in the code. The other codewords have weight at least 3, and any two of them have distance at least 3. Join two words of weight at least 3 by an edge when their distance is at least 3. A code is now a set of vertices joined pairwise, together with $0$. For $n = 7$ the graph has 99 vertices, and `LargestCode` in `examples/D5/bounds` finds the largest such set.

For $n = 7$ the code with 16 words is the Hamming code of A1. For $n = 8$ the graph has 219 vertices. We did not finish this search, and the upper bound 20 in @fig:cbd-opening comes from the proof of $A_2(9, 4) \le 20$ in [@best1978]. Our program checks a code with 20 words.
:::

A search over subsets of $2^n$ words is hopeless for large $n$. Even the table for $q = 2$ has gaps soon. So we look for bounds. Three simple changes of length are useful.

::: lemma lem:cbd-change-length (Changing the length) {lean="none: several inequalities from shortened and punctured codes with case splits; the proof is long"}
Let $q \ge 2$ and $n \ge 2$.

1. If $2 \le d \le n$, then $A_q(n, d) \le A_q(n - 1, d - 1)$.
2. If $1 \le d \le n - 1$, then $A_q(n, d) \le q \, A_q(n - 1, d)$.
3. If $d$ is odd and $1 \le d \le n$, then $A_2(n, d) = A_2(n + 1, d + 1)$.
:::

::: proof
Let $C$ have $A_q(n, d)$ words with all distances at least $d$.

1. Delete the last coordinate of every codeword. Each distance falls by at most 1, so it is still at least $d - 1 \ge 1$. So the new words are distinct, and there are as many as before.
2. Some letter $a$ is the last letter of at least $|C|/q$ codewords. Take these codewords and delete their last letter $a$. Their distances do not change, so $|C|/q \le A_q(n - 1, d)$.
3. The first part gives $A_2(n + 1, d + 1) \le A_2(n, d)$. For the other direction, add to each word of $C$ a bit that makes its weight even. Two words of even weight have an even distance, by the formula $\operatorname{wt}(x + y) = \operatorname{wt}(x) + \operatorname{wt}(y) - 2 \operatorname{wt}(x \wedge y)$ of @exr:chan-weight-parity. The new distances are at least $d$ and even, and $d$ is odd, so they are at least $d + 1$.
:::

By the third part, the row $d = 4$ of @fig:cbd-opening is the row $d = 3$ moved by one step. The second part gives $A_2(9, 3) \le 2 \cdot 20 = 40$, so the values 40 and $A_2(9, 4) = 20$ follow from $A_2(8, 3) = 20$ and a code with 40 words. Our program checks such a code.

## The plane of rate and distance

A code of length $n$ with $M$ words has the rate $R = \frac{1}{n} \log_q M$ and the relative distance $\delta = d/n$. In Chapter 1 we drew it as the point $(\delta, R)$ of the unit square (@sec:chan-limits). Every upper bound for $A_q(n, d)$ forbids a region of this square, and every lower bound promises codes in a region. Sections 4.2 to 4.4 prove three upper bounds, @sec:cbd-gv proves a lower bound, and @sec:cbd-asymptotic draws all of them for large $n$.

::: check chk:cbd-opening
1. Find $A_3(2, 2)$ and $A_2(3, 2)$.
2. Use the figure and @lem:cbd-change-length to find $A_2(10, 4)$ and $A_2(10, 6)$.
3. Why may we assume that $0$ is a codeword when we search for $A_2(n, d)$?
:::
