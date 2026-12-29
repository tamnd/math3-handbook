---
title: How many down-sets?
---

By @thm:brk-birkhoff, counting the distributive lattices with a given poset of join-irreducible elements is easy: there is exactly one. Counting the elements of one lattice $J(P)$ is a different matter. This section bounds $\lvert J(P) \rvert$ by the width and the height of $P$. Then it looks at the Boolean lattice $B_n$ of the subsets of an $n$-set, where the exact count is known only for small $n$.

Recall that $w(P)$ is the width of $P$, and that $h(P)$ is its height, the largest number of elements of a chain. By @thm:dlw-dilworth, $P$ has a chain partition with $w(P)$ chains.

::: proposition prop:brk-dedekind-bounds (Bounds by width and height) {lean="none: planned for Math3/D13/Ch05Birkhoff.lean, which is not written yet"}
Let $P$ be a finite poset with $w = w(P)$ and $h = h(P)$, and let $C_1, \dots, C_w$ be a chain partition of $P$. Then
$$ 2^w \le \lvert J(P) \rvert \le \prod_{i=1}^{w} \bigl( \lvert C_i \rvert + 1 \bigr) \le (h + 1)^w . $$
In particular, let $n \ge 0$, let $b = \binom{n}{\lfloor n/2 \rfloor}$, and let $D(n)$ be the number of down-sets of $B_n$. Then $2^b \le D(n) \le (n + 2)^b$.
:::

::: proof
*The lower bound.* Let $A$ be an antichain with $w$ elements. For each subset $S \subseteq A$, the set ${\downarrow} S$ of the elements below or equal to some element of $S$ is a down-set. Since $A$ is an antichain, an element of $A$ lies in ${\downarrow} S$ only when it lies in $S$. So ${\downarrow} S \cap A = S$, and the $2^w$ subsets of $A$ give $2^w$ different down-sets.

*The upper bound.* Let $D$ be a down-set. For each $i$, the set $D \cap C_i$ is a down-set of the chain $C_i$, so it consists of the $k$ smallest elements of $C_i$ for some $k$ with $0 \le k \le \lvert C_i \rvert$. So there are at most $\lvert C_i \rvert + 1$ choices for $D \cap C_i$. Since the chains cover $P$, $D$ is the union of the sets $D \cap C_i$. So $D$ is fixed by these $w$ sets, and the number of down-sets is at most the product. Each chain has at most $h$ elements, which gives the last inequality.

*The Boolean lattice.* By @cor:dlw-sperner, $w(B_n) = b$. The chain $\varnothing \subset \{1\} \subset \{1, 2\} \subset \dots \subset \{1, \dots, n\}$ has $n + 1$ elements, and no chain has more, since the sizes of the sets in a chain are all different. So $h(B_n) = n + 1$, and the bounds follow.
:::

For $P = \varnothing$, both bounds are $1$, with $w = 0$ and the empty product. For an antichain with $w$ elements, all four numbers are $2^w$.

## Dedekind numbers

The numbers $D(n)$ are the *Dedekind numbers*. They count several things. The map $D \mapsto \operatorname{Max}(D)$ is a bijection from the down-sets of a finite poset to its antichains, with the inverse $A \mapsto {\downarrow} A$. So $D(n)$ is also the number of antichains of subsets of an $n$-set. A function $f$ from the subsets of an $n$-set to $\{0, 1\}$ is *monotone* when $X \subseteq Y$ implies $f(X) \le f(Y)$. The sets $X$ with $f(X) = 0$ form a down-set, and each down-set arises from exactly one monotone $f$. So $D(n)$ is also the number of monotone functions of this kind.

The small values are easy to find by hand. $B_0$ has one element, the empty set, and two down-sets. $B_1$ is a chain with two elements and has three down-sets. $B_2$ is a square, and its six down-sets are $\varnothing$, $\{\varnothing\}$, the two sets $\{\varnothing, \{i\}\}$, the set $\{\varnothing, \{1\}, \{2\}\}$ and all of $B_2$. For $n = 3$ the count is $20$. This is the free distributive lattice of @prop:dml-free-distributive, with its $18$ elements, together with a new least and a new greatest element, as Chapter 4 remarks after that proposition.

The table below compares $D(n)$, with $b = \binom{n}{\lfloor n/2 \rfloor}$, with the bounds of @prop:brk-dedekind-bounds. The function `CountDownSets` of `examples/D13/downsets` computes the column $D(n)$ for $n \le 5$ with the method of @sec:brk-down-sets. Its tests check the values, the width $b$ and the height $n + 1$ of $B_n$, and the bounds for all posets with at most $6$ elements.

| $n$ | $b$ | $2^b$ | $D(n)$ | $(n + 2)^b$ |
| --- | --- | --- | --- | --- |
| $0$ | $1$ | $2$ | $2$ | $2$ |
| $1$ | $1$ | $2$ | $3$ | $3$ |
| $2$ | $2$ | $4$ | $6$ | $16$ |
| $3$ | $3$ | $8$ | $20$ | $125$ |
| $4$ | $6$ | $64$ | $168$ | $46656$ |
| $5$ | $10$ | $1024$ | $7581$ | $282475249$ |

The table shows that the upper bound grows much faster than $D(n)$. On a logarithmic scale the lower bound is closer: $\log_2 D(5) \approx 12.9$, against $b = 10$ and $\log_2 7^{10} \approx 28.1$.

## The later values

A computer can count the down-sets of $B_n$ one by one only for small $n$. Beyond that, better methods are needed. Table 1 of [@vanhirtumetal2023] lists the known values with their sources:

- $D(0)$ to $D(4)$: Dedekind, 1897;
- $D(5) = 7581$: Church, 1940;
- $D(6) = 7828354$: Ward, 1946;
- $D(7) = 2414682040998$: Church, 1965;
- $D(8) = 56130437228687557907788$: Wiedemann, 1991.

The ninth value was claimed in a preprint of April 2023 [@vanhirtumetal2023]:
$$ D(9) = 286386577668298411128469151667598498812366 . $$
Its third version, of 18 April 2023, notes that a preprint of C. Jäkel, which appeared on 4 April 2023, found the same value. The work appeared in 2024 in a journal [@vanhirtumetal2024], whose abstract gives the total compute time as $47{,}000$ FPGA hours. An FPGA is a chip whose circuits can be programmed for one task. The sequence A000372 of the OEIS [@oeisa000372], accessed on 29 December 2026, lists the values $D(0)$ to $D(9)$. We use none of these large values in a proof.

This ends the study of the lattices $J(P)$ for their own sake. Chapter 6 computes the Möbius function of a lattice, and the lattices $J(P)$ give its first examples. Part 3 of @prop:brk-zeta-values and @prop:brk-zeta-order already show that $\mu(\varnothing, P)$ in $J(P)$ is the value $\Omega(P, -1)$ of the order polynomial.

::: check chk:brk-dedekind

1. Give the bounds of @prop:brk-dedekind-bounds for a chain with $h$ elements, and compare them with $\lvert J(P) \rvert$.
2. Let $P$ be the disjoint union of two chains with $2$ elements. Find $\lvert J(P) \rvert$ and both bounds.
3. Which monotone function from the subsets of a $2$-set to $\{0, 1\}$ belongs to the down-set $\{\varnothing, \{1\}\}$?
:::
