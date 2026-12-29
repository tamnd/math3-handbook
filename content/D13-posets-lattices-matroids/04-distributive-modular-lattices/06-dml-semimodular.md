---
title: Semimodular lattices
---

The partition lattice $\Pi_4$ is not modular, as we see at the end of this section. But it keeps one consequence of the modular law: the condition on covers at the end of @sec:dml-modular. This section takes that condition as a definition, and shows that it is the same as a rank inequality.

## The condition on covers

::: definition def:dml-semimodular (Semimodular lattice) {lean="none: Mathlib has the class `IsUpperModularLattice` with this condition; planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
A lattice $L$ is a **semimodular lattice** if for all $x, y \in L$:

$$ x \wedge y \lessdot x \quad \text{implies} \quad y \lessdot x \vee y . $$ {#eq:dml-cover-condition}
:::

So when $x$ is one step above $x \wedge y$, the join $x \vee y$ is one step above $y$. @fig:dml-covers draws the condition. By @thm:dml-transposition, each modular lattice is semimodular. Mathlib calls these lattices upper modular. The same condition with the order reversed is the *lower* condition: $x \lessdot x \vee y$ implies $x \wedge y \lessdot y$. A lattice is *lower semimodular* if it has the lower condition, that is, if its dual is semimodular.

::: figure fig:dml-covers {fig=d13-dml-covers width=0.75}
Left: the condition on covers. If $x$ covers $x \wedge y$ (a double edge), then $x \vee y$ covers $y$. Right: the ladder in the proof of @prop:dml-weak-cover. Each rung $y_i \lessdot x_i$ gives the next rung, from the bottom $x \wedge y \lessdot x$ to the top $y \lessdot x \vee y$.
:::

Some books use a weaker condition: if $x \ne y$ both cover an element $z$, then $x \vee y$ covers both $x$ and $y$. Mathlib calls it weak upper modularity. The condition @eq:dml-cover-condition implies it, since then $x \wedge y = z$. For finite lattices the two conditions agree.

::: proposition prop:dml-weak-cover (The two forms of the condition) {lean="none: Mathlib has `IsWeakUpperModularLattice`; the equivalence for finite lattices is planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Let $L$ be a finite lattice in which any two different elements $x$, $y$ that cover the same element have $x \lessdot x \vee y$ and $y \lessdot x \vee y$. Then $L$ is semimodular.
:::

::: proof
Let $x \wedge y \lessdot x$. Choose a maximal chain $x \wedge y = y_0 \lessdot y_1 \lessdot \dots \lessdot y_k = y$ of the interval $[x \wedge y, y]$. It exists, since $L$ is finite. Let $x_i = x \vee y_i$. We show $y_i \lessdot x_i$ by induction on $i$. For $i = 0$ this is $x \wedge y \lessdot x$, since $x_0 = x$.

Let $y_i \lessdot x_i$ for some $i < k$. First let $y_{i+1} \le x_i$. Then $y_i < y_{i+1} \le x_i$ and $x_i$ covers $y_i$, so $y_{i+1} = x_i$. This gives $x \le x_i = y_{i+1} \le y$, so $x \wedge y = x$, which is false. So $y_{i+1} \not\le x_i$. Then $x_i \wedge y_{i+1}$ lies in $[y_i, y_{i+1}]$ and is not $y_{i+1}$, so it is $y_i$. So $x_i$ and $y_{i+1}$ are two different elements that cover $y_i$. By the assumption, $x_i \vee y_{i+1}$ covers $y_{i+1}$. Since $y_i \le y_{i+1}$, this join is $x \vee y_{i+1} = x_{i+1}$. So $y_{i+1} \lessdot x_{i+1}$.

For $i = k$ we get $y \lessdot x \vee y$.
:::

## Ranks

D2 Chapter 9 calls a finite poset with $\hat{0}$ graded when all its maximal chains have the same length. Then the rank $\rho(x)$ is the length of each maximal chain of $[\hat{0}, x]$, and $x \lessdot y$ gives $\rho(y) = \rho(x) + 1$ (@def:mob-graded). So $x < y$ gives $\rho(x) < \rho(y)$, and each maximal chain of $[x, y]$ has the length $\rho(y) - \rho(x)$.

::: theorem thm:dml-semimodular (Semimodular means graded with a rank inequality) {lean="none: Mathlib has `IsUpperModularLattice` but not this theorem at commit fc4f59e577f; planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
A finite lattice $L$ is semimodular if and only if it is graded and its rank function satisfies, for all $x, y \in L$,

$$ \rho(x) + \rho(y) \ge \rho(x \vee y) + \rho(x \wedge y) . $$ {#eq:dml-rank-inequality}
:::

::: proof
Plan: first, a semimodular lattice is graded, by induction on its size. Second, the rank inequality follows from a chain from $x \wedge y$ to $x$, step by step. Third, the inequality gives the condition on covers back.

Part 1. Each interval $[a, b]$ of a semimodular lattice is semimodular, since it has the same joins, meets and covers. We show by induction on $|L|$ that all maximal chains of a finite semimodular lattice $L$ have the same length. For $|L| \le 2$ there is only one maximal chain. Let $|L| > 2$, and take two maximal chains

$$ \hat{0} \lessdot x_1 \lessdot x_2 \lessdot \dots \lessdot x_m = \hat{1} , \qquad \hat{0} \lessdot y_1 \lessdot y_2 \lessdot \dots \lessdot y_n = \hat{1} . $$

If $x_1 = y_1$, both chains without $\hat{0}$ are maximal chains of $[x_1, \hat{1}]$. This interval has fewer elements than $L$, so by induction $m - 1 = n - 1$. If $x_1 \ne y_1$, then $x_1 \wedge y_1 = \hat{0}$, since both are *atoms*, that is, elements that cover $\hat{0}$. Let $z = x_1 \vee y_1$. The condition on covers, used for $x_1$ and for $y_1$, gives $y_1 \lessdot z$ and $x_1 \lessdot z$. Take a maximal chain of $[z, \hat{1}]$, of length $e$. Then $x_1 \lessdot z$ followed by this chain is a maximal chain of $[x_1, \hat{1}]$ of length $1 + e$. By induction on $[x_1, \hat{1}]$, $m - 1 = 1 + e$. In the same way $n - 1 = 1 + e$ in $[y_1, \hat{1}]$. So $m = n$, and $L$ is graded.

Part 2. Let $x, y \in L$, and take a maximal chain $x \wedge y = x_0 \lessdot x_1 \lessdot \dots \lessdot x_k = x$ of $[x \wedge y, x]$, so that $k = \rho(x) - \rho(x \wedge y)$. Let $w_i = y \vee x_i$. Then $w_0 = y$ and $w_k = x \vee y$. We show that each step from $w_i$ to $w_{i+1}$ is either an equality or a cover. The element $x_{i+1} \wedge w_i$ is above $x_i$ and below $x_{i+1}$, so it is $x_i$ or $x_{i+1}$.

- If it is $x_{i+1}$, then $x_{i+1} \le w_i$, and $w_{i+1} = w_i \vee x_{i+1} = w_i$.
- If it is $x_i$, then $x_{i+1} \wedge w_i \lessdot x_{i+1}$. The condition on covers gives $w_i \lessdot x_{i+1} \vee w_i = w_{i+1}$.

So the rank goes up by at most 1 at each of the $k$ steps, and $\rho(x \vee y) - \rho(y) \le k = \rho(x) - \rho(x \wedge y)$. This is @eq:dml-rank-inequality.

Part 3. Let $L$ be graded with @eq:dml-rank-inequality, and let $x \wedge y \lessdot x$. Then $\rho(x) - \rho(x \wedge y) = 1$, so $\rho(x \vee y) \le \rho(y) + 1$. Also $y < x \vee y$, since $y = x \vee y$ would give $x \le y$ and $x \wedge y = x$. So $\rho(x \vee y) = \rho(y) + 1$. An element $w$ with $y < w < x \vee y$ would have a rank strictly between $\rho(y)$ and $\rho(y) + 1$. So $y \lessdot x \vee y$.
:::

Only the induction on $|L|$ in Part 1 needs a finite lattice. Parts 2 and 3 need only that $L$ is graded and that all its chains are finite. @exr:dml-chains-length gives a second proof of Part 1, by induction on the length of one maximal chain. That proof also works for an infinite semimodular lattice with one finite maximal chain: then all its maximal chains are finite and have the same length.

The rank inequality holds with equality in a modular lattice. In $L_n(p)$ the rank is the dimension, and equality is the rule $\dim X + \dim Y = \dim (X + Y) + \dim (X \cap Y)$ of A1.

::: corollary cor:dml-both-sides (Modular means semimodular on both sides) {lean="none: planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
For a finite lattice $L$ these three statements are equivalent.

1. $L$ is modular.
2. $L$ and its dual are semimodular.
3. $L$ is graded, and $\rho(x) + \rho(y) = \rho(x \vee y) + \rho(x \wedge y)$ for all $x, y \in L$.
:::

::: proof
From 1 to 2. A modular lattice is semimodular by @thm:dml-transposition, as we saw at the end of @sec:dml-modular. The dual of a modular lattice is modular, so it is semimodular too.

From 2 to 3. By @thm:dml-semimodular, $L$ is graded, of rank $n$ say, and @eq:dml-rank-inequality holds. The dual $L^{\mathrm{d}}$ has the same maximal chains, so it is graded of rank $n$, with the rank $\rho^{\mathrm{d}}(x) = n - \rho(x)$. The join of $L^{\mathrm{d}}$ is the meet of $L$. So @eq:dml-rank-inequality in $L^{\mathrm{d}}$ reads

$$ (n - \rho(x)) + (n - \rho(y)) \ge (n - \rho(x \wedge y)) + (n - \rho(x \vee y)) , $$

that is $\rho(x) + \rho(y) \le \rho(x \vee y) + \rho(x \wedge y)$. Both inequalities together give the equality.

From 3 to 1. Let $x \le z$ and $y \in L$. Let $a = x \vee (y \wedge z)$ and $c = (x \vee y) \wedge z$. By @eq:dml-modular-inequality, $a \le c$. Since $x \le z$, we have $x \wedge (y \wedge z) = x \wedge y$ and $(x \vee y) \vee z = y \vee z$. The equality for ranks, used four times, gives

$$ \begin{aligned} \rho(a) &= \rho(x) + \rho(y \wedge z) - \rho(x \wedge y) , \\ \rho(c) &= \rho(x \vee y) + \rho(z) - \rho(y \vee z) \\ &= \bigl( \rho(x) + \rho(y) - \rho(x \wedge y) \bigr) + \bigl( \rho(y \wedge z) - \rho(y) \bigr) = \rho(a) . \end{aligned} $$

Two elements $a \le c$ with the same rank are equal. So $a = c$, and $L$ is modular.
:::

## The partition lattice

D2 Chapter 9 orders the partitions of $\{1, \dots, n\}$ by refinement, with the finest partition as $\hat{0}$. The meet has the nonempty intersections of blocks as its blocks, and a partition with $k$ blocks has the rank $n - k$. By @prop:mob-partition-intervals, the interval $[\sigma, \tau]$ is a product of partition lattices $\Pi_{c}$, one for each block of $\tau$, where $c$ counts the blocks of $\sigma$ inside it. This interval has exactly two elements when one block of $\tau$ holds two blocks of $\sigma$, and each other block of $\tau$ is a block of $\sigma$. So $\sigma \lessdot \tau$ exactly when $\tau$ comes from $\sigma$ by a merge of two blocks.

::: proposition prop:dml-partitions (The partition lattice is semimodular) {lean="none: planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
For each $n \ge 1$ the partition lattice $\Pi_n$ is semimodular. For $n \ge 4$ it is not modular.
:::

::: proof
Let $x \wedge y \lessdot x$. Then $x$ comes from $x \wedge y$ by a merge of two blocks $B$ and $B'$. Each block of $x \wedge y$ lies inside a block of $y$. If $B$ and $B'$ lie in the same block of $y$, then each block of $x$ lies in a block of $y$, so $x \le y$ and $x \wedge y = x$, which is false. So $B$ lies in a block $Y$ of $y$ and $B'$ in another block $Y'$. Let $y^{+}$ be $y$ with $Y$ and $Y'$ merged. It is above $y$, and above $x$, since $B \cup B' \subseteq Y \cup Y'$ and the other blocks of $x$ are blocks of $x \wedge y$. Each partition above $x$ and $y$ has $B \cup B'$ in one block, so it has $Y$ and $Y'$ in one block, and it is above $y^{+}$. So $x \vee y = y^{+}$, and $y \lessdot x \vee y$.

For $n \ge 4$, let $x$ have the blocks $\{1, 2\}$, $\{3, 4\}$, and let $y$ have the blocks $\{1, 3\}$, $\{2, 4\}$, both with the other points as one-point blocks. Then $\rho(x) = \rho(y) = 2$. The intersections of their blocks have at most one point, so $x \wedge y = \hat{0}$ with rank 0. The join has the block $\{1, 2, 3, 4\}$, so its rank is 3. Hence $\rho(x) + \rho(y) = 4 > 3 = \rho(x \vee y) + \rho(x \wedge y)$, and $\Pi_n$ is not modular by @cor:dml-both-sides.
:::

::: example ex:dml-pi-four (Two partitions in $\Pi_4$)
The lattice $\Pi_4$ has 15 elements, and 15 is the [[bell-number|Bell number]] of 4. It has one element of rank 0, six of rank 1 (one block of two points), seven of rank 2 and one of rank 3. Of the seven, four have a block of three points and three have two blocks of two points. @fig:dml-partitions draws it, with the elements $12|34$ and $13|24$ of the proof marked. Their meet is $\hat{0}$ and their join is $\hat{1}$. You can also see a pentagon: the elements $\hat{0} < 12 < 12|34 < \hat{1}$ and $13|24$ form a sublattice $N_5$, since $12 \wedge (13|24) = \hat{0}$ and $12 \vee (13|24) = \hat{1}$. Here $12$ is the partition with the block $\{1, 2\}$ and two one-point blocks.
:::

::: figure fig:dml-partitions {fig=d13-dml-partitions width=0.95}
The partition lattice $\Pi_4$, by rank. The two partitions $12|34$ and $13|24$ have rank 2. Their meet $\hat{0}$ has rank 0 and their join $\hat{1}$ has rank 3, so the rank inequality is strict for them.
:::

The lattice $\Pi_3$ has five elements, and it is the diamond $M_3$, so it is modular. Other semimodular lattices that are not modular come from points and lines in the plane (@exr:dml-affine-plane). Chapter 9 of this volume studies the finite semimodular lattices in which each element is a join of atoms. They are the lattices of flats of the matroids of Chapter 8.

::: check chk:dml-semimodular

1. Show that $N_5$ is not graded. Which part of @thm:dml-semimodular then says that it is not semimodular?
2. In $\Pi_4$, take $x = 12$ and $y = 34$. Compute $x \wedge y$ and $x \vee y$, and check @eq:dml-rank-inequality.
3. In $B_n$ the rank is the size of a set. Is @eq:dml-rank-inequality an equality there?
:::
