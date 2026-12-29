---
title: Forests
---

For some posets, $e(P)$ has a closed formula. This section proves one for posets whose Hasse diagram is a union of trees with the roots at the top. The same quotient is a lower bound for $e(P)$ for every finite poset.

For an element $x$ of a poset $P$, the *principal down-set* of $x$ is $\mathord{\downarrow} x = \{y \in P : y \le x\}$. It contains $x$, so $\lvert \mathord{\downarrow} x \rvert \ge 1$. Recall from Chapter 1 that $y$ covers $x$, written $x \lessdot y$, when $x < y$ and no element lies strictly between them. In this section a finite poset $P$ is a *forest* when each element is covered by at most one element. Its Hasse diagram is then a union of [[rooted-tree|rooted trees]], with the root of each tree at the top. For a finite poset $P$ with $n$ elements, put
$$ F(P) = \frac{n!}{\prod_{x \in P} \lvert \mathord{\downarrow} x \rvert} . $$ {#eq:lnx-forest-quotient}

::: lemma lem:lnx-forest-up (Above an element of a forest) {lean="none: planned for Math3/D13/Ch02LinearExtensions.lean, which is not written yet"}
Let $P$ be a finite forest and $x \in P$. Then the elements above $x$ form a chain. So each element of $P$ lies below exactly one maximal element, and the sets $\mathord{\downarrow} m$ for the maximal elements $m$ partition $P$.
:::

::: proof
We use induction on the number of elements above $x$. If none is above $x$, the claim holds. Otherwise $x$ is covered by some element, since $P$ is finite, and by exactly one, say $x'$. Let $y > x$. A chain $x \lessdot z_1 \lessdot \dots \lessdot y$ of covers from $x$ to $y$ exists, since $P$ is finite. Its first element $z_1$ covers $x$, so $z_1 = x'$ and $x' \le y$. So the elements above $x$ are $x'$ and the elements above $x'$. By induction, the elements above $x'$ form a chain, and $x'$ is below all of them. So the elements above $x$ form a chain.

The chain of the elements above $x$, with $x$ itself, has a greatest element $m$, and $m$ is maximal in $P$. Each maximal element above or equal to $x$ lies in this chain, so it is $m$. So $x$ lies in $\mathord{\downarrow} m$ for exactly one maximal $m$.
:::

::: theorem thm:lnx-forest (Linear extensions of a forest) {lean="none: planned for Math3/D13/Ch02LinearExtensions.lean, which is not written yet"}
Let $P$ be a finite forest with $n$ elements. Then $e(P) = F(P)$:
$$ e(P) = \frac{n!}{\prod_{x \in P} \lvert \mathord{\downarrow} x \rvert} . $$
:::

::: proposition prop:lnx-lower-bound (A lower bound for each poset) {lean="none: planned for Math3/D13/Ch02LinearExtensions.lean, which is not written yet"}
Let $P$ be a finite poset. Then $e(P) \ge F(P)$.
:::

One induction proves both statements. Its induction step compares $F(P)$ with $F(P \setminus \{m\})$ for a maximal element $m$.

::: proof
We use induction on $n$. For $n = 0$, both sides are $1$. Let $n \ge 1$, and let $m$ be a maximal element of $P$. No element $x \ne m$ has $m \in \mathord{\downarrow} x$, since $m$ is maximal. So the down-sets $\mathord{\downarrow} x$ for $x \ne m$ are the same in $P$ and in $P \setminus \{m\}$, and
$$ F(P \setminus \{m\}) = \frac{(n - 1)!}{\prod_{x \ne m} \lvert \mathord{\downarrow} x \rvert} = F(P) \, \frac{\lvert \mathord{\downarrow} m \rvert}{n} . $$
By @prop:lnx-last and the induction hypothesis,
$$ e(P) = \sum_{m \text{ maximal}} e(P \setminus \{m\}) \ge \sum_{m \text{ maximal}} F(P \setminus \{m\}) = \frac{F(P)}{n} \sum_{m \text{ maximal}} \lvert \mathord{\downarrow} m \rvert . $$
Each element lies below some maximal element, since $P$ is finite. So the sets $\mathord{\downarrow} m$ for the maximal elements $m$ cover $P$, and the last sum is at least $n$. This gives $e(P) \ge F(P)$, which proves @prop:lnx-lower-bound.

Now let $P$ be a forest. Then $P \setminus \{m\}$ is a forest too, since removing a maximal element does not give an element a new upper cover. So by induction the inequality in the middle is an equality. By @lem:lnx-forest-up, the sets $\mathord{\downarrow} m$ partition $P$, so the last sum is exactly $n$. This gives $e(P) = F(P)$, which proves @thm:lnx-forest.
:::

::: example ex:lnx-binary-tree (A binary tree with seven nodes)
Let $P$ be the complete binary tree with seven nodes, with the root at the top, as in @fig:lnx-forest. The root covers two nodes, each of which covers two leaves. The principal down-sets have $7$ elements for the root, $3$ for each of its two children and $1$ for each of the four leaves. So
$$ e(P) = \frac{7!}{7 \cdot 3 \cdot 3 \cdot 1 \cdot 1 \cdot 1 \cdot 1} = \frac{5040}{63} = 80 . $$
The table of @alg:lnx-count gives the same number.
:::

::: figure fig:lnx-forest {fig=d13-lnx-forest width=0.6}
The complete binary tree with seven nodes as a poset, with the root at the top. The number in each node is the size of its principal down-set. The quotient of $7!$ by the product of these sizes is $e(P) = 80$.
:::

The quotient @eq:lnx-forest-quotient has a meaning in terms of chance. Choose a list of all $n$ elements uniformly at random. For each $x$, the event "$x$ comes last among the elements of $\mathord{\downarrow} x$" has the probability $1 / \lvert \mathord{\downarrow} x \rvert$. The list is a linear extension exactly when all these events happen. For a forest, the theorem says that the probability of this is the product of the single probabilities.

::: pitfall pit:lnx-forest-direction (Roots at the top)
The theorem needs each element to be covered by at most one element, so that the roots are at the top. If instead each element covers at most one element, with the roots at the bottom, use the up-sets $\{y : y \ge x\}$ in place of the down-sets. The reason is @exr:lnx-dual: reversing the order of the poset reverses each linear extension. With the wrong sets, the quotient is in general not $e(P)$. For the poset $a < b$, $a < c$, the down-sets give $3! / (1 \cdot 2 \cdot 2) = 3/2$, but the up-sets give $3! / (3 \cdot 1 \cdot 1) = 2$, which is $e(P)$.
:::

For a poset that is not a forest, @prop:lnx-lower-bound can be far from $e(P)$, and $F(P)$ need not be a whole number. For $B_2$ the principal down-sets have $1$, $2$, $2$ and $4$ elements, so $F(B_2) = 24 / 16 = 3/2$, while $e(B_2) = 2$.

::: check chk:lnx-forests

1. Let $P$ have a top element $t$ and three elements $x, y, z$ below it, with no other relations. Find $e(P)$ by @thm:lnx-forest and by a direct count.
2. What does @thm:lnx-forest say for a chain with $n$ elements, and for an antichain with $n$ elements?
3. Let $P$ have the relations $a < c$, $b < c$ and $b < d$ only. Is $P$ a forest? Compute $F(P)$ and compare it with $e(P) = 5$.
:::
