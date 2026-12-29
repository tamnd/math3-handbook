---
title: Three lattices from earlier chapters
---

Three families from earlier chapters carry a natural order: the stable matchings of D1 Chapter 12, the maximum antichains of Chapter 1 and the partitions in a box of D2 Chapter 4. This section shows that each of them is a distributive lattice. For the first two, the proof maps the family into a product of chains, and the join and the meet act in each coordinate. In each case we find the join-irreducible elements in a small example and so the poset that @thm:brk-birkhoff gives.

## Stable matchings

We use the setting of D1 Chapter 12. There are $n \ge 1$ proposers and $n$ receivers. Each proposer has a list of all receivers in a strict order of preference, and each receiver has such a list of all proposers. A matching is a perfect matching of the proposers with the receivers. For a matching $M$, we write $M(p)$ for the partner of the proposer $p$ and $M(r)$ for the partner of the receiver $r$. A matching is stable when it has no blocking pair (@def:stable-matching). By @thm:gale-shapley, there is at least one stable matching.

For two receivers $r$ and $r'$, the proposer $p$ *likes $r$ at least as much as* $r'$ when $r = r'$ or $p$ prefers $r$ to $r'$. Since the lists are strict, for any two receivers $p$ likes one of them at least as much as the other. For matchings $M$ and $M'$, write $M \le M'$ when each proposer $p$ likes $M'(p)$ at least as much as $M(p)$. This is a partial order. It is reflexive and transitive, since each list is a strict order. If $M \le M'$ and $M' \le M$, then $M(p) = M'(p)$ for each $p$, so $M = M'$. We call it the *order of the proposers*.

::: proposition prop:brk-stable (Stable matchings form a distributive lattice) {lean="none: Mathlib has no stable matchings; planned for Math3/D13/Ch05Birkhoff.lean, which is not written yet"}
Fix $n \ge 1$ and the lists of $n$ proposers and $n$ receivers. The set of the stable matchings, in the order of the proposers, is a distributive lattice. For stable matchings $M$ and $M'$:

1. the join $M \vee M'$ gives each proposer $p$ the receiver that $p$ likes more among $M(p)$ and $M'(p)$, and the meet $M \wedge M'$ gives $p$ the one that $p$ likes less;
2. in $M \vee M'$ each receiver $r$ gets the proposer that $r$ likes less among $M(r)$ and $M'(r)$, and in $M \wedge M'$ the one that $r$ likes more.
:::

::: proof
*Two stable matchings.* Let $M$ and $M'$ be stable, and let $p$ be a proposer that prefers $r = M(p)$ to $M'(p)$. We show that $r$ prefers $M'(r)$ to $p$. Since $M'(p) \ne r$, also $M'(r) \ne p$. If $r$ preferred $p$ to $M'(r)$, then $p$ and $r$ would each prefer the other to the partner in $M'$. Then $(p, r)$ would be a blocking pair of $M'$, which is impossible. Since the list of $r$ is strict, $r$ prefers $M'(r)$ to $p$.

*The join is a matching.* Let $N(p)$ be the receiver that $p$ likes more among $M(p)$ and $M'(p)$. Suppose that two proposers $p \ne q$ have $N(p) = N(q) = r$. Since $M$ and $M'$ are matchings, $r$ cannot be $M(p)$ and $M(q)$ at the same time, or $M'(p)$ and $M'(q)$. So we may assume that $r = M(p) = M'(q)$. Then $M'(p) \ne r$, and so $p$ prefers $r = M(p)$ to $M'(p)$. By the first step, $r$ prefers $M'(r) = q$ to $p$. In the same way $q$ prefers $r = M'(q)$ to $M(q)$, and the first step with $M$ and $M'$ exchanged shows that $r$ prefers $M(r) = p$ to $q$. These two preferences contradict each other. So $N$ takes $n$ different values on the $n$ proposers, and it is a perfect matching.

*Each receiver gets its worse partner.* Let $r$ be a receiver. If $M(r) = M'(r)$, there is nothing to show. Otherwise let $p = N(r)$, and say that $N(p) = M(p) = r$; the case $N(p) = M'(p)$ is the same. Then $M'(p) \ne r$, so $p$ prefers $M(p)$ to $M'(p)$. By the first step, $r$ prefers $M'(r)$ to $p = M(r)$. So $N(r)$ is the partner that $r$ likes less.

*The join is stable.* Suppose that $(p, r)$ is a blocking pair of $N$. The proposer $p$ prefers $r$ to $N(p)$, and so it prefers $r$ to both $M(p)$ and $M'(p)$. The receiver $r$ prefers $p$ to $N(r)$, and $N(r)$ is $M(r)$ or $M'(r)$; say $N(r) = M(r)$. Then $r \ne M(p)$, $p$ prefers $r$ to $M(p)$, and $r$ prefers $p$ to $M(r)$. So $(p, r)$ is a blocking pair of $M$, which is impossible. The case $N(r) = M'(r)$ gives a blocking pair of $M'$ in the same way.

*The least upper bound.* By its definition, $M \le N$ and $M' \le N$. Let $K$ be a stable matching with $M \le K$ and $M' \le K$. Each proposer $p$ likes $K(p)$ at least as much as $M(p)$ and $M'(p)$, and so at least as much as $N(p)$. So $N \le K$, and $N = M \vee M'$.

*The meet.* The definition of a stable matching does not change when the proposers and the receivers exchange their roles. Apply the first four steps with the roles exchanged. They show that the matching $W$ in which each receiver gets the partner that it likes more among $M(r)$ and $M'(r)$ is stable. In $W$ each proposer gets the partner that it likes less among $M(p)$ and $M'(p)$. So $W \le M$ and $W \le M'$. If $K$ is stable with $K \le M$ and $K \le M'$, then each $p$ likes $W(p)$ at least as much as $K(p)$, so $K \le W$, and $W = M \wedge M'$. This proves Parts 1 and 2.

*The distributive law.* Any two stable matchings have a join and a meet, so the stable matchings form a lattice. Let $M_1$, $M_2$, $M_3$ be stable, and fix a proposer $p$. Write $x$, $y$, $z$ for $M_1(p)$, $M_2(p)$, $M_3(p)$, and write $u \vee v$ and $u \wedge v$ for the receiver that $p$ likes more and less among $u$ and $v$. By Part 1, the partner of $p$ in $M_1 \wedge (M_2 \vee M_3)$ is $x \wedge (y \vee z)$, and in $(M_1 \wedge M_2) \vee (M_1 \wedge M_3)$ it is $(x \wedge y) \vee (x \wedge z)$. The list of $p$ is a chain, so we may assume that $p$ likes $z$ at least as much as $y$. Then $y \vee z = z$, and the first partner is $x \wedge z$. Also $x \wedge y$ is liked at most as much as $x \wedge z$, so the second partner is $x \wedge z$ as well. The two matchings give each proposer the same partner, so they are equal. This is the law of @def:dml-distributive.
:::

The steps of the proof also show how the receivers see the order. If $M \le M'$, then $M \vee M' = M'$, and by Part 2 each receiver likes $M(r)$ at least as much as $M'(r)$. Conversely, let each receiver like $M(r)$ at least as much as $M'(r)$. By Part 2, $M \vee M'$ gives each receiver $M'(r)$, so $M \vee M' = M'$ and $M \le M'$. So the order of the receivers is the reverse of the order of the proposers. The lattice is finite and not empty, so it has a greatest element. In it each proposer gets the best receiver that it has in any stable matching. By @exr:match-gs-optimal, this is the matching that @alg:gale-shapley finds. In the same way the least element gives each receiver the best partner that it has in any stable matching.

::: example ex:brk-stable (Four proposers and four receivers)
Let the proposers be $A$, $B$, $C$, $D$ and the receivers $1$, $2$, $3$, $4$, with these lists, best first:
$$ \begin{array}{llll} A\colon 1, 3, 2, 4 & B\colon 3, 1, 2, 4 & C\colon 4, 2, 3, 1 & D\colon 2, 4, 3, 1 \\ 1\colon D, C, A, B & 2\colon A, C, B, D & 3\colon C, A, D, B & 4\colon B, C, D, A \end{array} $$
A program tests all $24$ perfect matchings and finds six stable matchings, the matchings $M_1, \dots, M_6$ of @fig:brk-stable. Two of them are easy to check by hand. In $M_6 = \{A1, B3, C4, D2\}$ each proposer has its first choice, so no proposer is in a blocking pair. In $M_1 = \{A2, B4, C3, D1\}$ each receiver has its first choice. Take $M_3 = \{A1, B4, C2, D3\}$ and $M_4 = \{A3, B2, C4, D1\}$. The better partners of $A$, $B$, $C$, $D$ are $1$, $2$, $4$, $3$, so $M_3 \vee M_4 = \{A1, B2, C4, D3\} = M_5$. The worse partners give $M_3 \wedge M_4 = \{A3, B4, C2, D1\} = M_2$. In $M_5$ the receiver $1$ has $A$, and between its partners $A$ in $M_3$ and $D$ in $M_4$ it likes $A$ less, as Part 2 says.

The matchings that cover exactly one matching are $M_2$, $M_3$, $M_4$ and $M_6$. In this poset of four elements, $M_2$ lies below $M_3$ and $M_4$, which are incomparable, and both lie below $M_6$. This poset has six down-sets: $\varnothing$, $\{M_2\}$, $\{M_2, M_3\}$, $\{M_2, M_4\}$, $\{M_2, M_3, M_4\}$ and all four. So the lattice of six stable matchings is $J$ of this poset, as @thm:brk-birkhoff says.
:::

::: figure fig:brk-stable {fig=d13-brk-stable width=0.65}
The six stable matchings of @ex:brk-stable in the order of the proposers, with the greatest element at the top. Each matching is written as its four pairs. The coloured matchings $M_2$, $M_3$, $M_4$ and $M_6$ are the join-irreducible elements.
:::

The method `Join` of `examples/D13/downsets` computes the join of two matchings. A matching is stored as the list `m`, where `m[p]` is the receiver of the proposer `p`. The entry `RankP[p][r]` is the place of `r` in the list of `p`, so a smaller value means a better receiver:

```go file=examples/D13/downsets/stable.go region=join
c := make([]int, pr.N)
for p := range pr.N {
    c[p] = a[p]
    if pr.RankP[p][b[p]] < pr.RankP[p][a[p]] {
        c[p] = b[p]
    }
}
```

The tests make $200$ problems with $5$ proposers and lists in random order. For each problem they find all stable matchings and compare them with a test of all $120$ perfect matchings. Then they check Parts 1 and 2, the least upper bound, the distributive law and the greatest element. They also check the example above.

## Maximum antichains

Let $P$ be a finite poset. In @sec:dlw-maximum, $\mathfrak{A}(P)$ is the set of the maximum antichains of $P$, with $A \preceq B$ when each element of $A$ is below or equal to some element of $B$. By @thm:dlw-maximum-antichains it is a lattice: the join of $A$ and $B$ is the set $\operatorname{Max}(A \cup B)$ of the maximal elements of $A \cup B$, and the meet is the set $\operatorname{Min}(A \cup B)$ of its minimal elements. Chapter 1 says that this lattice is distributive and leaves the proof to this chapter.

::: proposition prop:brk-maximum (Maximum antichains form a distributive lattice) {lean="none: Mathlib has no lattice of maximum antichains; planned for Math3/D13/Ch05Birkhoff.lean, which is not written yet"}
Let $P$ be a finite poset. Then $\mathfrak{A}(P)$ is a distributive lattice. If $P \ne \varnothing$, let $w = w(P)$ and let $C_1, \dots, C_w$ be a chain partition of $P$. Then each maximum antichain $A$ meets each $C_i$ in exactly one element $a_i$, and the map $A \mapsto (a_1, \dots, a_w)$ is an injective lattice homomorphism from $\mathfrak{A}(P)$ to the product $C_1 \times \dots \times C_w$ of chains.
:::

::: proof
If $P = \varnothing$, the only antichain is $\varnothing$, so $\mathfrak{A}(P)$ has one element, and a lattice with one element is distributive. Let $P \ne \varnothing$. A chain partition with $w$ chains exists by @thm:dlw-dilworth. An antichain meets a chain in at most one element. A maximum antichain $A$ has $w$ elements, and they lie in the $w$ chains $C_i$, at most one in each chain. So each $C_i$ contains exactly one element of $A$. Write $a_i(A)$ for this element. Then $A = \{a_1(A), \dots, a_w(A)\}$, so the map $\Phi(A) = (a_1(A), \dots, a_w(A))$ is injective.

*The order.* We show that $A \preceq B$ holds exactly when $a_i(A) \le a_i(B)$ for each $i$. If $a_i(A) \le a_i(B)$ for each $i$, then each element of $A$ is below or equal to an element of $B$. Conversely, let $A \preceq B$, fix $i$, and let $a = a_i(A)$ and $b = a_i(B)$. Both lie in the chain $C_i$, so they are comparable. Suppose that $b < a$. Since $A \preceq B$, there is $b' \in B$ with $a \le b'$. Then $b < b'$, and both lie in the antichain $B$, which is impossible. So $a \le b$.

*The join and the meet.* Let $U = A \vee B = \operatorname{Max}(A \cup B)$. Since $A \preceq U$ and $B \preceq U$, the step above gives $a_i(A) \le a_i(U)$ and $a_i(B) \le a_i(U)$. Also $a_i(U)$ lies in $U \subseteq A \cup B$ and in $C_i$, and the only elements of $A \cup B$ in $C_i$ are $a_i(A)$ and $a_i(B)$. So $a_i(U)$ is the larger of $a_i(A)$ and $a_i(B)$. In the same way, with $D = \operatorname{Min}(A \cup B) \subseteq A \cup B$, the element $a_i(D)$ is the smaller of the two. So $\Phi$ maps joins and meets to joins and meets in the product, where they act in each coordinate.

*The distributive law.* Let $A, B, E \in \mathfrak{A}(P)$ and fix $i$. Write $x$, $y$, $z$ for $a_i(A)$, $a_i(B)$, $a_i(E)$ in the chain $C_i$. As in the proof of @prop:brk-stable, $x \wedge (y \vee z) = (x \wedge y) \vee (x \wedge z)$ in a chain. So $\Phi(A \wedge (B \vee E))$ and $\Phi((A \wedge B) \vee (A \wedge E))$ agree in each coordinate. Since $\Phi$ is injective, $A \wedge (B \vee E) = (A \wedge B) \vee (A \wedge E)$.
:::

@exr:brk-antichains shows that each finite distributive lattice is $\mathfrak{A}(Q)$ for some poset $Q$.

In @ex:dlw-swap, $\mathfrak{A}(P)$ for the numbers $1$ to $10$ is a square with four elements. Its join-irreducible elements are the two middle antichains $A = \{5, 6, 7, 8, 9\}$ and $B = \{4, 6, 7, 9, 10\}$, and they are incomparable. So $\mathfrak{A}(P)$ is $J$ of an antichain with two elements. In @ex:dlw-three-three, $\mathfrak{A}(P)$ is the grid of two chains with three elements. Its join-irreducible elements are $\{a_2, b_1\} \prec \{a_3, b_1\}$ and $\{a_1, b_2\} \prec \{a_1, b_3\}$, two chains with two elements, and the grid is $J(2 + 2)$.

## Partitions in a box

In D2 Chapter 4, a partition $\lambda = (\lambda_1, \lambda_2, \dots)$ fits in the box $a \times b$ when it has at most $a$ parts and each part is at most $b$. Its diagram is the set of the cells $(i, j)$ with $1 \le j \le \lambda_i$, where $i$ is the row, counted from the top, and $j$ is the column. Let $L(a, b)$ be the set of these partitions, ordered by inclusion of their diagrams. So $\lambda \le \mu$ when $\lambda_i \le \mu_i$ for each $i$.

The cells of the box form the poset $[a] \times [b]$, with $(i, j) \le (i', j')$ when $i \le i'$ and $j \le j'$. We claim that the diagrams are exactly its down-sets. Let $\lambda$ fit in the box, let $(i, j)$ be a cell of its diagram, and let $i' \le i$ and $j' \le j$. Then $j' \le j \le \lambda_i \le \lambda_{i'}$, so $(i', j')$ is a cell of the diagram. Conversely, let $D$ be a down-set, and let $\lambda_i$ be the number of its cells in row $i$. Since $D$ is a down-set, row $i$ of $D$ is the set of the cells $(i, 1), \dots, (i, \lambda_i)$. Each cell $(i + 1, j)$ of $D$ gives the cell $(i, j)$ of $D$, so $\lambda_{i+1} \le \lambda_i$. So $D$ is the diagram of the partition $(\lambda_1, \dots, \lambda_a)$.

So $L(a, b)$ is isomorphic to $J([a] \times [b])$, and it is a distributive lattice by @sec:brk-down-sets. The join of two partitions takes the larger part in each row, and the meet the smaller part. The sections above give its main facts:

- by @thm:qan-partitions-in-box at $q = 1$, $L(a, b)$ has $\binom{a + b}{a}$ elements, and the number of elements of rank $k$ is the coefficient of $q^k$ in the Gaussian coefficient $\binom{a + b}{a}_q$;
- the rank of $\lambda$ is the number $\lvert \lambda \rvert$ of its cells, and the length of $L(a, b)$ is $ab$;
- by @prop:brk-principal, the join-irreducible elements are the diagrams $\mathord{\downarrow} (i, j)$, the rectangles with $i$ rows of $j$ cells;
- by @prop:brk-maximal-chains, the maximal chains correspond to the linear extensions of $[a] \times [b]$.

::: example ex:brk-box (The box with $2$ rows and $3$ columns)
The partitions in the box $2 \times 3$ are the ten pairs $(\lambda_1, \lambda_2)$ with $3 \ge \lambda_1 \ge \lambda_2 \ge 0$, in agreement with $\binom{5}{2} = 10$. @fig:brk-box shows them. The ranks $0$ to $6$ have $1, 1, 2, 2, 2, 1, 1$ elements. The six rectangles $(1)$, $(2)$, $(3)$, $(1, 1)$, $(2, 2)$ and $(3, 3)$ are the join-irreducible elements, and they form a poset isomorphic to $[2] \times [3]$. The lattice has $5$ maximal chains, since $[2] \times [3]$ has $5$ linear extensions.
:::

::: figure fig:brk-box {fig=d13-brk-box width=0.45}
The ten partitions in the box with $2$ rows and $3$ columns, each drawn as its diagram, in the order of inclusion. The empty partition is at the bottom. The six rectangles with a thick coloured frame are the join-irreducible elements.
:::

::: check chk:brk-three

1. In @ex:brk-stable, find a blocking pair of the matching $\{A1, B2, C3, D4\}$.
2. Find $\mathfrak{A}(P)$ for a chain $P$ with three elements and for an antichain $P$ with three elements.
3. Draw $L(1, 3)$, and find the poset $Q$ with $L(1, 3) \cong J(Q)$.
:::
