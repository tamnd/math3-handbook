---
title: Counting linear extensions
---

A list of all linear extensions can be long: the Boolean lattice $B_4$ has $1680384$ of them. This section counts them without a list. The count goes through the down-sets of the poset, one at a time, and it is fast when the poset has few down-sets. Then it finds $e$ for two ways to join posets, and for the product of a chain with two elements and a chain with $n$ elements.

A subset $D$ of a poset $P$ is a *down-set* when $x \le y$ and $y \in D$ imply $x \in D$. The empty set and $P$ are down-sets. A down-set is a poset with the order of $P$, so $e(D)$ makes sense. If $x$ is a maximal element of a down-set $D$, then $D \setminus \{x\}$ is again a down-set.

::: proposition prop:lnx-last (The last element) {lean="none: planned for Math3/D13/Ch02LinearExtensions.lean, which is not written yet"}
Let $P$ be a nonempty finite poset. Then
$$ e(P) = \sum_{x \text{ maximal in } P} e(P \setminus \{x\}) . $$ {#eq:lnx-last}
Each prefix $x_1, \dots, x_k$ of a linear extension of $P$ is a linear extension of the down-set $\{x_1, \dots, x_k\}$.
:::

::: proof
Let $x_1, \dots, x_n$ be a linear extension of $P$. No element $y$ has $x_n < y$, since $y$ would come after $x_n$. So the last element $x_n$ is maximal, and $x_1, \dots, x_{n-1}$ is a linear extension of $P \setminus \{x_n\}$. Conversely, let $x$ be maximal and let $L$ be a linear extension of $P \setminus \{x\}$. Then $L$ followed by $x$ is a linear extension of $P$, since no element is above $x$. These two maps are inverse to each other, and they sort the linear extensions of $P$ by their last element. This proves @eq:lnx-last.

For the prefix, let $y = x_j$ with $j \le k$, and let $z < y$. Then $z$ comes before $y$, so $z = x_i$ with $i < j \le k$. So the prefix is a down-set, and its list is a linear extension of it.
:::

Apply @eq:lnx-last to $P$, then to each $P \setminus \{x\}$, and so on. Each set that appears is a down-set of $P$. Each down-set appears in many places, but its value needs to be computed only once. So we keep a table with one entry for each down-set.

::: algorithm alg:lnx-count (Linear extensions by a table over the down-sets)
Input: a finite poset $P$, as the relation $x < y$. Output: $e(P)$.

1. Put $e(\varnothing) = 1$ in the table.
2. For a down-set $D$ that is not in the table, compute $e(D) = \sum e(D \setminus \{x\})$ over the maximal elements $x$ of $D$. Get each term from the table, or by step 2 if it is not yet there. Store $e(D)$.
3. Return $e(P)$.
:::

The algorithm is correct by @prop:lnx-last. It stores at most one entry for each down-set, and each entry needs at most $n$ terms. So the algorithm does at most $n$ additions and table look-ups for each down-set, and the number of down-sets is at most $2^n$. The function `Count` of `examples/D13/linext` keeps a set as a word of bits, and the table is a map from these words to numbers. The step for one down-set $d$ is this:

```go file=examples/D13/linext/linext.go region=count
sum := new(big.Int)
for rest := d; rest != 0; rest &= rest - 1 {
    x := bits.TrailingZeros64(rest)
    if p.Above[x]&d == 0 { // x is maximal in d
        sum.Add(sum, e(d&^(1<<uint(x))))
    }
}
table[d] = sum
return sum
```

Here `p.Above[x]` is the set of the elements above $x$. So $x$ is maximal in $d$ when this set does not meet $d$.

::: example ex:lnx-grid-table (A table for a grid)
Let $P$ have the elements $a_1 < a_2 < a_3$ and $b_1 < b_2 < b_3$, with $a_i < b_j$ when $i \le j$. A down-set contains some first elements $a_1, \dots, a_i$ and some first elements $b_1, \dots, b_j$. It must have $j \le i$, since $b_j$ is above $a_j$. So $P$ has ten down-sets, one for each pair $(i, j)$ with $0 \le j \le i \le 3$. @fig:lnx-table shows them with their values. For example, the down-set $(3, 1)$ has the maximal elements $a_3$ and $b_1$, so its value is the sum of the values at $(2, 1)$ and $(3, 0)$, which is $2 + 1 = 3$. The top value is $e(P) = 5$.
:::

::: figure fig:lnx-table {fig=d13-lnx-table width=0.45}
The ten down-sets of the grid of @ex:lnx-grid-table, from the empty set at the bottom to $P$ at the top. A line in one color adds the next element $a_i$, and a line in the other color adds the next element $b_j$. The number in each circle is $e$ of that down-set. It is the sum of the numbers of the circles directly below it.
:::

::: example ex:lnx-boolean-three (The subsets of a set with three elements)
Let $P = B_3$ be the subsets of $\{1, 2, 3\}$, ordered by inclusion. It has eight elements and twenty down-sets. Each linear extension starts with $\varnothing$ and ends with $\{1, 2, 3\}$. We write $12$ for $\{1, 2\}$, and so on. The table gives these values, sorted by the number of elements of the down-set:

- $\{\varnothing\}$ and $\{\varnothing, i\}$: the value $1$;
- $\{\varnothing, i, j\}$: the value $2$, for each of the three choices of $i, j$;
- $\{\varnothing, 1, 2, 3\}$: the value $3! = 6$, and $\{\varnothing, i, j, ij\}$: the value $2$;
- $\{\varnothing, 1, 2, 3, ij\}$: the value $6 + 2 = 8$, since its maximal elements are $ij$ and the third singleton;
- $\{\varnothing, 1, 2, 3, ij, ik\}$: the value $8 + 8 = 16$;
- $\{\varnothing, 1, 2, 3, 12, 13, 23\}$: the value $3 \cdot 16 = 48$, and $B_3$ itself: the value $48$.

So $e(B_3) = 48$. The program gives $e(B_1) = 1$, $e(B_2) = 2$, $e(B_3) = 48$ and $e(B_4) = 1680384$.
:::

For two ways of joining posets, the number of linear extensions is a product. Their names are in the next definition.

::: definition def:lnx-ordinal-sum (Disjoint union and ordinal sum) {lean="none: planned for Math3/D13/Ch02LinearExtensions.lean, which is not written yet"}
Let $P$ and $Q$ be posets on disjoint sets. The *disjoint union* $P + Q$ is the poset on $P \cup Q$ in which $x \le y$ when $x \le y$ in $P$ or $x \le y$ in $Q$. The **ordinal sum** $P \oplus Q$ is the poset on $P \cup Q$ with the same relations and, in addition, $x < y$ for each $x \in P$ and each $y \in Q$.
:::

In $P + Q$, no element of $P$ is comparable to an element of $Q$. In $P \oplus Q$, all of $P$ lies below all of $Q$. As a poset, $1$ stands for one element and $2$ for a chain with two elements. So the poset of @fig:lnx-judge is $2 + 1$, and a chain with three elements is $1 \oplus 1 \oplus 1$. Both operations are associative.

::: proposition prop:lnx-sums (Sums of posets) {lean="none: planned for Math3/D13/Ch02LinearExtensions.lean, which is not written yet"}
Let $P$ and $Q$ be finite posets with $k$ and $m$ elements. Then
$$ e(P + Q) = \binom{k + m}{k} e(P) \, e(Q) \qquad \text{and} \qquad e(P \oplus Q) = e(P) \, e(Q) . $$
Each linear extension of $P \oplus Q$ is a linear extension of $P$ followed by a linear extension of $Q$.
:::

::: proof
Let $L$ be a linear extension of $P + Q$. It gives three things. The first is the set $S$ of the $k$ positions of the elements of $P$. The others are the list $L_P$ of the elements of $P$ in the order of $L$, and the list $L_Q$ of the elements of $Q$. The list $L_P$ is a linear extension of $P$, and $L_Q$ is one of $Q$. Conversely, take a set $S$ of $k$ positions among $1, \dots, k + m$, a linear extension $L_P$ of $P$ and one $L_Q$ of $Q$. Put $L_P$ into the positions of $S$, in order, and $L_Q$ into the other positions. This list is a linear extension of $P + Q$, since each relation of $P + Q$ is a relation of $P$ or of $Q$. The two maps are inverse to each other, and there are $\binom{k + m}{k}$ sets $S$.

In $P \oplus Q$, each element of $P$ is below each element of $Q$. So a linear extension puts all of $P$ before all of $Q$, and $S = \{1, \dots, k\}$ is the only possible set. The rest of the argument is the same.
:::

For example, $e(2 + 1) = \binom{3}{2} \cdot 1 \cdot 1 = 3$, and $e(2 + 2) = \binom{4}{2} = 6$, as in @ex:lnx-two-plus-two. An antichain with $n$ elements is $1 + 1 + \dots + 1$, and the rule gives $n!$ again. The ordinal sum $(2 + 1) \oplus 1 \oplus (2 + 1)$ has $3 \cdot 1 \cdot 3 = 9$ linear extensions.

The grid of @ex:lnx-grid-table had $5$ linear extensions. This is the Catalan number $C_3$, and the same holds for each length.

::: proposition prop:lnx-catalan (The grid with two rows) {lean="none: planned for Math3/D13/Ch02LinearExtensions.lean, which is not written yet"}
Let $n \ge 1$, and let $P_n$ be the poset on $a_1, \dots, a_n, b_1, \dots, b_n$ with $a_1 < \dots < a_n$, $b_1 < \dots < b_n$ and $a_i < b_j$ for $i \le j$. Then $e(P_n)$ is the Catalan number $C_n = \frac{1}{n + 1} \binom{2n}{n}$.
:::

::: proof
As in @ex:lnx-grid-table, the down-sets of $P_n$ are the sets $D_{i, j} = \{a_1, \dots, a_i, b_1, \dots, b_j\}$ with $0 \le j \le i \le n$. Let $L$ be a linear extension. By @prop:lnx-last, its prefix of length $t$ is a down-set $D_{i, j}$ with $i + j = t$. From one prefix to the next, one element is added: $a_{i+1}$ moves the point $(i, j)$ to $(i + 1, j)$, and $b_{j+1}$ moves it to $(i, j + 1)$. So $L$ gives a lattice path from $(0, 0)$ to $(n, n)$ with steps to the right and up, whose points all have $j \le i$.

Conversely, such a path gives a list of the elements: a step to the right from $(i, j)$ adds $a_{i+1}$, and a step up adds $b_{j+1}$. Each point $(i, j)$ of the path has $j \le i$, so $b_j$ comes after $a_j$, and the two chains are listed in their order. So the list is a linear extension, and the two maps are inverse to each other.

By @cor:bin-paths-below in D1, with $m = n$, the number of these paths is $\binom{2n}{n} - \binom{2n}{n - 1} = \frac{1}{n + 1} \binom{2n}{n}$. This is $C_n$ by @thm:catalan-formula.
:::

The program confirms $e(P_n) = 1, 2, 5, 14, 42, 132, 429$ for $n = 1, \dots, 7$. The poset $P_n$ is the product of a chain with two elements and a chain with $n$ elements.

::: check chk:lnx-counting

1. Let $P$ have the elements $a, b, c, d$ and the relations $a < c$, $b < c$ and $b < d$ only. List its eight down-sets and fill the table of @alg:lnx-count. What is $e(P)$?
2. Compute $e((2 + 1) \oplus (2 + 1))$ and $e((2 + 1) + (2 + 1))$.
3. Is the set of the first $k$ elements of a list of all elements a down-set, when the list is not a linear extension? Give an example.
:::
