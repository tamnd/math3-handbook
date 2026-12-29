---
title: The order complex and Hall's theorem
---

Each poset gives a complex: the faces are the chains. This section proves that the Möbius function of an interval is the reduced Euler characteristic of the complex of its open part. The proof is a translation of Hall's chain count from D2 Chapter 9.

::: definition def:ocx-order-complex (Order complex) {lean="none: Mathlib has chains as `IsChain` and maximal chains as `Flag`, but no complex of chains; planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Let $P$ be a finite poset. The **order complex** $\Delta(P)$ is the complex on $P$ whose faces are the chains of $P$, the empty chain included. For $s < t$ in $P$ we write $\Delta(s, t)$ for the order complex of the open interval $(s, t)$.
:::

A subset of a chain is a chain, so $\Delta(P)$ is a complex. Its vertices are the elements of $P$, and its facets are the maximal chains. A chain with $k + 1$ elements has the length $k$ and the dimension $k$, so the two words agree on chains. The empty poset has $\Delta(\varnothing) = \{\varnothing\}$. If $P$ is a chain with $n \ge 1$ elements, then $\Delta(P)$ is the simplex $2^P$.

::: theorem thm:ocx-hall (Hall's theorem for complexes) {lean="none: Mathlib has the Möbius function as `IncidenceAlgebra.mu`, and `IncidenceAlgebra.eulerChar` is the value of mu at the bottom and the top, with no complex; planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Let $s < t$ in a finite poset $P$. Then
$$ \mu(s, t) = \tilde{\chi}\bigl( \Delta(s, t) \bigr) . $$ {#eq:ocx-hall}
:::

::: proof
For $i \ge 1$, let $c_i$ be the number of chains $s = u_0 < u_1 < \dots < u_i = t$. By @thm:mob-hall, $\mu(s, t) = \sum_{i \ge 1} (-1)^i c_i$. Such a chain is given by its inner elements $u_1 < \dots < u_{i-1}$, which form a chain $C$ of the open interval $(s, t)$. Conversely, each chain $C$ of $(s, t)$ with $i - 1$ elements gives one such chain, with $s$ below and $t$ above. So $c_i$ is the number of faces of $\Delta(s, t)$ with $i - 1$ elements. Such a face has the dimension $i - 2$, and $(-1)^{i-2} = (-1)^i$. So
$$ \sum_{i \ge 1} (-1)^i c_i = \sum_{C \in \Delta(s, t)} (-1)^{\dim C} = \tilde{\chi}\bigl( \Delta(s, t) \bigr) . $$
The term $i = 1$ is the chain $s < t$, and it matches the empty face.
:::

Two special cases show the role of the empty face. If $t$ covers $s$, then $(s, t)$ is empty and $\Delta(s, t) = \{\varnothing\}$. The theorem gives $\mu(s, t) = -1$, as in @prop:mob-recursion. For $s = t$ there is no open interval, and the theorem says nothing: $\mu(s, s) = 1$ is the start of the recursion. In a bounded poset with $\hat{0} < \hat{1}$, @eq:ocx-hall reads $\mu(\hat{0}, \hat{1}) = \tilde{\chi}(\Delta(\overline{P}))$.

So the value of $\mu(s, t)$ depends only on the complex $\Delta(s, t)$. Two intervals that look different have the same Möbius function when their complexes have the same count. The rules of @sec:ocx-complexes now give values of $\mu$ without a recursion.

::: corollary cor:ocx-cone-point (An element comparable to all) {lean="none: planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Let $s < t$, and let $z$ be an element of $(s, t)$ that is comparable to every element of $(s, t)$. Then $\mu(s, t) = 0$.
:::

::: proof
Let $Q = (s, t) \setminus \{z\}$. For each chain $C$ of $Q$, the set $C \cup \{z\}$ is again a chain, because $z$ is comparable to each element of $C$. So $\Delta(s, t)$ is the cone $z * \Delta(Q)$. By @prop:ocx-cone and @thm:ocx-hall, $\mu(s, t) = 0$.
:::

For example, take the divisor lattice $D_{12}$. The order complex of $(1, 12)$ has the four vertices $2$, $3$, $4$, $6$ and the three segments $\{2, 4\}$, $\{2, 6\}$, $\{3, 6\}$. It has no triangle, since $4$ and $6$ are incomparable. It is the path $4, 2, 6, 3$, and
$$ \tilde{\chi} = -1 + 4 - 3 = 0 = \mu(1, 12) , $$
as @thm:mob-divisor says, since $12$ is not square-free. No element of $(1, 12)$ is comparable to all others, so @cor:ocx-cone-point does not apply. But the path is a cone with apex $2$ over the two points $4$, $6$, glued at the point $6$ to the segment $\{3, 6\}$. By @prop:ocx-gluing, $\tilde{\chi} = 0 + 0 - 0 = 0$.

A second example has more vertices. The proper nonzero subspaces of $\mathbb{F}_2^3$ are $7$ lines and $7$ planes through $0$. Each plane holds three lines, so the order complex is a graph with $14$ vertices and $21$ segments. Its count is $-1 + 14 - 21 = -8$, and @thm:mob-subspace gives $\mu = (-1)^3 2^{\binom{3}{2}} = -8$. @exr:ocx-fano asks you to find the cycles of this graph.

::: check chk:ocx-hall

1. Draw $\Delta(1, 30)$ in $D_{30}$ and check that it is the hexagon.
2. Let $P$ be the chain $0 < 1 < 2 < 3$. Find $\Delta(0, 3)$ and $\mu(0, 3)$.
3. In $\Pi_3$, what is $\Delta(\hat{0}, \hat{1})$? Compare with @thm:mob-partition-lattice.
:::
