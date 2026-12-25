---
title: The bound O(m α(n))
---

This section proves R. E. Tarjan's theorem of 1975: with union by rank and path compression, $m$ operations cost $O(m \, \alpha(n))$ [@tarjan1975]. The proof follows the potential method of Chapter 1 (@def:amz-potential, @thm:amz-potential-method), in the form of [@cormen2022, Section 19.4]. It gives each node a potential that measures how far the rank of its parent is above its own rank, on the scale of Ackermann's function.

The analysis splits each union into two finds and one link, the step that makes one root the child of the other. The operations are then MakeSet, Find and Link. The number $n$ of MakeSet operations is fixed in advance, so $\alpha(n)$ is a constant during the whole sequence. Write $\alpha$ for $\alpha(n)$, and $\mathrm{rank}(p(x))$ for the rank of the parent of $x$.

## Level and iteration

::: definition def:dsu-level (Level and iteration)
Let $x$ be a node that is not a root and has $\mathrm{rank}(x) \geq 1$. Its level and its iteration are
$$ \mathrm{level}(x) = \max \{ k : A_k(\mathrm{rank}(x)) \le \mathrm{rank}(p(x)) \} , $$
$$ \mathrm{iter}(x) = \max \{ i : A_{\mathrm{level}(x)}^{(i)}(\mathrm{rank}(x)) \le \mathrm{rank}(p(x)) \} . $$
:::

::: lean def:dsu-level
:::

The level is the largest $k$ such that one step of $A_k$ from the rank of $x$ stays at most the rank of the parent. The iteration counts how many steps of $A_k$ at that level stay at most the rank of the parent. @fig:dsu-level shows an example.

::: figure fig:dsu-level {fig=d12-dsu-level width=0.9}
A node $x$ of rank 2 and its parent of rank 20, on a line of ranks. $A_0(2) = 3$ and $A_1(2) = 5$ are at most 20, but $A_2(2) = 23$ is not, so the level of $x$ is 1. Two steps of $A_1$ give 5 and 11, and the third gives 23, so the iteration of $x$ is 2. With $\alpha = 4$ the potential of $x$ is $(4 - 1) \cdot 2 - 2 = 4$.
:::

Both maxima exist, and they lie in fixed ranges. Let $r = \mathrm{rank}(x) \ge 1$ and $R = \mathrm{rank}(p(x))$.

- $0 \le \mathrm{level}(x) < \alpha$. By @prop:dsu-rank-properties, $R \geq r + 1 = A_0(r)$, so $k = 0$ is in the set. By @def:dsu-inverse-ackermann and @prop:dsu-ackermann-values, $A_{\alpha}(r) \geq A_{\alpha}(1) \geq n > R$, since each rank is less than $n$. As $A_k(r)$ grows with $k$, no $k \geq \alpha$ is in the set.
- $1 \le \mathrm{iter}(x) \le r$. Let $\ell = \mathrm{level}(x)$. Then $i = 1$ is in the set, since $A_{\ell}(r) \le R$. And $A_{\ell}^{(r+1)}(r) = A_{\ell+1}(r) > R$ by the choice of $\ell$. The iterates grow with $i$, so no $i \geq r + 1$ is in the set.

## The potential

Give each node $x$ the potential
$$ \phi(x) = \begin{cases} \alpha \cdot \mathrm{rank}(x) & \text{if } x \text{ is a root or } \mathrm{rank}(x) = 0, \\ (\alpha - \mathrm{level}(x)) \, \mathrm{rank}(x) - \mathrm{iter}(x) & \text{otherwise,} \end{cases} $$
and let $\Phi$ be the sum of $\phi(x)$ over all nodes. A node of rank 0 has $\phi(x) = 0$. A node $x$ of the second kind has $\alpha - \mathrm{level}(x) \geq 1$ and $\mathrm{iter}(x) \le \mathrm{rank}(x)$, so
$$ 0 \le \phi(x) \le \alpha \cdot \mathrm{rank}(x) - 1 . $$
So $\Phi \geq 0$. At the start there are no nodes and $\Phi = 0$, so $\Phi$ is a potential in the sense of @def:amz-potential. The cost of an operation is 1 for a MakeSet or a link, and the number of nodes on the path for a find.

::: lemma lem:dsu-potential-drop (The potential of a non-root) {lean="none: the statement uses the potential of a node under path compression, which this library has not stated yet"}
Let $x$ be a node that is not a root before and after a link or a find. Then $\phi(x)$ does not become larger. If $\mathrm{rank}(x) \geq 1$ and the operation changes $\mathrm{level}(x)$ or $\mathrm{iter}(x)$, then $\phi(x)$ becomes smaller by at least 1.
:::

::: proof
The rank of $x$ stays fixed by @prop:dsu-rank-properties. If it is 0, then $\phi(x) = 0$ before and after. Let $r = \mathrm{rank}(x) \geq 1$. The rank of the parent of $x$ does not become smaller, so the set in the definition of $\mathrm{level}(x)$ can only grow, and $\mathrm{level}(x)$ can only grow.

If the level stays the same, then $\mathrm{iter}(x)$ can only grow by the same argument. If it grows, $\phi(x)$ falls by at least 1. If the level grows by at least 1, then $(\alpha - \mathrm{level}(x)) \, r$ falls by at least $r$. The iteration can fall, but only from at most $r$ to at least 1, so $-\mathrm{iter}(x)$ grows by at most $r - 1$. So $\phi(x)$ falls by at least 1.
:::

## The amortized costs

The amortized cost of an operation is its cost plus the change of $\Phi$. A MakeSet adds a root of rank 0, so its amortized cost is 1.

*A link.* Let the root $s$ become a child of the root $r$. The potential can change only at $r$, at $s$ and at the children of $r$, since no other node changes its rank or the rank of its parent. The children of $r$ satisfy @lem:dsu-potential-drop, so their potentials do not grow. Before the link, $\phi(s) = \alpha \cdot \mathrm{rank}(s)$, and after it $\phi(s) \le \alpha \cdot \mathrm{rank}(s)$. The rank of $r$ grows by at most 1, so $\phi(r)$ grows by at most $\alpha$. So the amortized cost of a link is at most $\alpha + 1$.

*A find.* Let the path be $x_0, x_1, \dots, x_{s-1}$, with the root $x_{s-1}$, so the cost is $s$. The root keeps its potential, and the nodes off the path keep their parents and potentials. The nodes on the path satisfy @lem:dsu-potential-drop. We show that the potential of each node $x$ on the path drops by at least 1, with at most $\alpha + 2$ exceptions. The exceptions are:

1. the root $x_{s-1}$;
2. the node $x_0$, if its rank is 0;
3. for each level $k$ with $0 \le k < \alpha$, the last node of the path below the root with the level $k$.

Ranks grow along the path, so only $x_0$ can have the rank 0. Take a node $x$ that is not an exception. Then $x$ is not the root, $\mathrm{rank}(x) \geq 1$, and a later node $y$ of the path, not the root, has the same level $k = \mathrm{level}(x)$. Let $i = \mathrm{iter}(x)$. Since $y$ is $p(x)$ or an ancestor of it, and $A_k$ is increasing,
$$ \mathrm{rank}(p(y)) \geq A_k(\mathrm{rank}(y)) \geq A_k(\mathrm{rank}(p(x))) \geq A_k(A_k^{(i)}(\mathrm{rank}(x))) = A_k^{(i+1)}(\mathrm{rank}(x)) . $$
After the find, the parent of $x$ is the root, whose rank is at least $\mathrm{rank}(p(y))$. So either $\mathrm{iter}(x)$ grows beyond $i$ at the level $k$, or $\mathrm{level}(x)$ grows. By @lem:dsu-potential-drop, $\phi(x)$ drops by at least 1.

So $\Phi$ drops by at least $s - (\alpha + 2)$ when $s > \alpha + 2$, and does not grow otherwise. The amortized cost of a find is at most $s - (s - \alpha - 2) = \alpha + 2$.

::: theorem thm:dsu-alpha (Tarjan) {lean="none: the proof needs the potential of a non-root, which this library has not stated yet"}
Use union by rank and path compression, and do $m$ operations MakeSet, Find and Union that contain $n$ MakeSet operations. Count 1 for each MakeSet and each link, and the number of nodes on the path for each find. Then the operations cost at most $(3\alpha(n) + 5) \, m$, and so they take $O(m \, \alpha(n))$ steps.
:::

::: proof
A union is two finds and at most one link, so its amortized cost is at most $2(\alpha + 2) + \alpha + 1 = 3\alpha + 5$. A find costs at most $\alpha + 2$, and a MakeSet costs 1. By @thm:amz-potential-method, the total actual cost is at most the sum of the amortized costs, so at most $(3\alpha + 5) \, m$.
:::

The test `TestPotentialProof` of examples/D12/unionfind computes $\phi$ for each node after each operation, on random sequences with $n = 300$ and $n = 2500$. It checks that $\Phi \geq 0$, that each find has the amortized cost at most $\alpha + 2$, and that each link raises $\Phi$ by at most $\alpha$.

The bound is a constant factor of at most 17 for each $n \le 2^{2048}$, by @prop:dsu-alpha-small. It is not a constant in theory: @sec:dsu-lower-bounds states that no structure of this kind reaches $O(m)$.

::: check chk:dsu-alpha
1. A node has rank 3 and its parent has rank 9. Find its level, its iteration and its potential for $\alpha = 4$.
2. Why does the proof need the levels to lie below $\alpha$?
3. A find path has 10 nodes and $\alpha = 3$. At least how many potentials drop?
:::
