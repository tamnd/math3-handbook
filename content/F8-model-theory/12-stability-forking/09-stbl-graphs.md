---
title: Finite graphs without long staircases
---

The proofs of this chapter used infinite models. The tree of Section 12.3 also works in one finite graph, and there it gives numbers. This section shows that a graph without long staircases is close to a table of blocks, full or empty.

Let $G = (V, E)$ be a finite graph. We write $N(v)$ for the set of the neighbors of $v$. A *staircase* and a *tree* of $G$ are a staircase and a tree for the formula $E(x, y)$, as in Sections 12.1 and 12.3.

::: definition def:stbl-good-set (Good sets)
Let $0 < \varepsilon < \frac{1}{2}$. A nonempty set $A \subseteq V$ is *$\varepsilon$-good* if for each vertex $v \in V$
$$ \lvert A \cap N(v) \rvert < \varepsilon \lvert A \rvert \quad \text{or} \quad \lvert A \setminus N(v) \rvert < \varepsilon \lvert A \rvert . $$
:::

So each vertex of the graph treats almost all members of $A$ in the same way. A set with one vertex is $\varepsilon$-good, since one of the two numbers is $0$.

::: example ex:stbl-four-classes (Four classes and a staircase)
Take four disjoint classes of $10$ vertices each, and join two different vertices if they lie in the same class. Let $C$ be a class. A vertex outside $C$ has no neighbor in $C$. A vertex $v \in C$ is joined to all vertices of $C$ except $v$. So $C$ is $\varepsilon$-good if and only if $\varepsilon > \frac{1}{10}$. For the set $V$ of all $40$ vertices each $v$ has $9$ neighbors, so $V$ is $\varepsilon$-good if and only if $\varepsilon > \frac{9}{40}$.

Now take the half graph: vertices $a_1, \dots, a_n$ and $b_1, \dots, b_n$, with an edge from $a_i$ to $b_j$ if $i < j$. Let $A$ be a set of $s \geq 2$ of the vertices $a_i$, and let $k$ be the integer part of $\frac{s}{2}$. Some $b_j$ is joined to exactly the first $k$ members of $A$. Since $k \geq \frac{s}{3}$, the set $A$ is not $\varepsilon$-good for any $\varepsilon \leq \frac{1}{3}$. So a partition of the $a_i$ into $\varepsilon$-good sets has $n$ parts. @fig:stbl-good shows both tables.
:::

::: figure fig:stbl-good {fig=f8-stbl-good width=0.85}
On the left the table of the graph with four classes of $10$ vertices. A dark cell is an edge. Each block is full, except for its diagonal, or empty. On the right the part of the table of a half graph with the rows $a_i$ and the columns $b_j$, for $n = 40$. The parts of this table with $a_i$ and $a_j$, or $b_i$ and $b_j$, are empty and not shown.
:::

::: lemma lem:stbl-good-subset (Good subsets)
Let $h \geq 1$, and let $G$ have no tree of height $h$. Then each nonempty $A \subseteq V$ has an $\varepsilon$-good subset with at least $\varepsilon^{h - 1} \lvert A \rvert$ elements.
:::

::: proof
Suppose that there is no such subset. We build a tree. Let $A_\emptyset = A$. Let $s$ be a binary string of length $i < h$, and suppose that $A_s \subseteq A$ has at least $\varepsilon^i \lvert A \rvert$ elements. Since $\varepsilon^i \geq \varepsilon^{h-1}$, the set $A_s$ is not $\varepsilon$-good. So there is a vertex $b_s$ such that both sets
$$ A_{s0} = A_s \cap N(b_s) \quad \text{and} \quad A_{s1} = A_s \setminus N(b_s) $$
have at least $\varepsilon \lvert A_s \rvert \geq \varepsilon^{i+1} \lvert A \rvert$ elements. In the end each $A_t$ with $t$ of length $h$ is not empty. A vertex in $A_t$ answers the questions $b_s$ along the path $t$ as the tree asks. So $G$ has a tree of height $h$, a contradiction.
:::

::: proposition prop:stbl-good-partition (Partition into good sets)
Let $h \geq 1$, let $G$ have no tree of height $h$, and let $0 < \varepsilon < \frac{1}{2}$ and $0 < \delta < 1$.

1. There are disjoint $\varepsilon$-good sets $A_1, \dots, A_m$ with $m \leq \delta^{-1} \varepsilon^{1 - h}$ such that fewer than $\delta \lvert V \rvert$ vertices lie in none of them, if $V$ is not empty.
2. Let $A$ and $B$ be disjoint $\varepsilon$-good sets, and let $d$ be the number of the edges between $A$ and $B$, divided by $\lvert A \rvert \cdot \lvert B \rvert$. Then $d \leq 3 \varepsilon$ or $d \geq 1 - 3 \varepsilon$.
:::

::: proof
1. Let $R$ be the set of the vertices that are not yet used. While $\lvert R \rvert \geq \delta \lvert V \rvert$, choose an $\varepsilon$-good subset of $R$ with at least $\varepsilon^{h-1} \lvert R \rvert \geq \varepsilon^{h-1} \delta \lvert V \rvert$ elements and remove it from $R$. The sets are disjoint, so this happens at most $\delta^{-1} \varepsilon^{1-h}$ times.

2. Let $A_1$ be the set of the $a \in A$ with $\lvert B \setminus N(a) \rvert < \varepsilon \lvert B \rvert$, and $A_0 = A \setminus A_1$. Since $B$ is $\varepsilon$-good, each $a \in A_0$ has fewer than $\varepsilon \lvert B \rvert$ neighbors in $B$. Define $B_1$ and $B_0$ in the same way. Let $\alpha = \lvert A_1 \rvert / \lvert A \rvert$ and $\beta = \lvert B_1 \rvert / \lvert B \rvert$.

Consider the pairs in $A_1 \times B_0$. At most $\varepsilon \lvert A_1 \rvert \lvert B \rvert$ of them are not edges, by the choice of $A_1$. At most $\varepsilon \lvert A \rvert \lvert B_0 \rvert$ of them are edges, by the choice of $B_0$. So
$$ \alpha (1 - \beta) \leq \varepsilon \alpha + \varepsilon (1 - \beta), \qquad (1 - \alpha) \beta \leq \varepsilon (1 - \alpha) + \varepsilon \beta , $$
where the second inequality comes from $A_0 \times B_1$. The sum of the right sides is $2 \varepsilon$. The sum of the left sides is an average of $\alpha$ and $1 - \alpha$ with the weights $1 - \beta$ and $\beta$. So $\alpha \leq 2 \varepsilon$ or $1 - \alpha \leq 2 \varepsilon$.

In the first case $d \leq \alpha + (1 - \alpha) \varepsilon \leq 3 \varepsilon$. In the second case $d \geq \alpha (1 - \varepsilon) \geq (1 - 2 \varepsilon)(1 - \varepsilon) \geq 1 - 3 \varepsilon$.
:::

As in @thm:stbl-equivalents, a bound on the staircases gives a bound on the trees. @exr:stbl-tree-height finds a number: if $G$ has no staircase of length $n$, then it has no tree of height $2^n - 1$. So the number of the sets $A_i$ has a bound that depends on $n$, $\varepsilon$ and $\delta$, and not on the size of $G$.

Compare this with the lemma of Szemerédi for all graphs, which volume D7 proves. It also gives a partition whose number of parts has a bound. But it permits some bad pairs of parts, and the densities can be all numbers between $0$ and $1$. The half graph shows that bad pairs cannot be avoided in general. Without long staircases there are none.

::: theorem thm:stbl-regularity (Malliaris and Shelah)
For all $n \geq 1$ and $0 < \varepsilon < \frac{1}{2}$ there are numbers $m$ and $n_0$ with the following property. Let $G$ be a finite graph with at least $n_0$ vertices and without a staircase of length $n$. Then $V$ has a partition into at most $m$ parts such that

1. the sizes of any two parts differ by at most $1$,
2. each part is $\varepsilon$-good, and
3. any two parts $A$ and $B$ are almost completely joined, or almost not joined.

Here $A$ and $B$ are *almost completely joined* if all but fewer than $\varepsilon \lvert A \rvert$ vertices of $A$ are joined to all but fewer than $\varepsilon \lvert B \rvert$ vertices of $B$. In the second case read "not joined" for "joined".
:::

We do not prove this theorem; it is contained in [@malliarisshelah2014, Theorem 5.18]. The planned volume F19 proves it. For small $\varepsilon$ the paper gives a bound $m \leq (3 + \varepsilon) (8 / \varepsilon)^k$, where $k$ depends only on $n$. The proposition above has the main idea. The theorem adds parts of equal size and no rest.

::: check chk:stbl-graphs

1. In the graph with four classes of $10$ vertices let $U$ be the union of two classes. For which $\varepsilon$ is $U$ an $\varepsilon$-good set?
2. Let $A$ be $\varepsilon$-good with $\lvert A \rvert \leq \frac{1}{\varepsilon}$. What does the definition say about $A$?
3. Where does the proof of @lem:stbl-good-subset use that there is no tree of height $h$, and not only that there is no infinite tree?
:::
