---
title: The standard examples
---

The poset with three crossed pairs from @sec:odm-opening is the first of a family. Each member needs as many linear extensions as it has pairs. This gives posets of each dimension, and it gives the dimension of the subsets of a set.

::: definition def:odm-standard-example (Standard example) {lean="none: planned for Math3/D13/Ch03Dimension.lean, which is not written yet"}
Let $n \ge 2$. The **standard example** $S_n$ is the poset with the $2n$ elements $a_1, \dots, a_n, b_1, \dots, b_n$, in which $a_i < b_j$ exactly when $i \ne j$, and there are no other strict relations.
:::

No element of $S_n$ is both above and below other elements, so the relation is transitive, and $S_n$ is a poset. The elements $a_1, \dots, a_n$ form an antichain, and so do $b_1, \dots, b_n$. For each $i$, we have $a_i \parallel b_i$. The poset $S_2$ has $a_1 < b_2$ and $a_2 < b_1$ only, so it is $2 + 2$. @fig:odm-standard draws $S_3$ and $S_4$.

::: figure fig:odm-standard {fig=d13-odm-standard width=0.85}
The standard examples $S_3$ (left) and $S_4$ (right). The elements $a_i$ are in the lower row and the elements $b_i$ in the upper row, with $b_i$ above $a_i$. A line joins $a_i$ and $b_j$ for each $i \ne j$, and no line joins $a_i$ and $b_i$.
:::

::: proposition prop:odm-standard (The standard example has dimension $n$) {lean="none: planned for Math3/D13/Ch03Dimension.lean, which is not written yet"}
For each $n \ge 2$, $\dim S_n = n$.
:::

::: proof
*At least $n$.* A realizer must put $b_i$ before $a_i$ in some extension, for each $i$, since $a_i \parallel b_i$. We show that one linear extension $L$ cannot do this for two indices $i \ne j$. If $b_i <_L a_i$ and $b_j <_L a_j$, then the relations $a_i < b_j$ and $a_j < b_i$ give
$$ b_i <_L a_i <_L b_j <_L a_j <_L b_i , $$
which is impossible. So each extension serves at most one index, and a realizer has at least $n$ extensions.

*At most $n$.* For each $i$, let $L_i$ be the following list. First come the elements $a_j$ with $j \ne i$ in increasing order of $j$, then $b_i$, then $a_i$. Last come the elements $b_j$ with $j \ne i$ in increasing order of $j$. In $L_i$ the element $a_i$ comes before each $b_j$ with $j \ne i$, and each other $a_j$ comes before all the elements $b_k$. So $L_i$ is a linear extension. We check the incomparable pairs. The pair $a_i, b_i$ is in the order $b_i, a_i$ in $L_i$, and in the order $a_i, b_i$ in $L_j$ for $j \ne i$. Let $i < j$. Then $L_i$ puts $a_j$ before $a_i$ and $b_i$ before $b_j$, while $L_j$ puts $a_i$ before $a_j$ and $b_j$ before $b_i$. So each incomparable pair appears in both orders, and $L_1, \dots, L_n$ is a realizer.
:::

::: example ex:odm-s3 (A realizer of $S_3$)
For $n = 3$ the proof gives the three linear extensions
$$ \begin{aligned} L_1 &= a_2 \, a_3 \, b_1 \, a_1 \, b_2 \, b_3, \\ L_2 &= a_1 \, a_3 \, b_2 \, a_2 \, b_1 \, b_3, \\ L_3 &= a_1 \, a_2 \, b_3 \, a_3 \, b_1 \, b_2 . \end{aligned} $$
Each $L_i$ puts $b_i$ before $a_i$ and no other $b_j$ before $a_j$. By the first half of the proof, no two of the three reversals fit in one extension. So two rankings never give $S_3$, as @sec:odm-opening claimed.
:::

The standard examples sit inside the subsets of a set. Let $B_n$ be the set of the subsets of $\{1, \dots, n\}$, ordered by inclusion.

::: corollary cor:odm-cube (The subsets of an $n$-set) {lean="none: planned for Math3/D13/Ch03Dimension.lean, which is not written yet"}
For each $n \ge 1$, $\dim B_n = n$.
:::

::: proof
Send a set $X$ to the tuple $(u_1, \dots, u_n)$ with $u_i = 1$ when $i \in X$ and $u_i = 0$ otherwise. This map is an order embedding of $B_n$ into the product of $n$ chains $0 < 1$. Indeed, $X \subseteq Y$ exactly when $u_i \le v_i$ for each $i$. So $\dim B_n \le n$ by @prop:odm-embedding.

For the lower bound, $B_1$ is a chain with two elements, so its dimension is $1$. The poset $B_2$ is not a chain, since $\{1\} \parallel \{2\}$, so its dimension is at least $2$. Let $n \ge 3$, and put $a_i = \{i\}$ and $b_i = \{1, \dots, n\} \setminus \{i\}$. These $2n$ sets are different, since a set $a_i$ has one element and a set $b_j$ has $n - 1 \ge 2$ elements. We have $a_i \subseteq b_j$ exactly when $i \ne j$, and $b_j \not\subseteq a_i$ by the sizes. Two different one-element sets are incomparable, and so are two different sets with $n - 1$ elements. So these sets form a copy of $S_n$ in $B_n$. Since a subset has at most the dimension of the whole poset (@sec:odm-realizers), $\dim B_n \ge \dim S_n = n$.
:::

The case $n = 0$ is different: $B_0$ has one element and dimension $1$.

The embedding of $B_n$ into a product of $n$ chains suggests a rule for products. For posets $P$ and $Q$, the product $P \times Q$ has the pairs $(p, q)$, with $(p, q) \le (p', q')$ when $p \le p'$ and $q \le q'$.

::: proposition prop:odm-product (Dimension of a product) {lean="none: planned for Math3/D13/Ch03Dimension.lean, which is not written yet"}
For finite posets $P$ and $Q$, $\dim (P \times Q) \le \dim P + \dim Q$.
:::

::: proof
If $P$ or $Q$ is empty, then $P \times Q$ is empty, and its dimension is $0$. Otherwise let $s = \dim P$ and $t = \dim Q$. By @prop:odm-embedding there are order embeddings $f$ of $P$ into a product of $s$ chains and $g$ of $Q$ into a product of $t$ chains. The map $(p, q) \mapsto (f(p), g(q))$ goes into a product of $s + t$ chains. It is an order embedding, since $(f(p), g(q)) \le (f(p'), g(q'))$ holds exactly when $f(p) \le f(p')$ and $g(q) \le g(q')$, that is, when $p \le p'$ and $q \le q'$. By @prop:odm-embedding again, $\dim (P \times Q) \le s + t$.
:::

The inequality can be strict. Let $P$ and $Q$ be antichains with two elements. Then $P \times Q$ is an antichain with four elements, of dimension $2$, while $\dim P + \dim Q = 4$. For the subsets, $B_m \times B_n$ is a copy of $B_{m + n}$, and equality holds. How far below the sum the dimension of a product can be is a research question, and @sec:odm-interval mentions a recent claim on it.

::: check chk:odm-standard

1. Show that $L_1$ of @ex:odm-s3 is a linear extension of $S_3$.
2. Let $C_m$ and $C_k$ be chains with $m$ and $k$ elements, with $m, k \ge 1$. What is the dimension of $C_m \times C_k$?
3. The set of the elements $a_1, a_2, a_3$ of $S_3$ is an antichain. Which elements of $S_4$ form a copy of $S_3$?
:::
