---
title: Partitions and tableaux in D1 and D2
---

## Partitions and tableaux in D1 and D2 {#sec:ytab-d2-link link=D2}

This section links the chapter to D2, and the rest of the book does not depend on it.

The irreducible characters of $S_n$ are indexed by the partitions of $n$. D1, in Section 7.5, counts these partitions with Euler's product $\sum_n p(n)x^n = \prod_{k \ge 1}(1 - x^k)^{-1}$. So $S_n$ has $p(n)$ irreducible characters, and $p(4) = 5$, $p(5) = 7$, $p(6) = 11$ give the sizes of the tables of Chapter 8.

The fillings of @def:ytab-kostka are the semistandard tableaux of @def:lgv-semistandard-tableau with content $\mu$. D2 counts all semistandard tableaux of shape $\lambda$ with entries at most $m$ by the determinant of @thm:lgv-tableau-count. Sorting them by their content refines this count, and the contents that are partitions give the Kostka numbers. For $\lambda = (2, 1)$ and $m = 2$, the two tableaux of D2 have the contents $(2, 1)$ and $(1, 2)$, and $K_{(2, 1)(2, 1)} = 1$.

The Robinson-Schensted correspondence turns @prop:ytab-sum-squares into a bijection [@sagan2001, Chapter 3]. Read a permutation $\sigma$ as the word $\sigma(1)\sigma(2)\cdots\sigma(n)$, and insert its letters one by one into a tableau $P$. To insert $x$ into a row, put $x$ in the place of the smallest entry larger than $x$, and insert that entry into the next row. If no entry is larger, put $x$ at the end of the row. A second tableau $Q$ records in which box each step ends. Then $\sigma \mapsto (P, Q)$ is a bijection from $S_n$ onto the pairs of standard tableaux of the same shape. Schensted showed that the first row of $P$ is as long as the longest increasing subsequence of $\sigma$. Knuth extended the map to matrices of nonnegative integers and pairs of semistandard tableaux [@sagan2001, Chapter 4]. By Young's rule, $\langle \xi^\mu, \xi^\nu \rangle = \sum_\lambda K_{\lambda\mu}K_{\lambda\nu}$, and by @prop:symr-gram it is the number of matrices with the row sums $\mu$ and the column sums $\nu$. Knuth's map proves this equality by a bijection.

By @prop:ytab-sum-squares, the numbers $(f^\lambda)^2/n!$ for $\lambda \vdash n$ are the probabilities of a measure on the partitions of $n$, the Plancherel measure. It is the law of the shape of $P$ for a uniformly random $\sigma$. Vershik and Kerov [@vershik1977], and at the same time Logan and Shepp [@logan1977], found the shape of a large random diagram. Draw the diagram with boxes of side $\sqrt{2}$, and turn it by $45$ degrees so that the outer corner of the box $(1, 1)$ is at the origin and the diagram lies above the lines $v = |u|$. Shrink it by $\sqrt{n}$. Then the upper edge tends to the curve
$$ \Omega(u) = \frac{2}{\pi}\Big(u\arcsin\frac{u}{2} + \sqrt{4 - u^2}\Big) \quad (|u| \le 2), \qquad \Omega(u) = |u| \quad (|u| > 2) . $$
@fig:ytab-limit-shape compares a random diagram of size $1000$ with this curve. The first row has a length near $2\sqrt{n}$, and so has the longest increasing subsequence of a random permutation.

::: figure fig:ytab-limit-shape {fig=a8-ytab-limit-shape width=0.95}
The shape of $P$ for a random permutation of $1000$ numbers, turned and shrunk as in the text, against the limit curve $\Omega$ of Vershik, Kerov, Logan and Shepp. The edge of the diagram stays close to the curve.
:::
