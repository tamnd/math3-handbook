---
title: Ordered spaces
---

Up-sets and down-sets of a partially ordered set are as in Chapter 1. The complement of an up-set is a down-set.

::: definition def:prd-priestley-space (Priestley space) {lean="none: Mathlib has PriestleySpace at commit fc4f59e577f, a class with the separation property and without compactness; the tie waits for Math3/A14/Ch04Priestley.lean"}
A **Priestley space** is a compact topological space $X$ with a partial order $\le$ such that the following holds. For all $x, y \in X$ with $x \not\le y$ there is a clopen up-set $U$ with $x \in U$ and $y \notin U$.
:::

Then $X \setminus U$ is a clopen down-set that contains $y$ and not $x$. So $X$ with the reversed order is a Priestley space too.

::: proposition prop:prd-hausdorff (Priestley spaces are Boolean spaces) {lean="none: Mathlib has PriestleySpace.toTotallySeparatedSpace at commit fc4f59e577f; the tie waits for Math3/A14/Ch04Priestley.lean"}
Each Priestley space is a Boolean space: it is compact, Hausdorff and zero-dimensional.
:::

::: proof
Let $x \ne y$ in $X$. By antisymmetry $x \not\le y$ or $y \not\le x$, and we may take $x \not\le y$. A clopen up-set $U$ contains $x$ and not $y$. Then $U$ and $X \setminus U$ are disjoint open sets about $x$ and $y$. So $X$ is Hausdorff, and any two distinct points lie in complementary clopen sets.

Let $O$ be open and $x \in O$. For each $y \in X \setminus O$ choose a clopen set $K_y$ with $x \in K_y$ and $y \notin K_y$. The open sets $X \setminus K_y$ cover $X \setminus O$. This set is closed, so it is compact (@thm:tcpt-closed-subset). So finitely many sets $X \setminus K_{y_1}, \dots, X \setminus K_{y_n}$ cover it. The clopen set $K = K_{y_1} \cap \dots \cap K_{y_n}$ contains $x$ and lies in $O$, with $K = X$ when $n = 0$. So the clopen sets form a basis.
:::

For $x \in X$ the set $\mathord{\uparrow} x$ is closed. Indeed, it is the intersection of the clopen up-sets that contain $x$, since for each $y \notin \mathord{\uparrow} x$ one of them misses $y$. In the same way $\mathord{\downarrow} x$ is closed.

::: example ex:prd-finite-poset (Finite posets)
Let $P$ be a finite partially ordered set with the discrete topology. It is compact, and each subset is clopen. If $x \not\le y$, then $\mathord{\uparrow} x$ is an up-set that contains $x$ and not $y$. So $P$ is a Priestley space.
:::

::: example ex:prd-omega (The chain ω + 1)
Let $\omega + 1 = \{0, 1, 2, \dots\} \cup \{\omega\}$ with the order $0 < 1 < 2 < \dots < \omega$. Give it the topology of $\mathbb{N}^*$ from Chapter 3, with $\omega$ as the point at infinity. For a number $n$ put $[n, \omega] = \{n, n + 1, \dots\} \cup \{\omega\}$. It is open, since it contains $\omega$ and misses finitely many numbers. Its complement is a finite set of isolated points, so $[n, \omega]$ is also closed. Let $x \not\le y$, that is, $y < x$. If $x = n$ is a number, then $[n, \omega]$ contains $x$ and not $y$. If $x = \omega$ and $y = m$, then $[m + 1, \omega]$ does the same. So $\omega + 1$ is a Priestley space. @fig:prd-ordered-space shows it.
:::

::: figure fig:prd-ordered-space {fig=a14-prd-ordered-space width=0.75}
The Priestley space $\omega + 1$. The points $0, 1, 2, \dots$ increase to the point $\omega$, in both the order and the topology. The marked sets $[2, \omega]$ and $[4, \omega]$ are clopen up-sets.
:::

::: example ex:prd-cube (Cubes)
Let $S$ be a set, and let $2^S$ be the Cantor cube of the maps $x \colon S \to \{0, 1\}$ (@def:tych-cantor-cube). Order it by $x \le y$ when $x(s) \le y(s)$ for all $s \in S$. It is compact by @thm:tych-tychonoff. For $s \in S$ let
$$ e(s) = \{x \in 2^S : x(s) = 1\} . $$ {#eq:prd-cube-e}
It is clopen, since it and its complement are inverse images of points under a projection. It is an up-set. If $x \not\le y$, then $x(s) = 1$ and $y(s) = 0$ for some $s$, and $e(s)$ contains $x$ and not $y$. So $2^S$ is a Priestley space.
:::

The order must fit the topology. The interval $[0, 1]$ with its usual order and topology is compact. But it is connected, so its only clopen sets are $\varnothing$ and $[0, 1]$ (@prop:tcon-clopen). No clopen up-set contains $1$ and misses $0$, and $[0, 1]$ is not a Priestley space.

For a Priestley space $X$, let $\operatorname{ClopUp} X$ be the set of its clopen up-sets. Finite unions and intersections of clopen up-sets are clopen up-sets, and so are $\varnothing$ and $X$. So $\operatorname{ClopUp} X$ is a bounded sublattice of the power set of $X$, and it is distributive. For a finite poset $P$ as in @ex:prd-finite-poset, $\operatorname{ClopUp} P$ is the lattice of all up-sets of $P$.

::: check chk:prd-ordered-spaces

1. List the clopen up-sets of the Priestley space $\omega + 1$.
2. In $\omega + 1$, is the set of the even numbers with $\omega$ an up-set? Is $\{\omega\}$ open?
:::
