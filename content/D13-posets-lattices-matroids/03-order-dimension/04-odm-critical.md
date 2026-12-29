---
title: Critical pairs
---

A realizer must reverse each incomparable pair in some extension. This section shows that a few of these pairs, the critical pairs, are sufficient to check. It also gives a test for a set of pairs that one extension can reverse.

Let $L$ be a linear extension of $P$ and let $x \parallel y$. We say that $L$ *reverses* the ordered pair $(x, y)$ when $y <_L x$. By @sec:odm-realizers, a family of linear extensions is a realizer exactly when each ordered pair $(x, y)$ with $x \parallel y$ is reversed by one of them. A set $S$ of such pairs is *reversible* when one linear extension reverses all pairs in $S$.

::: definition def:odm-critical (Critical pair) {lean="none: planned for Math3/D13/Ch03Dimension.lean, which is not written yet"}
Let $P$ be a finite poset. An ordered pair $(a, b)$ of elements with $a \parallel b$ is a **critical pair** when two conditions hold. Each element strictly below $a$ is strictly below $b$, and each element strictly above $b$ is strictly above $a$.
:::

The order of the two elements matters. A critical pair $(a, b)$ is close to a relation $a < b$: adding $a < b$ to $P$ would create no new relation through a third element.

::: example ex:odm-critical-s3 (The critical pairs of $S_3$)
In $S_3$, each pair $(a_i, b_i)$ is critical, since no element is below $a_i$ and no element is above $b_i$. No other pair is critical. For $i \ne j$, the element $b_i$ is above $a_j$ but not above $a_i$, so $(a_i, a_j)$ is not critical. The element $a_j$ is below $b_i$ but not below $b_j$, so $(b_i, b_j)$ is not critical. And $a_j$ is below $b_i$ but not below $a_i$, so $(b_i, a_i)$ is not critical. The proof of @prop:odm-standard showed that no extension reverses two of the pairs $(a_i, b_i)$. So these three pairs need three extensions.
:::

The obstacle in this example has a general form. For $i \ne j$, the pairs $(a_i, b_i)$ and $(a_j, b_j)$ satisfy $a_i \le b_j$ and $a_j \le b_i$.

::: definition def:odm-alternating (Alternating cycle) {lean="none: planned for Math3/D13/Ch03Dimension.lean, which is not written yet"}
An **alternating cycle** of $P$ is a sequence $(a_1, b_1), \dots, (a_k, b_k)$ of ordered pairs, with $k \ge 1$ and $a_i \parallel b_i$ for each $i$, such that $a_i \le b_{i+1}$ for $i = 1, \dots, k - 1$ and $a_k \le b_1$.
:::

We read the indices modulo $k$, so that $b_{k+1} = b_1$. The pairs need not be different. A cycle with $k = 1$ would have $a_1 \le b_1$, against $a_1 \parallel b_1$, so $k \ge 2$. @fig:odm-cycle shows an alternating cycle of $S_3$ with three pairs.

::: figure fig:odm-cycle {fig=d13-odm-cycle width=0.55}
The alternating cycle $(a_1, b_1), (a_2, b_2), (a_3, b_3)$ of $S_3$. The thick colored lines are the relations $a_1 < b_2$, $a_2 < b_3$ and $a_3 < b_1$, and the grey lines are the other relations of $S_3$. A dashed arrow from $b_i$ down to $a_i$ marks the wish to put $b_i$ before $a_i$. Together they form a closed path.
:::

::: lemma lem:odm-alternating (Reversible sets) {lean="none: planned for Math3/D13/Ch03Dimension.lean, which is not written yet"}
Let $S$ be a set of ordered pairs $(a, b)$ of elements of a finite poset $P$ with $a \parallel b$. Then $S$ is reversible if and only if no alternating cycle consists of pairs in $S$.
:::

::: proof
Let $L$ reverse each pair of $S$, and suppose that $(a_1, b_1), \dots, (a_k, b_k)$ is an alternating cycle of pairs in $S$. Then $b_i <_L a_i$, and $a_i \le b_{i+1}$ gives $a_i = b_{i+1}$ or $a_i <_L b_{i+1}$. Along the cycle,
$$ b_1 <_L a_1 \le_L b_2 <_L a_2 \le_L \dots \le_L b_k <_L a_k \le_L b_1 , $$
so $b_1 <_L b_1$, which is impossible.

Now let no alternating cycle consist of pairs in $S$. Form a directed graph on $P$, with an arc $x \to y$ for each relation $x < y$, and an arc $b \to a$ for each pair $(a, b) \in S$. Suppose that this graph has a directed cycle. No cycle uses only arcs of the first kind, since a cycle of them would give $x < x$. So the cycle has an arc of the second kind, and we start it with one, $b_1 \to a_1$. Each maximal run of arcs of the first kind joins its first element to its last one by a chain of relations, so it gives one relation by transitivity. So the cycle has the form
$$ b_1 \to a_1 \le b_2 \to a_2 \le \dots \le b_k \to a_k \le b_1 , $$
where each $b_i \to a_i$ comes from a pair $(a_i, b_i) \in S$, and $a_i \le b_{i+1}$ allows $a_i = b_{i+1}$ when two arcs of the second kind meet. This is an alternating cycle of pairs in $S$, against the assumption. So the graph has no directed cycle. By @thm:dig-topological-order, it has a topological order, a list of the elements in which each arc goes forward. This list is a linear extension of $P$ that reverses each pair of $S$.
:::

So the pairs of $S_3$ in @fig:odm-cycle are not reversible, and neither are two of them. Now we show that only critical pairs matter.

::: proposition prop:odm-coloring (Dimension by critical pairs) {lean="none: planned for Math3/D13/Ch03Dimension.lean, which is not written yet"}
Let $P$ be a nonempty finite poset. Then $\dim P$ is the least $t \ge 1$ such that the critical pairs of $P$ split into $t$ parts, some possibly empty, with no alternating cycle in any part.
:::

::: proof
Let $L_1, \dots, L_t$ be a realizer with $t = \dim P$. Put each critical pair into the part of the first $L_i$ that reverses it. Each part is reversible, so by @lem:odm-alternating it contains no alternating cycle. So the least number of parts is at most $\dim P$.

Conversely, let the critical pairs split into parts $S_1, \dots, S_t$ with no alternating cycle. By @lem:odm-alternating, some linear extension $L_i$ reverses all pairs in $S_i$. We show that $L_1, \dots, L_t$ is a realizer. Let $x \parallel y$. The set of the elements $z \le x$ with $z \parallel y$ contains $x$. Let $a$ be a minimal element of this set. The set of the elements $z \ge y$ with $z \parallel a$ contains $y$. Let $b$ be a maximal element of this set. Then $a \parallel b$.

We show that $(a, b)$ is critical. Let $z < a$. Then $z \le x$, and $z \parallel y$ would contradict the choice of $a$. If $y \le z$, then $y < a$, against $a \parallel y$. So $z < y$, and $z < b$ follows from $y \le b$. Now let $z > b$. Then $z > y$, and $z \parallel a$ would contradict the choice of $b$. If $z \le a$, then $b < a$, against $a \parallel b$. So $z > a$.

So $(a, b)$ lies in some part $S_i$, and $L_i$ puts $b$ before $a$. Since $y \le b$ and $a \le x$, the extension $L_i$ puts $y$ before $x$, so it reverses $(x, y)$. Hence $\dim P \le t$.
:::

For a chain, the set of critical pairs is empty, and one empty part gives $t = 1$. For $S_n$, @ex:odm-critical-s3 and @prop:odm-standard show that the $n$ critical pairs need $n$ parts. The program of this chapter computes the dimension in this way: it lists the critical pairs and searches for a split into $t = 1, 2, \dots$ parts, with the test of @lem:odm-alternating.

::: check chk:odm-critical

1. Find the critical pairs of $2 + 1$, with $a < b$ and $c$ apart. Is the set of these pairs reversible?
2. Show that a chain has no critical pair, and that in an antichain with at least two elements each ordered pair of different elements is critical.
3. In $S_3$, start the proof of @prop:odm-coloring with $x = a_1$ and $y = a_2$. Which critical pair $(a, b)$ does it give?
:::
