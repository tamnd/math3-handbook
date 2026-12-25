---
title: Lattices
---

In the subsets of a set, two sets $S$ and $T$ have a smallest set above both, their union, and a largest set below both, their intersection. In the divisors of $n$ the least common multiple and the greatest common divisor play these roles. This section names the posets with this property and meets the four lattices of the chapter.

## Meets and joins

::: definition def:mob-lattice (Lattice)
A **lattice** is a poset $L$ in which each two elements $s, t$ have a [[least-upper-bound|least upper bound]] $s \vee t$, their join, and a [[greatest-lower-bound|greatest lower bound]] $s \wedge t$, their meet.
:::

::: lean def:mob-lattice
:::

By F1, a least upper bound is unique when it exists, so $s \vee t$ and $s \wedge t$ are well defined. By induction each finite nonempty subset of $L$ has a join and a meet. So a finite lattice has a least element $\hat{0}$, the meet of all its elements, and a greatest element $\hat{1}$. Each interval of a lattice is again a lattice, with the same meets and joins.

Not every poset with $\hat{0}$ and $\hat{1}$ is a lattice. Take two elements $a, b$ above $\hat{0}$, two elements $c, d$ that each cover both $a$ and $b$, and $\hat{1}$ above $c$ and $d$. Then $a$ and $b$ have the two upper bounds $c$ and $d$, which are not comparable, so $a \vee b$ does not exist.

## Four lattices

The subsets of a set $S$, ordered by inclusion, form the **Boolean lattice** $B_S$, with $T \vee U = T \cup U$ and $T \wedge U = T \cap U$. We write $B_n$ for $B_{[n]}$. It has $2^n$ elements and the rank $n$. @fig:mob-boolean draws $B_4$.

::: figure fig:mob-boolean {fig=d2-mob-boolean width=0.75}
The Boolean lattice $B_4$ of the subsets of $\{1, 2, 3, 4\}$, with the empty set at the bottom. The rows hold the sets of sizes 0 to 4, with $1, 4, 6, 4, 1$ elements. The interval $[\{1\}, \{1, 2, 3\}]$ is coloured. It is a square, a copy of $B_2$.
:::

The divisors of a positive integer $n$, ordered by divisibility, form the **divisor lattice** $D_n$, with $a \vee b = \operatorname{lcm}(a, b)$ and $a \wedge b = \gcd(a, b)$. By @ex:mob-divisors-product it is a product of chains, one for each prime factor of $n$. @fig:mob-divisor draws $D_{60}$, with $60 = 2^2 \cdot 3 \cdot 5$, as the box $C_2 \times C_1 \times C_1$.

::: figure fig:mob-divisor {fig=d2-mob-divisor width=0.7}
The divisor lattice $D_{60}$, drawn as a box. The edges that multiply by 2, by 3 and by 5 each have their own colour, and they point in three directions. The 12 divisors sit at the corners of two stacked cubes.
:::

The subspaces of $\mathbb{F}_p^n$, ordered by inclusion, form the lattice $L_n(p)$, with $U \vee W = U + W$ and $U \wedge W = U \cap W$. Its rank function is the dimension, and by @thm:qan-subspace-count it has $\binom{n}{k}_p$ elements of rank $k$. @fig:mob-subspace draws $L_3(2)$, with the 7 lines and 7 planes of the Fano plane of Chapter 4.

::: figure fig:mob-subspace {fig=d2-mob-subspace width=1.0}
The lattice $L_3(2)$ of the subspaces of $\mathbb{F}_2^3$. Each line is named by its nonzero vector, and each plane by the three nonzero vectors that it holds. The plane $\{001, 010, 011\}$ and the three lines that it contains are coloured. Each line lies in 3 planes, and each plane contains 3 lines.
:::

The fourth lattice is the one of @fig:mob-opening.

::: definition def:mob-partition-lattice (Partition lattice)
Let $\sigma$ and $\tau$ be set partitions of $[n]$. Then $\sigma$ refines $\tau$, written $\sigma \le \tau$, if each block of $\sigma$ lies inside a block of $\tau$. The set partitions of $[n]$ ordered by refinement form the **partition lattice** $\Pi_n$.
:::

::: lean def:mob-partition-lattice
:::

Refinement is a partial order. The least element $\hat{0}$ of $\Pi_n$ is the partition into $n$ singletons, and the greatest element $\hat{1}$ is the partition with one block. The meet $\sigma \wedge \tau$ has as blocks the nonempty intersections of a block of $\sigma$ with a block of $\tau$. The join $\sigma \vee \tau$ puts $i$ and $j$ in the same block when a sequence $i = i_0, i_1, \dots, i_m = j$ has each two neighbours in the same block of $\sigma$ or of $\tau$. So $\Pi_n$ is a lattice. Its number of elements is the [[bell-number|Bell number]] of D1, and it is graded with the rank $n - k$ for a partition into $k$ blocks. There are $S(n, k)$ elements of rank $n - k$.

The intervals of $\Pi_n$ are products of smaller partition lattices, and this fact drives the computations of @sec:mob-computing.

::: proposition prop:mob-partition-intervals (Intervals of the partition lattice) {lean="none: lattice isomorphisms of `Finpartition`, long"}
Let $\sigma \le \tau$ in $\Pi_n$, and let the blocks $T_1, \dots, T_m$ of $\tau$ contain $c_1, \dots, c_m$ blocks of $\sigma$. Then $[\sigma, \tau]$ is isomorphic to $\Pi_{c_1} \times \dots \times \Pi_{c_m}$. In particular $[\sigma, \hat{1}]$ is isomorphic to $\Pi_k$, where $k$ is the number of blocks of $\sigma$.
:::

::: proof
First let $\tau = \hat{1}$. A partition $\pi \ge \sigma$ is a union of blocks of $\sigma$ in each of its blocks, so it is a set partition of the set of the $k$ blocks of $\sigma$. This map from $[\sigma, \hat{1}]$ to the partitions of a $k$-set is a bijection, and it keeps the refinement order in both directions. So $[\sigma, \hat{1}] \cong \Pi_k$.

In general, a partition $\pi$ with $\sigma \le \pi \le \tau$ splits each block $T_j$ of $\tau$ into blocks that are unions of blocks of $\sigma$. So $\pi$ is a tuple of partitions, one of the $c_j$ blocks of $\sigma$ in $T_j$ for each $j$, and each such tuple gives one $\pi$. Again the order is kept in both directions.
:::

## Distributive lattices

The meet and the join of sets satisfy the law $S \cap (T \cup U) = (S \cap T) \cup (S \cap U)$. A lattice is [distributive]{.idx} if $s \wedge (t \vee u) = (s \wedge t) \vee (s \wedge u)$ for all $s, t, u$. The Boolean lattices are distributive, and so are the divisor lattices, since $\gcd(a, \operatorname{lcm}(b, c)) = \operatorname{lcm}(\gcd(a, b), \gcd(a, c))$ holds prime by prime. The other two lattices are not. In $L_2(p)$ take three different lines $U, W, Z$. Then $U \cap (W + Z) = U$, but $(U \cap W) + (U \cap Z) = \{\mathbf{0}\}$. In $\Pi_3$ the three partitions with one pair fail in the same way. A later volume on posets and lattices studies the distributive lattices, and shows that each finite one is a lattice of the subsets of a poset that are closed downward.

::: check chk:mob-lattices
1. Compute $12 \vee 18$ and $12 \wedge 18$ in $D_{36}$, and find the elements of the interval $[2, 36]$.
2. In $\Pi_4$ compute the meet and the join of $\{1, 2\} \{3, 4\}$ and $\{1, 3\} \{2\} \{4\}$.
3. Let $\sigma = \{1, 2\} \{3\} \{4, 5, 6\}$ in $\Pi_6$. How many partitions $\tau \ge \sigma$ are there?
:::
