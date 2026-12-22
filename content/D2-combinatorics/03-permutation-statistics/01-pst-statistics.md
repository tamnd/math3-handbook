---
title: Statistics and their distributions
---

A permutation has many numbers attached to it: the number of its cycles, of its fixed points, of its inversions. Each such number sorts the $n!$ permutations of $[n]$ into classes, and the sizes of the classes form a row of numbers. This section sets up the language for such rows, the generating polynomial, and the main question of the chapter: when do two different statistics give the same row?

## Statistics

We write a permutation $w$ of $[n]$ in one-line notation, $w = w_1 w_2 \cdots w_n$ with $w_i = w(i)$, and we write $S_n$ for the set of the $n!$ permutations of $[n]$. The cycles of $w$ are those of D1 Chapter 8 (@def:cycle-decomposition).

::: definition def:pst-statistic (Permutation statistic)
A **permutation statistic** is a function $\operatorname{st}$ that assigns to each permutation $w$ of each $[n]$ a nonnegative integer $\operatorname{st}(w)$. Its distribution on $S_n$ is the list of the numbers $|\{w \in S_n : \operatorname{st}(w) = k\}|$ for $k = 0, 1, 2, \dots$, and its generating polynomial is
$$ \sum_{w \in S_n} q^{\operatorname{st}(w)} = \sum_{k \ge 0} |\{w \in S_n : \operatorname{st}(w) = k\}| \, q^k . $$ {#eq:pst-gen-poly}
Two statistics are [equidistributed]{.idx} on $S_n$ if they have the same generating polynomial.
:::

::: lean def:pst-statistic
:::

Three statistics come from the cycles and the values:

- $\operatorname{cyc}(w)$, the number of cycles of $w$;
- $\operatorname{fix}(w)$, the number of [fixed points]{.idx}, the $i$ with $w_i = i$;
- $\operatorname{rec}(w)$, the number of [records]{.idx} of $w$, the entries $w_j$ larger than all entries $w_i$ with $i < j$. Other books call them left-to-right maxima.

The table lists them for the six permutations of $[3]$.

| $w$ | 123 | 132 | 213 | 231 | 312 | 321 |
| --- | --- | --- | --- | --- | --- | --- |
| $\operatorname{cyc}$ | 3 | 2 | 2 | 1 | 1 | 2 |
| $\operatorname{rec}$ | 3 | 2 | 2 | 2 | 1 | 1 |
| $\operatorname{fix}$ | 3 | 1 | 1 | 0 | 0 | 1 |

The generating polynomials are $q^3 + 3q^2 + 2q$ for $\operatorname{cyc}$ and $\operatorname{rec}$, and $q^3 + 3q + 2$ for $\operatorname{fix}$. So $\operatorname{cyc}$ and $\operatorname{rec}$ are equidistributed on $S_3$, but they are different functions: $\operatorname{cyc}(231) = 1$ and $\operatorname{rec}(231) = 2$.

The generating polynomial holds the whole distribution. At $q = 1$ it gives $n!$. Its derivative at $q = 1$ gives the sum $\sum_w \operatorname{st}(w)$, so the derivative divided by $n!$ is the average of the statistic over $S_n$. At $q = -1$ it gives the difference between the number of $w$ with $\operatorname{st}(w)$ even and the number with $\operatorname{st}(w)$ odd.

## The first example: cycles

By @prop:ptn-rising-expansion, the number of permutations of $[n]$ with $k$ cycles is the Stirling number $c(n, k)$, and
$$ \sum_{w \in S_n} q^{\operatorname{cyc}(w)} = \sum_{k} c(n, k) \, q^k = q (q + 1) (q + 2) \cdots (q + n - 1) . $$ {#eq:pst-cycles}
The proof in D1 removes $n$ from its cycle. The factor $q + n - 1$ says: $n$ is a fixed point, which adds a cycle and the factor $q$, or $n$ follows one of the $n - 1$ other elements in a cycle, which adds no cycle. Most proofs of this chapter have this shape. They remove the largest letter, or the last one, and track how the statistic changes.

The records have the same distribution, and the proof has the same shape.

::: example ex:pst-records (Records)
We show that $\sum_{w \in S_n} q^{\operatorname{rec}(w)} = q (q + 1) \cdots (q + n - 1)$. Look at the last entry $w_n$. If $w_n = n$, it is a record. If $w_n < n$, it is not, since $n$ comes before it. In both cases the records of $w$ among the first $n - 1$ places are the records of $w_1 \cdots w_{n-1}$. Now replace the values of $w_1 \cdots w_{n-1}$ by $1, \dots, n - 1$ in the same order. This [standardization]{.idx} keeps the order of any two entries, so it keeps the records. For each $v \in S_{n-1}$ and each value $w_n$ there is exactly one $w$ that ends in $w_n$ and standardizes to $v$. So
$$ \sum_{w \in S_n} q^{\operatorname{rec}(w)} = (q + n - 1) \sum_{v \in S_{n-1}} q^{\operatorname{rec}(v)} , $$
where $q$ comes from $w_n = n$ and $n - 1$ from the other values. Induction from $S_1$, with the polynomial $q$, gives the product.
:::

So $\operatorname{cyc}$ and $\operatorname{rec}$ are equidistributed on every $S_n$. The two proofs compare the same recurrence, but they give no map that takes cycles to records. @sec:pst-fundamental-bijection gives such a map. A proof by a bijection says more than a proof by generating polynomials: often the map keeps a second statistic too.

## The plan of the chapter

The opening figure, @fig:pst-opening, shows the distribution of the number of inversions on $S_4$. The next section proves that its generating polynomial is the product $(1)(1 + q)(1 + q + q^2) \cdots (1 + q + \dots + q^{n-1})$. @sec:pst-major-index meets a second statistic with the same polynomial, the major index, and @sec:pst-eulerian a statistic with a new distribution, the number of descents. Its numbers are the Eulerian numbers. @sec:pst-fundamental-bijection finds the Eulerian numbers again among the cycles, and @sec:pst-patterns counts the permutations that avoid a pattern.

The programs of the chapter are in `examples/D2/permstat`. The function `Distribution(n, st)` runs over $S_n$ with `NextPermutation` of `examples/D1/permutations` and returns @eq:pst-gen-poly as a polynomial of the package `examples/D2/poly`. The tests compare it with the formulas of the chapter for $n \le 9$.

::: check chk:pst-statistics
1. List the generating polynomial of $\operatorname{fix}$ on $S_4$. Its coefficients count the permutations of $[4]$ by their number of fixed points.
2. Use @eq:pst-cycles to find the average number of cycles of a permutation of $[4]$.
:::
