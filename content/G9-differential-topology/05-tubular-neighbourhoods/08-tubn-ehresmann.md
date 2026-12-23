---
title: Fibrations
---

A submersion looks like a projection near each point of its source. Is it a projection near each point of its target? This asks for a product structure near a whole fibre, and a fibre can be large. Compact fibres are not enough either, since a piece of the source can be missing nearby. Properness is the right condition.

## Proper submersions

Recall that $p \colon E \to B$ is a [[proper-map|proper map]] if the preimage of each compact set is compact. A proper map to a manifold is closed: if $p(x_j) \to b$, the $x_j$ lie in the preimage of a compact set, so a subsequence converges to a point over $b$.

::: theorem thm:tubn-ehresmann (Fibration theorem of Ehresmann) {lean="none: Mathlib has fibre bundles, and no theorem on proper submersions"}
Let $B$ be a connected manifold without boundary, and let $E \neq \emptyset$ be a manifold with or without boundary. Let $p \colon E \to B$ be a smooth proper submersion whose restriction to $\partial E$ is also a submersion.

1. Each $b \in B$ has a neighbourhood $U$ and a diffeomorphism $\Psi \colon p^{-1}(b) \times U \to p^{-1}(U)$ with $p(\Psi(x, u)) = u$.
2. The map $p$ is onto. Its fibres are compact manifolds, with the boundary $p^{-1}(b) \cap \partial E$, and all of them are diffeomorphic.
:::

This is **Ehresmann's fibration theorem**. Part 1 says that $p$ is a smooth fibre bundle.

::: proof
*Fibres.* Let $F = p^{-1}(b)$. It is compact, and since $p$ and $p|_{\partial E}$ are submersions, it is a manifold with boundary $F \cap \partial E$, by @thm:trnv-preimage-boundary for the point $\{b\}$.

*Lifting the coordinate fields.* Let $O$ be a neighbourhood of $b$ that a chart identifies with $\mathbb{R}^m$, with $b = \mathbf{0}$. Let $\partial_1, \dots, \partial_m$ be the coordinate fields. We look for smooth fields $V_1, \dots, V_m$ on $p^{-1}(O)$ with
$$ dp(V_i) = \partial_i , \qquad V_i \text{ tangent to } \partial E \text{ at the points of } \partial E . $$ {#eq:tubn-lift}
Near an inner point $x$ of $E$ there are coordinates in which $p$ is a projection, and we take the coordinate fields. Near a point $x \in \partial E$ use a chart to a half-space with the last coordinate $s \geq 0$. The restriction $p|_{\partial E}$ is a submersion, so there are fields $W_i$ on $\partial E$ near $x$ with $dp(W_i) = \partial_i$. Extend them constant in $s$. Then $dp(W_i) = \sum_j A_{ij} \partial_j$ with a smooth matrix $A$ that is the identity for $s = 0$. So $A$ is invertible near $x$, and the fields $\sum_j (A^{-1})_{ij} W_j$ satisfy @eq:tubn-lift. Now add the local solutions with a partition of unity. A convex combination of solutions of @eq:tubn-lift is a solution.

*Flows.* Let $Q = (-1, 1)^m$, and let $\chi \colon \mathbb{R}^m \to [0, 1]$ be smooth with compact support and $\chi = 1$ on $Q$. The field $(\chi \circ p) V_i$, extended by zero to $E$, is zero outside the set $p^{-1}(\operatorname{supp} \chi)$, and this set is compact, since $p$ is proper. By @lem:tubn-time-flow it has a flow $\theta^i$ for all times. For $x \in p^{-1}(Q)$ the point $p(\theta^i_s(x))$ moves in the direction $\partial_i$ with speed $1$ as long as it is in $Q$. Define
$$ \Psi(x, u) = \theta^m_{u_m} \circ \dots \circ \theta^1_{u_1}(x) \qquad \text{for } x \in F, \ u \in Q . $$ {#eq:tubn-trivialization}
The point over $\mathbf{0}$ moves to a point over $(u_1, 0, \dots, 0)$, then to one over $(u_1, u_2, 0, \dots, 0)$, and so on. So $p(\Psi(x, u)) = u$. The map $\Psi$ is smooth, and
$$ y \mapsto \bigl( \theta^1_{-u_1} \circ \dots \circ \theta^m_{-u_m}(y), \ u \bigr) , \qquad u = p(y) , $$ {#eq:tubn-trivialization-inverse}
is a smooth inverse on $p^{-1}(Q)$. This proves part 1.

*Part 2.* The image $p(E)$ is open, since $p$ is a submersion, closed, since $p$ is proper, and not empty. So $p(E) = B$. By part 1 the set of $b'$ whose fibre is diffeomorphic to $F$ is open, and so is its complement. As $B$ is connected, the set is $B$.
:::

For a compact $E$ without boundary only one condition is left: each submersion to a connected manifold is a bundle. If $\dim E = \dim B$, the fibres are finite sets, and $p$ is a covering with finitely many sheets.

::: example ex:tubn-hopf-bundle (The Hopf map again)
The Hopf map $S^3 \to S^2$ is a submersion (@prop:sie-hopf-map), and $S^3$ is compact. So it is a bundle with the fibre $S^1$, without any computation. It is no product, since $S^3$ is simply connected and $S^2 \times S^1$ is not.
:::

## What can go wrong

::: example ex:tubn-not-proper (Without properness)
Let $E = \mathbb{R}^2 \setminus \{(0, 0)\}$ and $p(x, y) = x$. This is a submersion onto $\mathbb{R}$. The fibre over $0$ is a union of two half-lines, and each other fibre is a line. So the fibres are not all diffeomorphic, and $p$ is not a bundle near $0$. In the proof the lift of $\partial_1$ is $\partial/\partial x$, and its flow line from $(-1, 0)$ ends after time $1$ at the hole. No cut-off function of $x$ prevents this, since $p^{-1}([-1, 1])$ is not compact.
:::

::: example ex:tubn-annulus-projection (The condition on the boundary)
Let $E$ be the annulus $1 \leq x^2 + y^2 \leq 4$ in the plane, and $p(x, y) = x$, over the interval $B = (-2, 2)$. The map $p \colon p^{-1}(B) \to B$ is a proper submersion. For $|x| < 1$ the fibre has two components, and for $1 < |x| < 2$ it has one. The restriction of $p$ to the inner circle is no submersion at $(1, 0)$ and $(-1, 0)$, and exactly there the fibre changes. Over $(-1, 1)$ and over $(1, 2)$ the theorem applies.
:::

::: pitfall pit:tubn-critical (Critical points)
The theorem needs a submersion at each point of $E$. The map $z \mapsto z^2$ from $S^1$ to $S^1$ is a covering. The map $z \mapsto z^2$ of the Riemann sphere is proper and onto, but it is critical at $0$ and $\infty$, where the fibre is one point and not two. Remove the critical values and their preimages, and it becomes a bundle.
:::

A map $f \colon M \to \mathbb{R}$ on a closed manifold always has critical points, so it is never a bundle. But between two neighbouring critical values the theorem holds: over an open interval of regular values, $f$ is a bundle. It is even a product, since the flow of the lifted field runs over the whole interval. Chapter 6 starts from this fact and studies what happens at the critical values.

::: check chk:tubn-ehresmann
1. Which step of the proof fails for a proper submersion if we do not suppose that $p|_{\partial E}$ is a submersion?
2. Is there a submersion from $S^2$ to $S^1$? Use a lift to $\mathbb{R}$.
3. Let $p \colon E \to B$ be a proper submersion with $B$ connected and $\dim E = \dim B$, and let one fibre have one point. Show that $p$ is a diffeomorphism.
:::
