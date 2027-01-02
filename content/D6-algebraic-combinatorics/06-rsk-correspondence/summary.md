---
title: Summary
---

- Row insertion $T \leftarrow x$ gives a semistandard tableau with one more cell. The result and its new cell determine $T$ and $x$ (@prop:rskc-insertion). Two insertions in a row follow the row bumping lemma (@lem:rskc-row-bumping).
- The Robinson-Schensted correspondence $w \mapsto (P(w), Q(w))$ is a bijection from $S_n$ to the pairs of standard tableaux of one shape (@thm:rskc-robinson-schensted). So $\sum_{\lambda \vdash n} (f^\lambda)^2 = n!$ (@eq:rskc-sum-squares). The first row of $P(w)$ is as long as a longest increasing subsequence of $w$ (@thm:rskc-schensted), and $\operatorname{Des}(w) = \operatorname{Des}(Q(w))$ (@prop:rskc-descents).
- The RSK correspondence is a bijection from the matrices with entries in $\mathbb{N}$ to the pairs of semistandard tableaux of one shape. The column sums give the weight of $P$, and the row sums the weight of $Q$ (@thm:rskc-rsk). This proves the Cauchy identity (@cor:rskc-cauchy).
- The growth diagram of a permutation carries $P$ and $Q$ on two edges, and the local rules fill it without insertion (@prop:rskc-local-rules). So $P(w^{-1}) = Q(w)$, and the transpose of a matrix exchanges $P$ and $Q$ (@thm:rskc-symmetry). The symmetric matrices give $\sum_\lambda s_\lambda$ as a product (@cor:rskc-schur-sum).
- The dual RSK correspondence matches the $0$-$1$ matrices with the pairs $(P, Q)$ of one shape in which $P$ is row-strict and $Q$ is semistandard (@thm:rskc-dual). It proves the dual Cauchy identity (@cor:rskc-dual-cauchy).
- Every word is Knuth equivalent to the reading word of its insertion tableau (@prop:rskc-knuth-word). The shape of $P(w)$ gives the greatest sizes of unions of $k$ weakly increasing and of $k$ strictly decreasing subsequences (@thm:rskc-greene).
- The permutations with no increasing subsequence of length $k + 1$ have a generating function that is a $k \times k$ determinant of Bessel functions (@thm:rskc-gessel).
- The mean length of a longest increasing subsequence of a random permutation of $n$ letters is at least $\sqrt{n}$ (@prop:rskc-mean-bound). The length minus $2\sqrt{n}$, divided by $n^{1/6}$, converges in distribution to the Tracy-Widom law (@thm:rskc-bdj, stated).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $T \leftarrow x$ | the row insertion of the letter $x$ into the tableau $T$ | @sec:rskc-insertion |
| $P(w)$, $Q(w)$ | the insertion tableau and the recording tableau of a word $w$ | @sec:rskc-robinson-schensted |
| $f^\lambda$ | the number of standard tableaux of shape $\lambda$ | @sec:rskc-robinson-schensted |
| $(P, Q)$ | the pair of tableaux of a matrix under the RSK correspondence | @sec:rskc-rsk |
| $T\vert_{\le j}$, $u\vert_{\le j}$ | the entries of a tableau, the letters of a word, that are at most $j$ | @sec:rskc-symmetry |
| $g(i, j)$ | the partition at the corner $(i, j)$ of a growth diagram | @sec:rskc-symmetry |
| $\operatorname{std}(u)$ | the standardization of a word $u$, a permutation | @sec:rskc-symmetry |
| $w(T)$ | the reading word of a tableau $T$, by rows from the bottom | @sec:rskc-greene |
| $w \equiv w'$ | the words $w$ and $w'$ are Knuth equivalent | @sec:rskc-greene |
| $a_k(w)$, $d_k(w)$ | the greatest number of places in a union of $k$ weakly increasing, of $k$ strictly decreasing subsequences of $w$ | @sec:rskc-greene |
| $u_k(n)$ | the number of $w \in S_n$ with no increasing subsequence of length $k + 1$ | @sec:rskc-gessel |
| $I_r(2t)$ | the Bessel series $\sum_{m \ge 0} t^{2m + \lvert r \rvert} / (m!\,(m + \lvert r \rvert)!)$ | @sec:rskc-gessel |
| $l_n$, $d_n$ | the lengths of a longest increasing and of a longest decreasing subsequence of a random $w \in S_n$ | @sec:rskc-random |
