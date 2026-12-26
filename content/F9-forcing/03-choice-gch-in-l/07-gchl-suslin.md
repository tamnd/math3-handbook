---
title: Suslin's line
---

The real line can be described by its order. It is dense, it has no end points, it is complete, and it has a countable dense subset. By a theorem of Cantor these four properties fix it up to isomorphism (@exr:gchl-dense-orders). Suslin asked in 1920 if the last property can be replaced by a weaker one: *each family of disjoint open intervals is countable* [@suslin1920]. Is such an order still the real line?

The answer is not decided by ZFC. This section turns the question about lines into a question about trees, and then builds in $\mathbf{L}$ a tree that gives the answer no.

A linear order $(K, <)$ is *dense* if between two points there is a third. An *open interval* is a set $(a, b) = \{x : a < x < b\}$ with $a < b$. A set $D \subseteq K$ is *dense in $K$* if it meets each nonempty open interval. The order is *separable* if it has a countable dense subset. It satisfies the *countable chain condition* (ccc) if each family of pairwise disjoint nonempty open intervals is countable. A separable order satisfies the ccc: each interval of the family contains a point of the countable dense set, and different intervals contain different points.

::: definition def:gchl-suslin-line (Suslin line)
A **Suslin line** is a dense linear order without end points that satisfies the ccc and is not separable. **Suslin's hypothesis** (SH) says that there is no Suslin line.
:::

We do not ask that the order is complete. This changes nothing. Let $K$ be a Suslin line, and let $\bar{K}$ be its completion by cuts. Each nonempty open interval of $\bar{K}$ contains points of $K$, so $\bar{K}$ satisfies the ccc too. If $\bar{K}$ had a countable dense set $\bar{D}$, we could choose a point of $K$ between any two points of $\bar{D}$. This would be a countable dense set of $K$. So $\bar{K}$ is a complete Suslin line. SH is true exactly if the answer to Suslin's question is yes.

## Trees of uncountable height

::: definition def:gchl-tree (Trees)
A **tree in set theory** is a partially ordered set $(T, <_T)$ such that for each $x \in T$ the set $\{y \in T : y <_T x\}$ is well-ordered by $<_T$. Its elements are called *nodes*.

1. The *height* of $x$ is the order type of $\{y : y <_T x\}$. The *level* $T_\alpha$ is the set of the nodes of height $\alpha$. The *height of the tree* is the least $\alpha$ with $T_\alpha = \emptyset$. We write $T \restriction \alpha$ for the set of all nodes of height less than $\alpha$.
2. A *chain* is a subset in which any two nodes are comparable. A *branch* is a maximal chain. A branch is *cofinal* if it meets each level $T_\alpha$ with $\alpha$ less than the height of $T$.
3. An *antichain* is a set of nodes no two of which are comparable. (Two nodes are comparable if they are equal or one is below the other.)
4. An **Aronszajn tree** is a tree of height $\omega_1$ with countable levels and without uncountable chains.
5. A **Suslin tree** is a tree of height $\omega_1$ without uncountable chains and without uncountable antichains.
:::

@fig:gchl-tree shows the words. The trees grow upward.

::: figure fig:gchl-tree {fig=f9-gchl-tree width=0.9}
A part of a tree. The nodes of the level $T_2$ are in one row. The thick path is a part of a branch. The three marked nodes form an antichain: no one of them is above another one. They are on different levels.
:::

In a graph a tree has no such order, and in this chapter "tree" always has the meaning of the definition. Each level is an antichain, since different comparable nodes have different heights. So the levels of a Suslin tree are countable, and each Suslin tree is an Aronszajn tree (@exr:gchl-suslin-is-aronszajn).

For height $\omega$ nothing of this kind exists. [[konig-lemma|König's lemma]] says that a tree of height $\omega$ with finite levels has a cofinal branch (@exr:gchl-konig). One would expect the same for height $\omega_1$ with countable levels. This is false in ZFC.

::: theorem thm:gchl-aronszajn (Aronszajn)
There is an Aronszajn tree.
:::

Here is the idea. The nodes are increasing sequences of rational numbers, and a node $t$ is above $s$ if $t$ extends $s$. An uncountable chain would give an increasing sequence of $\omega_1$ rational numbers, and this does not exist. We must make sure that the levels stay countable and that the tree does not stop at a limit level. On a first reading, note the conditions (a) to (c) and skip the check of the limit step.

::: proof
For a function $s : \alpha \to \mathbb{Q}$ let $\sup s$ be the supremum of its values in $\mathbb{R} \cup \{\infty\}$, and let $\sup \emptyset = -\infty$. We construct sets $T_\alpha$ for $\alpha < \omega_1$ by recursion, with these conditions.

- (a) $T_\alpha$ is a countable set of strictly increasing functions $s : \alpha \to \mathbb{Q}$. For $\alpha > 0$ the number $\sup s$ is rational.
- (b) If $s \in T_\alpha$ and $\beta < \alpha$, then $s \restriction \beta \in T_\beta$.
- (c) If $\beta < \alpha$, $s \in T_\beta$, and $q > \sup s$ is rational, then there is $t \in T_\alpha$ with $s \subseteq t$ and $\sup t = q$.

*Start.* $T_0 = \{\emptyset\}$.

*Successor step.* Let $T_{\alpha + 1}$ be the set of all $s^\frown r$ with $s \in T_\alpha$ and $r \in \mathbb{Q}$, $r > \sup s$. Here $s^\frown r$ is $s$ with the new last value $r$. Conditions (a) and (b) are true, and $\sup s^\frown r = r$. For (c) let $s \in T_\beta$ and $q > \sup s$. If $\beta = \alpha$, take $t = s^\frown q$. If $\beta < \alpha$, take a rational $q'$ with $\sup s < q' < q$. By (c) for $\alpha$ there is $t' \in T_\alpha$ with $s \subseteq t'$ and $\sup t' = q'$. Take $t = t'^\frown q$.

*Limit step.* Let $\alpha$ be a countable limit ordinal. For each $\beta < \alpha$, each $s \in T_\beta$ and each rational $q > \sup s$ we construct one function $t = t(s, q)$. Choose ordinals $\beta = \alpha_0 < \alpha_1 < \alpha_2 < \dots$ with supremum $\alpha$, and rational numbers $\sup s < q_1 < q_2 < \dots$ with supremum $q$. Let $s_0 = s$. If $s_n \in T_{\alpha_n}$ is known and $\sup s_n < q_{n+1}$, then by (c) there is $s_{n+1} \in T_{\alpha_{n+1}}$ with $s_n \subseteq s_{n+1}$ and $\sup s_{n+1} = q_{n+1}$. Let $t = \bigcup_n s_n$. This is a strictly increasing function from $\alpha$ to $\mathbb{Q}$ with $\sup t = q$. Let $T_\alpha$ be the set of all these $t(s, q)$. There are countably many pairs $(s, q)$, so $T_\alpha$ is countable. Condition (c) is true by construction. For (b) let $\gamma < \alpha$. Then $\gamma < \alpha_n$ for some $n$, and $t \restriction \gamma = s_n \restriction \gamma \in T_\gamma$.

*The tree.* Let $T = \bigcup_{\alpha < \omega_1} T_\alpha$ with the order "$s \subset t$". By (b) the nodes below $t \in T_\alpha$ are the functions $t \restriction \beta$ with $\beta < \alpha$. So $t$ has the height $\alpha$, and $T_\alpha$ is the level of $\alpha$. By (c) no level is empty. So $T$ is a tree of height $\omega_1$ with countable levels.

*No uncountable chain.* Let $B$ be an uncountable chain. The levels are countable, and each contains at most one element of $B$. So $B$ contains functions with domains unbounded in $\omega_1$, and $\bigcup B$ is a strictly increasing function from $\omega_1$ to $\mathbb{Q}$. It is injective, and $\mathbb{Q}$ is countable. This is a contradiction.
:::

At a limit level the construction must throw away most branches. There are $2^{\aleph_0}$ branches through $T \restriction \omega$, and only countably many get a node on top. So the tree can lose uncountable chains, and it still goes on.

::: example ex:gchl-aronszajn-levels (The first levels)
The first four levels of this tree are:

| Level | Nodes | One of them |
| --- | --- | --- |
| $T_0$ | the empty sequence | $\emptyset$ |
| $T_1$ | all $(r_0)$ with $r_0 \in \mathbb{Q}$ | $(0)$ |
| $T_2$ | all $(r_0, r_1)$ with $r_0 < r_1$ | $(0, \tfrac{1}{2})$ |
| $T_3$ | all $(r_0, r_1, r_2)$ with $r_0 < r_1 < r_2$ | $(0, \tfrac{1}{2}, \tfrac{2}{3})$ |

On a finite level all increasing sequences are there. The level $T_\omega$ is the first place where a choice is made. For $s = (0)$ and $q = 1$ take $\alpha_n = n + 1$ and $q_n = n/(n+1)$. We may choose
$$ t = \left(0, \tfrac{1}{2}, \tfrac{2}{3}, \tfrac{3}{4}, \dots\right), \qquad \sup t = 1 . $$
This is one node of the level $\omega$. The next level contains $t^\frown r$ for each rational $r > 1$. The sequence $(1, 1 + \tfrac{1}{2}, 1 + \tfrac{1}{2} + \tfrac{1}{6}, \dots)$ of the partial sums of $\sum 1/n!$ gives a branch through all finite levels too. Its supremum $e - 1$ is not rational, so there is no node above this branch.
:::

This tree has an uncountable antichain (@exr:gchl-special and @exr:gchl-union-antichains). So it is not a Suslin tree. To avoid uncountable antichains we need a much finer construction.

## From lines to trees and back

::: theorem thm:gchl-suslin-line (Lines and trees)
There is a Suslin line if and only if there is a Suslin tree.
:::

The proof has three parts. From a line we get a tree of intervals. Then we show that a Suslin tree can be replaced by one with a regular shape. At last the branches of the regular tree form a line. The first part is short. On a first reading you can stop after it. @fig:gchl-line-tree shows the first and the last part.

::: figure fig:gchl-line-tree {fig=f9-gchl-line-tree width=0.95}
Left: intervals of a line form a tree. A later interval contains no end point of an earlier one, so two intervals are nested or disjoint. Right: branches of a tree form a line. Two branches $b$ and $b'$ separate above the node $x$, and the order of the two successors of $x$ decides which branch is on the left.
:::

::: proof
*First part: from a line to a tree.* Let $K$ be a Suslin line. By recursion on $\alpha < \omega_1$ we choose closed intervals $I_\alpha = [a_\alpha, b_\alpha]$ with $a_\alpha < b_\alpha$. Suppose that $I_\gamma$ is chosen for $\gamma < \alpha$. The set $E_\alpha = \{a_\gamma, b_\gamma : \gamma < \alpha\}$ is countable. As $K$ is not separable, $E_\alpha$ is not dense. So there is a nonempty open interval that contains no point of $E_\alpha$. As $K$ is dense, we can choose $a_\alpha < b_\alpha$ in this interval. So $I_\alpha$ contains no end point of an earlier interval.

Let $\gamma < \alpha$. Neither $a_\gamma$ nor $b_\gamma$ is in $I_\alpha$. So $I_\alpha$ lies on one side of $I_\gamma$, or $a_\gamma < a_\alpha < b_\alpha < b_\gamma$. In words: *a later interval is disjoint from an earlier one, or it is contained in its interior.* Let $T = \{I_\alpha : \alpha < \omega_1\}$, and let $I <_T J$ if $J \subset I$.

*$T$ is a tree.* If $I_\gamma <_T I_\alpha$, then $\gamma < \alpha$, since a later interval does not contain an earlier one. Two intervals below $I_\alpha$ have the points of $I_\alpha$ in common, so they are comparable. The nodes below $I_\alpha$ are a chain, and they are ordered as their indices. So they are well-ordered.

*No uncountable antichain.* Two incomparable intervals are disjoint. Their interiors are disjoint nonempty open intervals. So each antichain is countable by the ccc.

*No uncountable chain.* Suppose that there is an uncountable chain. It is well-ordered, so it has an initial part $J_0 \supset J_1 \supset \dots \supset J_\xi \supset \dots$ with $\xi < \omega_1$. Let $c_\xi$ be the left end point of $J_\xi$. Then $c_\xi < c_{\xi + 1}$, since $J_{\xi + 1}$ is in the interior of $J_\xi$. The open intervals $(c_\xi, c_{\xi+1})$ are nonempty and pairwise disjoint, and there are $\aleph_1$ of them. This contradicts the ccc.

*Height.* A node of height $\omega_1$ would have an uncountable chain below it. So the height is at most $\omega_1$. The levels are antichains, so they are countable, and $T$ is uncountable. So the height is $\omega_1$.
:::

For the way back we need a tree in a good shape.

::: definition def:gchl-normal-tree (Normal tree)
A tree $T$ of height $\omega_1$ is *normal* if

1. it has exactly one node of height $0$, the *root*, and its levels are countable;
2. each node has infinitely many immediate successors;
3. each node has a node above it on each higher level $T_\alpha$, $\alpha < \omega_1$;
4. if $x$ and $y$ have the same limit height and the same nodes below them, then $x = y$.
:::

::: lemma lem:gchl-normal-tree (Suslin trees can be normal)
If there is a Suslin tree, then there is a normal Suslin tree.
:::

::: proof
Let $T$ be a Suslin tree. Its levels are countable.

*Step 1: remove what does not grow.* Let $T'$ be the set of the nodes $x \in T$ with uncountably many nodes above $x$. If $x \in T'$ and $y <_T x$, then $y \in T'$. So $T'$ has the same heights as $T$. Let $x \in T'$, and let $\alpha < \omega_1$ be larger than the height of $x$. The set $T \restriction (\alpha + 1)$ is countable. So uncountably many nodes above $x$ have a height larger than $\alpha$. Each of them is above one of the countably many nodes $z \in T_\alpha$ with $x <_T z$. So one of these $z$ has uncountably many nodes above it. We have found $z \in T'$ above $x$ on the level $\alpha$. In the same way $T_0$ contains a node $x_0 \in T'$, since $T$ is uncountable. Let $T^1 = \{x \in T' : x_0 \le_T x\}$. This tree satisfies conditions 1 and 3. It is a part of $T$, so it has no uncountable chain and no uncountable antichain.

*Step 2: keep some levels.* Let $x \in T^1$. The nodes above $x$ in $T^1$ do not form a chain, since such a chain would be uncountable. So there are two incomparable nodes $y_0$ and $z_0$ above $x$. In the same way there are incomparable nodes $y_1$ and $z_1$ above $y_0$, then $y_2$ and $z_2$ above $y_1$, and so on. The nodes $z_0, z_1, z_2, \dots$ are pairwise incomparable. Let $\alpha$ be a countable ordinal above all their heights. Each $z_n$ has a node above it on the level $\alpha$, and these nodes are different. So $x$ has infinitely many nodes above it on the level $\alpha$, and then on each level after $\alpha$. As $T^1 \restriction (\xi + 1)$ is countable, there is one ordinal $g(\xi) > \xi$ that works for all nodes $x$ of height at most $\xi$. Let
$$ c_0 = 0, \qquad c_{\xi + 1} = g(c_\xi), \qquad c_\lambda = \sup_{\xi < \lambda} c_\xi \ \text{ for limits } \lambda < \omega_1 . $$
Let $T^2$ be the set of the nodes of $T^1$ whose height is some $c_\xi$. In $T^2$ such a node has the height $\xi$. Now conditions 1, 2 and 3 are true, and $T^2$ is still a part of $T$.

*Step 3: limits.* For a limit $\lambda$ and a node $x \in T^2$ of height $\lambda$, let $b_x$ be the set of the nodes below $x$. We remove all nodes of limit height, and for each set $b_x$ we put one new node $n(b_x)$ in the place of all $x'$ with $b_{x'} = b_x$. The new node is above the nodes of $b_x$ that are still there, and below all nodes that were above some $x'$ with $b_{x'} = b_x$. The order of two new nodes follows by transitivity. Let $T^3$ be the new tree. A node of $T^2$ with a height that is not a limit has the same height in $T^3$. So conditions 1, 3 and 4 are true. Condition 2 holds for $n(b_x)$, as the immediate successors of $x$ are immediate successors of $n(b_x)$.

*$T^3$ is a Suslin tree.* Its height is $\omega_1$. Let $A$ be an antichain in $T^3$. Replace each new node in $A$ by one of its immediate successors. The result is an antichain of the same size, and it is a subset of $T^2$. So $A$ is countable. Let $B$ be an uncountable chain in $T^3$. The set of all nodes below nodes of $B$ is also a chain, and it contains a node of each successor height. So it gives an uncountable chain in $T^2$. This is impossible.
:::

The next proof is the last part of the proof of @thm:gchl-suslin-line.

::: proof
*Last part: from a tree to a line.* By @lem:gchl-normal-tree we may start with a normal tree. Let $T$ be a normal Suslin tree. For each node $x$ choose an order $<_x$ of the set of its immediate successors that is isomorphic to $\mathbb{Q}$. This set is countable and infinite, so it is possible. Let $K$ be the set of all branches of $T$. Each branch is countable, and it has no last node, since each node has successors.

*The order.* Let $b \ne b'$ be branches. A branch is a maximal chain, so neither of the two is a subset of the other one. So there is a least height at which they have different nodes. It is not $0$, as there is one root. It is not a limit, since by condition 4 the nodes below determine the node. So it is $\zeta + 1$ for some $\zeta$, and $b$ and $b'$ have the same node $x$ of height $\zeta$. Let $y \in b$ and $y' \in b'$ be the next nodes. Let $b < b'$ if $y <_x y'$. This is a lexicographic order, and as such it is a linear order of $K$.

*Dense, no end points.* Let $b < b'$ with $x$, $y$, $y'$ as above. There is an immediate successor $z$ of $x$ with $y <_x z <_x y'$. The set $\{x' : x' \le_T z\}$ is a chain, and by Zorn's lemma it is contained in a branch. For each node $z$ let $K_z$ be the set of the branches through $z$. We have shown
$$ \emptyset \ne K_z \subseteq (b, b') . $$ {#eq:gchl-cone}
So $K$ is dense. In the same way, a successor of the root on the left of the one in $b$ gives a branch smaller than $b$, and one on the right gives a larger branch.

*The ccc.* Consider a family of disjoint nonempty open intervals. By @eq:gchl-cone we find for each of them a node $z$ such that $K_z$ is a nonempty subset of the interval. If two of these nodes were comparable, one of the two sets $K_z$ would contain the other one, and the intervals would not be disjoint. So the nodes form an antichain, and the family is countable.

*Not separable.* Let $D \subseteq K$ be countable. Each branch in $D$ is countable. So there is $\alpha < \omega_1$ such that no branch in $D$ has a node of height $\alpha$. Let $x$ be a node of height $\alpha$. Then $K_x \cap D = \emptyset$. Take two immediate successors $y <_x y'$ of $x$ and branches $b \in K_y$, $b' \in K_{y'}$. A branch between $b$ and $b'$ goes through $x$. So $(b, b')$ is a nonempty open interval inside $K_x$, and it contains no point of $D$. So $D$ is not dense, and $K$ is a Suslin line.
:::

## Diamond gives a Suslin tree

We build a tree in $\omega_1$ steps. Its levels must be countable, and each antichain must stay countable for ever. There are $2^{\aleph_1}$ possible antichains. If we find one at a limit step $\alpha$ and it is maximal so far, we can *seal* it. To do this, we choose the nodes of the level $\alpha$ so that each of them is above an element of the antichain. Then every later node is above an element too, and nothing can be added to the antichain any more. The principle $\Diamond$ tells us at each step which antichain we should seal. @fig:gchl-seal shows one such step.

::: figure fig:gchl-seal {fig=f9-gchl-seal width=0.95}
The limit step $\alpha$. The guess $A_\alpha$ is a maximal antichain of the tree below $\alpha$ (rings). For each node $x$ we choose a branch through $x$ that contains a ring, and we put a new node on top of it. All later nodes are above the level $\alpha$, so they are above a ring.
:::

::: lemma lem:gchl-chain-antichain (Chains give antichains)
Let $T$ be a tree of height $\omega_1$ in which each node has at least two immediate successors. If $T$ has no uncountable antichain, then it has no uncountable chain.
:::

::: proof
Let $B$ be an uncountable chain. If we add all nodes below nodes of $B$, then $B$ is still a chain. So we may assume that $B$ has a node on each level. For each $x \in B$ let $z_x$ be an immediate successor of $x$ that is not in $B$. Let $x <_T x'$ be in $B$. If $z_x$ and $z_{x'}$ are comparable, then $z_x <_T z_{x'}$, since the height of $z_x$ is smaller. The nodes below $z_{x'}$ are $x'$ and the nodes below $x'$. So $z_x \le_T x'$, and then $z_x \in B$. This is false. So $\{z_x : x \in B\}$ is an uncountable antichain.
:::

::: theorem thm:gchl-suslin-tree (Jensen)
If $\Diamond$ holds, then there is a Suslin tree.
:::

::: proof
Let $(A_\alpha : \alpha < \omega_1)$ be a diamond sequence. The nodes of our tree are the countable ordinals. The level $T_\alpha$ is the set $\{\omega \cdot \alpha + n : n \in \omega\}$. So $T \restriction \alpha = \omega \cdot \alpha$ as a set, and we have to define the order. We do this level by level, and we keep the following condition.

- (E) If $x \in T_\beta$ and $\beta < \alpha$, then there is a node above $x$ on the level $T_\alpha$.

*Successor step.* Divide the infinite set $T_{\alpha + 1}$ into infinitely many infinite parts, one for each node $x \in T_\alpha$. Put the nodes of the part of $x$ above $x$ and above all nodes below $x$. Condition (E) is true for $\alpha + 1$.

*Limit step.* Let $\alpha$ be a countable limit ordinal. The order on $T \restriction \alpha$ is known. We say that we are in the *sealing case* if $A_\alpha \subseteq T \restriction \alpha$ and $A_\alpha$ is a maximal antichain in the tree $T \restriction \alpha$. For each $x \in T \restriction \alpha$ we choose a cofinal branch $b_x$ of $T \restriction \alpha$ with $x \in b_x$, as follows. In the sealing case there is $a \in A_\alpha$ that is comparable with $x$, since $A_\alpha$ is maximal. Let $y_0$ be the larger one of $x$ and $a$. In the other case let $y_0 = x$. Choose ordinals $\alpha_1 < \alpha_2 < \dots$ with supremum $\alpha$, all larger than the height of $y_0$. By (E) there are nodes $y_0 <_T y_1 <_T y_2 <_T \dots$ with $y_n \in T_{\alpha_n}$ for $n \ge 1$. Let $b_x$ be the set of all nodes $z \le_T y_n$ for some $n$. This is a chain that meets each level below $\alpha$.

The set $T \restriction \alpha = \omega \cdot \alpha$ is countable. Write its elements in a list $x_0, x_1, x_2, \dots$ without repetitions, and put the node $\omega \cdot \alpha + n$ above all nodes of $b_{x_n}$. This gives (E) for $\alpha$.

*After a sealing step.* In the sealing case each node of $T_\alpha$ is above an element of $A_\alpha$. Each node of a height larger than $\alpha$ is above a node of $T_\alpha$. So *each node of height at least $\alpha$ is above an element of $A_\alpha$*, whatever we do later.

*No uncountable antichain.* The tree has height $\omega_1$. Let $A$ be an antichain in $T$. By Zorn's lemma it is contained in a maximal antichain, so we may assume that $A$ is maximal. For $x \in \omega_1$ let $h(x)$ be the least $a \in A$ that is comparable with $x$. Let $C$ be the set of the limit ordinals $\alpha < \omega_1$ with $\omega \cdot \alpha = \alpha$ and $h(x) < \alpha$ for each $x < \alpha$.

*$C$ is a club.* It is closed, since both conditions pass to limits. Let $\gamma_0 < \omega_1$. Choose $\gamma_{n + 1} < \omega_1$ larger than $\omega \cdot \gamma_n$ and larger than $h(x)$ for each $x < \gamma_n$, with $\gamma_{n+1} > \gamma_n$. This is possible, since a countable set of countable ordinals has a countable upper bound. Then $\sup_n \gamma_n$ is in $C$. So $C$ is unbounded.

Let $\alpha \in C$. Then $T \restriction \alpha = \omega \cdot \alpha = \alpha$. The set $A \cap \alpha$ is an antichain in $T \restriction \alpha$, and each $x \in T \restriction \alpha$ is comparable with $h(x) \in A \cap \alpha$. So $A \cap \alpha$ is a *maximal* antichain in $T \restriction \alpha$.

As the places where $A$ is caught form a stationary set, there is $\alpha \in C$ with $A \cap \alpha = A_\alpha$. At this step we were in the sealing case. So each node of height at least $\alpha$ is above an element of $A \cap \alpha$. If $A$ had an element $a \ge \alpha$, then $a$ would have a height at least $\alpha$, and it would be above another element of $A$. But $A$ is an antichain. So $A = A \cap \alpha$ is countable.

*No uncountable chain.* This is @lem:gchl-chain-antichain.
:::

::: corollary cor:gchl-suslin-in-l (Suslin's hypothesis fails in L)
If $\mathbf{V} = \mathbf{L}$, then there is a Suslin line. So if ZF is consistent, then ZFC does not prove SH.
:::

::: proof
The first statement follows from @thm:gchl-diamond, @thm:gchl-suslin-tree and @thm:gchl-suslin-line. The second one follows from the first one and @thm:gchl-consistency.
:::

Is SH consistent too? It is, and this needs forcing. S. Tennenbaum, and independently T. Jech, first used forcing to get a Suslin tree [@tennenbaum1968; @jech1967]. R. Solovay and Tennenbaum then found a model in which there is no Suslin tree [@solovaytennenbaum1971]. Section 7.6 looks at a Suslin tree as a poset, and Chapter 9 constructs a model without Suslin trees.

::: check chk:gchl-suslin
1. Let $T$ be the tree of all finite sequences of zeros and ones. What is its height? Find an infinite antichain and a cofinal branch.
2. Why can a Suslin tree not have $\aleph_1$ many nodes on one level?
3. Where does the proof of @thm:gchl-suslin-tree use that $\Diamond$ guesses on a stationary set, and not only at one place?
4. In the proof from a line to a tree, why do we take closed intervals that avoid all earlier end points?
:::
