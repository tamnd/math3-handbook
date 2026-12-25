---
title: Finite sets that overlap
---

Take seven different pairs of points, as in the left part of @fig:cnch-triangles. We claim that three of them have a simple pattern: either they are pairwise disjoint, or they share one point and nothing else.

If some point lies in three of the pairs, then these three pairs share this point, and we are done. If not, then each point lies in at most two of the pairs. So each pair meets at most two of the others, one at each end. Pick a pair and throw away the pairs that meet it. At least four pairs are left. Pick one of them, and again throw away the pairs that meet it. At least one is left. The two that we picked and this last one are pairwise disjoint.

With six pairs the claim can fail. The right part of the figure shows two triangles that are far from each other. Each point lies in two pairs only. Among any three of the six pairs, two are in the same triangle, so they meet.

::: figure fig:cnch-triangles {fig=f9-cnch-triangles width=0.95}
Left: seven pairs of points, drawn as edges. The three thick edges are pairwise disjoint. Right: six pairs that form two triangles. No three of them are pairwise disjoint, and no three share a point.
:::

## Families with one common part

::: definition def:cnch-delta-system (Δ-system)
A family $(A_i)_{i \in I}$ of sets is a **Δ-system** with the *root* $R$ if $A_i \cap A_j = R$ for all $i \ne j$ in $I$.
:::

So the sets of a Δ-system share the root, and outside the root they are pairwise disjoint, as in @fig:cnch-delta-system. The root can be empty. Then the sets are pairwise disjoint. In combinatorics such a family is also called a *sunflower*: the root is the centre and the disjoint rests are the petals.

::: figure fig:cnch-delta-system {fig=f9-cnch-delta-system width=0.85}
A Δ-system of six sets. All of them contain the root $R$, here with two points. The rests $A_i \setminus R$ are pairwise disjoint.
:::

::: example ex:cnch-delta-ordinals (Find the root)
For $\alpha < \omega_1$ let $A_\alpha = \{0, \alpha, \alpha + 1\}$. This family is not a Δ-system: $A_5 \cap A_6 = \{0, 6\}$, and $A_5 \cap A_8 = \{0\}$. Now keep only the $A_\alpha$ with a limit ordinal $\alpha > 0$. For two limit ordinals $\alpha < \beta$ we have $\alpha + 1 < \beta$, so $A_\alpha \cap A_\beta = \{0\}$. There are $\aleph_1$ countable limit ordinals. So we have found an uncountable Δ-system with the root $\{0\}$ inside the family.
:::

This works for every uncountable family of finite sets. The result is the **Δ-system lemma**.

::: lemma lem:cnch-delta-system (Δ-system lemma)
Let $I$ be an uncountable set, and let $(A_i)_{i \in I}$ be a family of finite sets. Then there is an uncountable set $J \subseteq I$ such that $(A_i)_{i \in J}$ is a Δ-system.
:::

::: proof
*One size.* The set $I$ is the union of the countably many sets $\{i \in I : |A_i| = n\}$ with $n \in \omega$. A countable union of countable sets is countable (@thm:crd-union-bound). So one of these sets is uncountable, and we can suppose that all $A_i$ have the same size $n$. We use induction on $n$. For $n = 0$ all sets are empty, and $J = I$ is good with the root $\emptyset$.

Let $n > 0$, and suppose that the claim is true for families of sets of size $n - 1$.

*Case 1: some point $x$ lies in uncountably many $A_i$.* Let $I' = \{i \in I : x \in A_i\}$. The sets $A_i \setminus \{x\}$ with $i \in I'$ have size $n - 1$. By the induction hypothesis there is an uncountable $J \subseteq I'$ such that these sets form a Δ-system for $i \in J$, with a root $R$. Then $(A_i)_{i \in J}$ is a Δ-system with the root $R \cup \{x\}$.

*Case 2: each point lies in only countably many $A_i$.* We choose $i_\xi \in I$ for $\xi < \omega_1$ by recursion, such that the sets $A_{i_\xi}$ are pairwise disjoint. Suppose that $i_\eta$ is chosen for each $\eta < \xi$. The set $B = \bigcup_{\eta < \xi} A_{i_\eta}$ is countable, as a countable union of finite sets. Each point of $B$ lies in countably many $A_i$. So only countably many $A_i$ meet $B$. Since $I$ is uncountable, there is an $i \in I$ with $A_i \cap B = \emptyset$. Let $i_\xi$ be such an $i$. The sets $A_i$ have $n > 0$ elements, so $A_{i_\xi}$ is different from all earlier sets, and the $i_\xi$ are pairwise different. Then $J = \{i_\xi : \xi < \omega_1\}$ is uncountable, and $(A_i)_{i \in J}$ is a Δ-system with the empty root.
:::

Compare the two cases with the seven pairs. There "three" was the number that we wanted, and a point in three pairs was Case 1. Here "uncountable" takes the place of "three".

In the lemma, the same set can occur as $A_i$ for many $i$. If this happens for uncountably many $i$, then these form a Δ-system whose root is the set itself. The proof uses the axiom of choice, for the union of countable sets and for the choice of the $i_\xi$.

::: pitfall
The lemma needs an uncountable family. The sets $\{0\}, \{0, 1\}, \{0, 1, 2\}, \dots$ are infinitely many finite sets, and no three of them form a Δ-system. For sets of a bounded size, infinitely many are enough (@exr:cnch-countable-family).
:::

## Antichains are countable

Recall that two conditions are incompatible if they have no common extension, and that an antichain is a set of pairwise incompatible conditions.

::: definition def:cnch-ccc (Countable chain condition)
A forcing poset satisfies the **countable chain condition**, or *has the ccc*, if each antichain in it is countable.
:::

The name comes from Boolean algebras, where an antichain gives a chain of the same size. We use it for a poset $\mathbb{P} \in M$ and read it *in $M$*: "$\mathbb{P}$ has the ccc in $M$" says that each antichain $A \in M$ of $\mathbb{P}$ is countable in $M$. Seen from outside $M$, every poset in $M$ is countable, and the condition would say nothing.

::: proposition prop:cnch-ccc (Finite partial functions and the ccc)
Let $I$ and $J$ be sets with $J \ne \emptyset$.

1. If $J$ is countable, then $\operatorname{Fn}(I, J)$ has the ccc. The set $I$ can have any size.
2. If $I \ne \emptyset$ and $J$ is uncountable, then $\operatorname{Fn}(I, J)$ does not have the ccc.
:::

::: proof
*Part 1.* Let $(p_i)_{i \in K}$ be a family of conditions with an uncountable $K$. We show that two of them, $p_i$ and $p_j$ with $i \ne j$, are compatible. The domains $\operatorname{dom}(p_i)$ are finite sets. By @lem:cnch-delta-system there is an uncountable $K' \subseteq K$ such that the domains with $i \in K'$ form a Δ-system with a root $R$. The root is finite, as a part of a finite set. So there are only countably many functions from $R$ to $J$. The function $p_i \restriction R$ is one of them for each $i \in K'$. If each function from $R$ to $J$ belonged to only countably many $i$, then $K'$ would be countable. So there are $i \ne j$ in $K'$ with $p_i \restriction R = p_j \restriction R$. The functions $p_i$ and $p_j$ have only the places in $R$ in common, and there they agree. So $p_i \cup p_j$ is a condition that extends both. So no uncountable set of conditions is an antichain.

*Part 2.* Take $x \in I$. The conditions $\{(x, j)\}$ with $j \in J$ are pairwise incompatible, and there are uncountably many.
:::

The number of rows of the table does not matter. The poset $\operatorname{Fn}(\omega_2 \times \omega, 2)$ has $\aleph_2$ conditions, and each antichain in it is countable.

*In the model.* The proposition is a theorem of ZFC, so it is true in $M$. Let $I, J \in M$. Each finite subset of $I \times J$ is in $M$, so $\operatorname{Fn}(I, J)$ is the same set in $M$ and outside. Hence, if $J$ is countable in $M$, then $\operatorname{Fn}(I, J)$ has the ccc in $M$.

::: remark rem:cnch-pairwise-compatible (A little more)
The proof of part 1 gives more than two compatible conditions. One of the countably many functions $R \to J$ belongs to uncountably many $i \in K'$, and the conditions $p_i$ for these $i$ are *pairwise* compatible. So each uncountable family of conditions of $\operatorname{Fn}(I, J)$ with a countable $J$ has an uncountable subfamily in which any two members are compatible. Section 7.6 comes back to this property.
:::

::: check chk:cnch-delta-system
1. Find a Δ-system with three members among $\{1, 2, 3\}, \{1, 2, 4\}, \{1, 3, 4\}, \{1, 5, 6\}, \{2, 3, 7\}, \{1, 7, 8\}$.
2. For $\alpha < \omega_1$ let $B_\alpha = \{\alpha, \alpha + \omega\}$. Find an uncountable Δ-system in this family. What is its root?
3. Where does the proof of @prop:cnch-ccc use that $J$ is countable?
4. Does $\operatorname{Fn}(\omega_1, \omega)$ have the ccc? And $\operatorname{Fn}(3, \omega_1)$?
:::
