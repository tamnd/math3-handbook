---
title: The square of a chain condition
---

A product of two closed posets is closed. Is a product of two ccc posets ccc? An antichain in $\mathbb{P} \times \mathbb{Q}$ is a set of pairs in which any two differ in an incompatible way in the first *or* in the second place. So neither the first members nor the second members have to form an antichain. We first look at a stronger property that is safe, and then at a product that fails.

::: definition def:pcar-knaster (Knaster property)
A forcing poset $\mathbb{P}$ has the **Knaster property** if each uncountable subset of $\mathbb{P}$ has an uncountable subset whose elements are pairwise compatible.
:::

This gives the ccc: an uncountable antichain has no two compatible elements. The definition also works for families. Let $(p_i)_{i \in I}$ be a family with an uncountable $I$. If one condition occurs for uncountably many $i$, then these $i$ are enough. If not, then the set $\{p_i : i \in I\}$ is uncountable, and we choose one $i$ for each element of an uncountable subset with pairwise compatible elements. So there is an uncountable $K \subseteq I$ such that any two $p_i, p_j$ with $i, j \in K$ are compatible.

::: proposition prop:pcar-knaster (Products and the Knaster property)
Let $\mathbb{P}$ and $\mathbb{Q}$ be forcing posets, and let $\mathbb{P}$ have the Knaster property.

1. If $\mathbb{Q}$ has the ccc, then $\mathbb{P} \times \mathbb{Q}$ has the ccc.
2. If $\mathbb{Q}$ has the Knaster property, then $\mathbb{P} \times \mathbb{Q}$ has it too. So finite products of posets with the Knaster property have it.
3. For all sets $I$ and all countable $J \ne \emptyset$, the poset $\operatorname{Fn}(I, J)$ has the Knaster property.
:::

::: proof
Let $((p_i, q_i))_{i < \omega_1}$ be a family of conditions of the product. Take an uncountable $K \subseteq \omega_1$ such that the $p_i$ with $i \in K$ are pairwise compatible.

*Part 1.* Suppose that the pairs $(p_i, q_i)$ are pairwise incompatible. For $i \ne j$ in $K$ the conditions $p_i$ and $p_j$ are compatible, so $q_i \perp q_j$. Then $\{q_i : i \in K\}$ is an uncountable antichain in $\mathbb{Q}$. This is a contradiction.

*Part 2.* Take an uncountable $K' \subseteq K$ such that the $q_i$ with $i \in K'$ are pairwise compatible. Then the pairs $(p_i, q_i)$ with $i \in K'$ are pairwise compatible. The general case follows by induction on the number of factors.

*Part 3.* Let $X$ be an uncountable set of conditions. By @lem:cnch-delta-system some uncountable $X' \subseteq X$ has domains that form a Δ-system with a finite root $R$. There are only countably many functions from $R$ to $J$. So for one $s: R \to J$ the set of the $p \in X'$ with $p \restriction R = s$ is uncountable. Any two of these are compatible. This is what @rem:cnch-pairwise-compatible says.
:::

So Cohen's posets are safe: a product of $\operatorname{Fn}(I, 2)$ with any ccc poset has the ccc.

## A tree as a poset

Now we want a ccc poset without the Knaster property. A Suslin tree is a good candidate, since it has height $\omega_1$ and no uncountable antichain. Let $T$ be a normal Suslin tree (@def:gchl-normal-tree). We turn it upside down: $\mathbb{P}_T$ is the set $T$ with $s \le t$ if and only if $t \le_T s$. So a node is a stronger condition if it is higher in the tree. The root is the largest element.

Two nodes $s$ and $t$ are compatible in $\mathbb{P}_T$ if and only if they are comparable in $T$. If $s \le_T t$, then $t$ is a common extension. Conversely, if $r$ is above both, then $s$ and $t$ are in the well-ordered set of the nodes below or equal to $r$. So "antichain" means the same in the tree and in the poset.

::: proposition prop:pcar-suslin-square (A Suslin tree and its square)
Let $T$ be a normal Suslin tree.

1. $\mathbb{P}_T$ is an atomless poset with the ccc, and it does not have the Knaster property.
2. $\mathbb{P}_T \times \mathbb{P}_T$ does not have the ccc.
3. Let $T \in M$ be a normal Suslin tree in $M$, and let $G$ be generic on $\mathbb{P}_T$ over $M$. Then $\omega_1^{M[G]} = \omega_1^M$, and $G$ is an uncountable branch of $T$. So $T$ is not a Suslin tree in $M[G]$.
:::

::: proof
*Part 2.* Each $t \in T$ has two different immediate successors $t_0$ and $t_1$. They are on the same level, so they are incomparable. We show that the pairs $(t_0, t_1)$ with $t \in T$ are pairwise incompatible, as in @fig:pcar-suslin-square. Let $t \ne u$, and suppose that $(t_0, t_1)$ and $(u_0, u_1)$ are compatible. Then $t_0$ and $u_0$ are comparable, and $t_1$ and $u_1$ are comparable.

*Case 1: $t$ and $u$ are incomparable.* One of $t_0, u_0$ is above or equal to the other. It is above both $t$ and $u$. So $t$ and $u$ are comparable, a contradiction.

*Case 2: $t <_T u$.* The nodes $t_0$ and $t_1$ are incomparable, so $u$ cannot be above or equal to both. Let $i \in \{0, 1\}$ be such that $t_i \not\le_T u$. The nodes $t_i$ and $u_i$ are comparable, and the larger one, $r$, is above or equal to $t_i$, and it is above $u$. So $t_i$ and $u$ are comparable, and hence $u <_T t_i$. Then $t <_T u <_T t_i$. But $t_i$ is an immediate successor of $t$, a contradiction. The case $u <_T t$ is the same with the names exchanged.

So the pairs are different and form an antichain. There are $\aleph_1$ of them, since $T$ is uncountable.

*Part 1.* The two immediate successors show that $\mathbb{P}_T$ is atomless. An antichain of $\mathbb{P}_T$ is an antichain of $T$, so it is countable. If $\mathbb{P}_T$ had the Knaster property, then its square would have the ccc by @prop:pcar-knaster.

*Part 3.* By part 1 and @thm:cnch-ccc-cardinals, $\omega_1$ is preserved. Any two elements of the filter $G$ are compatible, so they are comparable in $T$. For $\alpha < \omega_1$ the set of the nodes of height at least $\alpha$ is dense, since $T$ is normal. So $G$ contains a node of height at least $\alpha$. It contains all nodes below it, so $G$ meets each level. Hence $G$ is an uncountable chain that meets each level.
:::

::: figure fig:pcar-suslin-square {fig=f9-pcar-suslin-square width=0.9}
A part of a normal tree, with the root at the bottom. Left: a node $t$, a higher node $u$, and their pairs of immediate successors. The node $u$ is not above $t_1$, so $t_1$ and $u_1$ are incomparable. Right: the thick line is a branch, as a generic filter gives it. At each of its nodes one successor off the branch is marked, and the marked nodes form an antichain.
:::

::: example ex:pcar-suslin-tree (One tree, one branch, one antichain)
There is a second way to see part 2. Force with the first copy of $\mathbb{P}_T$ and get a branch $G$, as on the right side of @fig:pcar-suslin-square. For each $t \in G$ take an immediate successor $t'$ of $t$ that is not in $G$. The nodes $t'$ with $t \in G$ are pairwise incomparable: if $t <_T u$ are in $G$, then the immediate successor of $t$ below $u'$ is in $G$, so it is not $t'$. Hence $t'$ is not below $u'$. And $u'$ is not below $t'$, since it is higher. So in $M[G]$ the poset $\mathbb{P}_T$ has an uncountable antichain. The ccc was true in $M$, and it is false in $M[G]$.

By @thm:pcar-product, forcing with the square means that we force with $\mathbb{P}_T$ over $M$, and then with $\mathbb{P}_T$ over $M[G]$. The second step is not a ccc forcing any more. This is the general reason: a chain condition depends on the model.
:::

If $\Diamond$ is true, then there is a Suslin tree (@thm:gchl-suslin-tree), and so also a normal one (@lem:gchl-normal-tree). So some product of two ccc posets does not have the ccc. In particular this is so in $\mathbf{L}$. If ZFC is consistent, then ZFC does not prove that products of ccc posets have the ccc. ZFC does not prove the opposite either. Section 9.4 shows that under Martin's axiom for $\aleph_1$ each ccc poset has the Knaster property. In such a model each product of two ccc posets has the ccc, and there is no Suslin tree.

::: check chk:pcar-knaster
1. Show that each countable poset has the Knaster property.
2. In Case 2 of the proof, let $u = t_0$. Which $i$ does the proof take, and what is wrong with $(t_0, t_1)$ and $(u_0, u_1)$?
3. Does $\mathbb{P}_T \times \operatorname{Fn}(\omega, 2)$ have the ccc?
4. In $M[G]$ of part 3, is $\omega_2$ the same as in $M$?
:::
