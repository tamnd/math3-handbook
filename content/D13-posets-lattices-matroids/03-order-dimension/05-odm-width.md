---
title: Dimension and width
---

A chain needs one linear extension. This section shows that a poset that splits into $w$ chains needs at most $w$. The tool is one linear extension for each chain, which puts the elements of the chain as high as the order allows.

::: lemma lem:odm-chain-up (A chain pushed up) {lean="none: planned for Math3/D13/Ch03Dimension.lean, which is not written yet"}
Let $C$ be a chain of a finite poset $P$. Then some linear extension $L$ of $P$ puts $y$ before $c$ for each $c \in C$ and each $y \in P$ with $y \parallel c$.
:::

::: proof
Let $S$ be the set of the pairs $(c, y)$ with $c \in C$ and $y \parallel c$. An extension that reverses each pair of $S$ is what we want. By @lem:odm-alternating, it is sufficient to show that no alternating cycle consists of pairs in $S$.

Suppose that $(c_1, y_1), \dots, (c_k, y_k)$ is such a cycle, so that $c_i \le y_{i+1}$ for each $i$, with $y_{k+1} = y_1$. The elements $c_1, \dots, c_k$ lie in the chain $C$, so one of them, say $c_j$, is the largest. Then
$$ c_{j+1} \le c_j \le y_{j+1} , $$
where $c_{k+1} = c_1$. So $c_{j+1} \le y_{j+1}$, which contradicts $c_{j+1} \parallel y_{j+1}$.
:::

The proof uses only that the first elements of the pairs are comparable to each other. @fig:odm-chain-up shows such an extension for a chain with three elements.

::: figure fig:odm-chain-up {fig=d13-odm-chain-up width=0.7}
Left: a poset with six elements and the chain $C = \{c_1, c_2, c_3\}$, in color. Right: the linear extension $L = x \, z \, c_1 \, y \, c_2 \, c_3$, read from the bottom up. Each $c_i$ comes after each element that is incomparable to $c_i$: $x$ and $z$ come before $c_1$, the elements $x, y, z$ come before $c_2$, and $y$ and $z$ come before $c_3$.
:::

Now recall the width $w(P)$, the largest number of elements of an antichain (@def:dlw-width), and Dilworth's theorem: a finite poset of width $w$ is the union of $w$ chains (@thm:dlw-dilworth).

::: proposition prop:odm-width (The dimension is at most the width) {lean="none: planned for Math3/D13/Ch03Dimension.lean, which is not written yet"}
Let $P$ be a nonempty finite poset. Then $\dim P \le w(P)$.
:::

::: proof
Let $w = w(P)$. By @thm:dlw-dilworth, $P$ is the union of chains $C_1, \dots, C_w$. For each $i$, let $L_i$ be a linear extension given by @lem:odm-chain-up for the chain $C_i$. Let $x \parallel y$. The element $x$ lies in some chain $C_i$, and then $L_i$ puts $y$ before $x$. So $L_1, \dots, L_w$ is a realizer, and $\dim P \le w$.
:::

The bound is exact for the standard examples. In $S_n$ the elements $a_1, \dots, a_n$ form an antichain, and $S_n$ is the union of the $n$ chains $\{a_i, b_{i+1}\}$, with $b_{n+1} = b_1$. So $w(S_n) = n = \dim S_n$. The bound can also be far from the truth: an antichain with $n \ge 2$ elements has width $n$ and dimension $2$. A poset of width $2$ that is not a chain has dimension exactly $2$.

::: check chk:odm-width

1. For the chain $C = \{a, b\}$ of $2 + 1$, with $a < b$ and $c$ apart, find the linear extension of @lem:odm-chain-up.
2. Let $P$ have the elements $1, \dots, 6$, ordered by divisibility. Find its width and a partition into that many chains. What bound does @prop:odm-width give?
3. In the proof of @lem:odm-chain-up, why is the largest element $c_j$ needed, and not any element of the cycle?
:::
