---
title: Linear extensions
---

This section defines the linear extensions of a poset and proves three facts about them. Each incomparable pair can be put in either order. So the poset is the intersection of its linear extensions. And any two linear extensions are joined by a sequence of small steps.

::: definition def:lnx-extension (Linear extension) {lean="none: Mathlib has the type LinearExtension; planned for Math3/D13/Ch02LinearExtensions.lean, which is not written yet"}
Let $P$ be a finite poset with $n$ elements. A **linear extension** of $P$ is a list $x_1, x_2, \dots, x_n$ of the elements of $P$, each element once, such that $x_i < x_j$ implies $i < j$. The number of linear extensions of $P$ is $e(P)$. If $x = x_i$, the *position* of $x$ in the linear extension $L$ is $r_L(x) = i$.
:::

We often write a linear extension as a word, as $c \, a \, b$ for the list $c, a, b$. A list of the elements is the same thing as a total order $\preceq$ on $P$, with $x_i \preceq x_j$ when $i \le j$. The condition says that $x \le y$ implies $x \preceq y$. So a linear extension is a total order on the same set that contains the order of $P$. This is the reason for the name.

The poset $2 + 1$ of @fig:lnx-judge has $e(2 + 1) = 3$, with the three extensions of @eq:lnx-three-orders. A chain $x_1 < x_2 < \dots < x_n$ has exactly one linear extension, the chain itself. An antichain with $n$ elements has $n!$ linear extensions, since each list of its elements is one. For each poset with $n$ elements, $1 \le e(P) \le n!$, as the next paragraph shows for the lower bound.

Each finite poset has a linear extension. Draw an arc from $x$ to $y$ for each pair $x < y$. A directed cycle $x_1 \to x_2 \to \dots \to x_k \to x_1$ would give $x_1 < x_1$ by transitivity, so this directed graph is acyclic. Recall from D3 that each acyclic directed graph has a [[topological-order|topological order]] (@thm:dig-topological-order). A topological order of this graph is exactly a linear extension of $P$. The algorithm of D3 (@alg:dig-topological) lists a source at each step, and here a source is a minimal element of the elements not yet listed.

::: proposition prop:lnx-szpilrajn (Szpilrajn's theorem for finite posets) {lean="none: Mathlib has extend_partialOrder; planned for Math3/D13/Ch02LinearExtensions.lean; see @exr:lnx-lean-extension"}
Let $x$ and $y$ be incomparable elements of a finite poset $P$. Then some linear extension of $P$ has $x$ before $y$.
:::

::: proof
Define a relation $\le_Q$ on the set $P$: let $u \le_Q v$ when $u \le v$, or when $u \le x$ and $y \le v$. We show that $\le_Q$ is a partial order.

It is reflexive, since $u \le u$. For antisymmetry, let $u \le_Q v$ and $v \le_Q u$ with $u \ne v$. Not both relations come from $\le$, since $\le$ is antisymmetric. If $u \le x$, $y \le v$ and $v \le u$, then $y \le v \le u \le x$, so $y \le x$. If $v \le x$, $y \le u$ and $u \le v$, then $y \le u \le v \le x$, so again $y \le x$. If both relations are new, then $u \le x$ and $y \le u$, so $y \le x$. Each case contradicts the choice of $x$ and $y$.

For transitivity, let $u \le_Q v$ and $v \le_Q w$. If both come from $\le$, then $u \le w$. If $u \le x$, $y \le v$ and $v \le w$, then $y \le w$, so $u \le_Q w$. If $u \le v$, $v \le x$ and $y \le w$, then $u \le x$, so $u \le_Q w$. Both relations cannot be new, since $y \le v$ and $v \le x$ would give $y \le x$.

So $Q = (P, \le_Q)$ is a finite poset, and it has a linear extension $L$. If $u < v$ in $P$, then $u <_Q v$, so $u$ comes before $v$ in $L$. So $L$ is a linear extension of $P$. Since $x \le x$ and $y \le y$, we have $x \le_Q y$, and $L$ puts $x$ before $y$.
:::

E. Szpilrajn proved in 1930 that each partial order on a set, finite or infinite, extends to a total order on the same set [@szpilrajn1930]. The volume F3 proves the infinite case with Zorn's lemma, in its chapter on the axiom of choice, and the main step of that proof is the relation $\le_Q$ above. For finite posets, no choice principle is needed.

::: corollary cor:lnx-intersection (A poset is the intersection of its linear extensions) {lean="none: planned for Math3/D13/Ch02LinearExtensions.lean, which is not written yet"}
Let $P$ be a finite poset and $x, y \in P$. Then $x \le y$ if and only if $x = y$ or $x$ comes before $y$ in each linear extension of $P$. So $P$ is a chain if and only if $e(P) = 1$.
:::

::: proof
If $x < y$, then $x$ comes before $y$ in each linear extension, by the definition. Now let $x \ne y$, with $x \not\le y$. If $y < x$, then each linear extension has $y$ before $x$, and there is at least one. If $x$ and $y$ are incomparable, then @prop:lnx-szpilrajn, with the roles of $x$ and $y$ exchanged, gives a linear extension with $y$ before $x$. In both cases, not every linear extension has $x$ before $y$.

A chain has exactly one linear extension. If $e(P) = 1$, then by the first part $x \le y$ holds exactly when $x$ comes before $y$ in this one extension, or $x = y$. So any two elements are comparable, and $P$ is a chain.
:::

The corollary says that a poset is fixed by its set of linear extensions. Often a few of them already fix it. Chapter 3 asks for the least number of linear extensions whose intersection is $P$.

The second fact is about the passage from one linear extension to another. A *swap* exchanges two neighbours of a linear extension, two elements in the positions $i$ and $i + 1$. The swap gives a linear extension again exactly when the two neighbours are incomparable. Indeed, only the order of these two elements changes, and an incomparable pair may be in either order.

::: proposition prop:lnx-swaps (Linear extensions are joined by swaps) {lean="none: planned for Math3/D13/Ch02LinearExtensions.lean, which is not written yet"}
Let $L$ and $L'$ be linear extensions of a finite poset $P$, and let $d$ be the number of pairs of elements that $L$ and $L'$ put in different orders. Then $L'$ comes from $L$ by $d$ swaps of incomparable neighbours, with a linear extension after each swap, and no sequence of fewer swaps does this.
:::

::: proof
We use induction on $d$. If $d = 0$, then $L$ and $L'$ put each pair in the same order, so $L = L'$.

Let $d \ge 1$. Some two neighbours of $L$ are in the other order in $L'$. Indeed, if each pair of neighbours $x_i, x_{i+1}$ of $L$ had $x_i$ before $x_{i+1}$ in $L'$, then $L'$ would list $x_1, x_2, \dots, x_n$ in this order, and $d$ would be $0$. Let $x_i, x_{i+1}$ be such neighbours. Since $L$ is a linear extension with $x_i$ before $x_{i+1}$, we have $x_{i+1} \not< x_i$. Since $L'$ is a linear extension with $x_{i+1}$ before $x_i$, we have $x_i \not< x_{i+1}$. So the two are incomparable.

Swap them in $L$, and call the result $L_1$. It is a linear extension, and $L_1$ and $L'$ differ in exactly $d - 1$ pairs: the pair $x_i, x_{i+1}$ now agrees, and no other pair changes. By induction, $d - 1$ more swaps take $L_1$ to $L'$.

Each swap changes the order of exactly one pair. So a sequence of swaps from $L$ to $L'$ has at least $d$ swaps.
:::

::: example ex:lnx-two-plus-two (The extensions of $2 + 2$)
Let $P$ have the four elements $a, b, c, d$ and the relations $a < b$ and $c < d$ only. This poset is $2 + 2$, two chains with two elements side by side. A linear extension has $a$ before $b$ and $c$ before $d$. So it is fixed by the two positions of $a$ and $b$, and there are $\binom{4}{2} = 6$ of them:
$$ a b c d, \quad a c b d, \quad a c d b, \quad c a b d, \quad c a d b, \quad c d a b . $$
@fig:lnx-swaps joins two of them when one swap takes one to the other. The extensions $a b c d$ and $c d a b$ differ in the four pairs $\{a, c\}$, $\{a, d\}$, $\{b, c\}$ and $\{b, d\}$. So by @prop:lnx-swaps, four swaps take one to the other, and the figure shows two such paths.
:::

::: figure fig:lnx-swaps {fig=d13-lnx-swaps width=0.85}
The six linear extensions of $2 + 2$, with $a < b$ and $c < d$. A line joins two extensions when a swap of two incomparable neighbours takes one to the other, and its label names the pair. Each path from $a b c d$ to $c d a b$ has at least four lines.
:::

The figure shows a graph of swaps. It is connected by @prop:lnx-swaps, and the distance of two extensions in it is the number of pairs on which they differ. A program can list all linear extensions with this fact: it starts at one extension and visits the graph.

::: check chk:lnx-extensions

1. Let $a < b < c$ and $a < d$, with no other relations. List the linear extensions.
2. Let $P$ be an antichain with the three elements $x, y, z$. Write down the relation $\le_Q$ of the proof of @prop:lnx-szpilrajn for the pair $x, y$.
3. In an antichain with three elements, how many swaps take $x y z$ to $z y x$? Give the swaps.
:::
