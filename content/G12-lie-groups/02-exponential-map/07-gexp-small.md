---
title: No small subgroups
---

The circle has many finite subgroups, but only $\{1\}$ stays near $1$. If $z = e^{i\theta}$ with $0 < |\theta| < 120^\circ$, then we double the angle until it is at least $120^\circ$. At that moment it is less than $240^\circ$, so the power of $z$ lies outside the arc $|\theta| < 120^\circ$. This argument works in each Lie group. A topological group is a **group with no small subgroups** if some neighborhood of $e$ contains no subgroup except $\{e\}$.

::: proposition prop:gexp-no-small-subgroups (Lie groups have no small subgroups) {lean="none: the proof needs the exponential map of a Lie group, which Mathlib does not have"}
Each Lie group is a group with no small subgroups.
:::

::: proof
Let $\exp$ be injective on the open ball $B_{2\rho}$ of $\mathfrak{g}$, and a homeomorphism from it onto an open set. Let $U = \exp B_\rho$, and let $g = \exp X \in U$ with $X \ne 0$. Take the largest integer $m \ge 0$ with $2^m |X| < \rho$. Then $\rho \le 2^{m + 1} |X| < 2\rho$. So $g^{2^{m + 1}} = \exp(2^{m + 1} X)$ is the image of a point of $B_{2\rho}$ outside $B_\rho$ (@fig:gexp-small), and it does not lie in $U$. So no subgroup inside $U$ contains $g$.
:::

::: figure fig:gexp-small {fig=g12-gexp-small width=0.75}
A neighborhood $U = \exp B_\rho$ in coordinates of the first kind. Doubling takes each element except $e$ out of $U$, and it lands in the ring between $B_\rho$ and $B_{2\rho}$, where $\exp$ is still injective.
:::

::: example ex:gexp-small-subgroups (Two compact groups with small subgroups)
1. Let $G = \prod_{k \ge 1} S^1$ with the [[product-topology|product topology]], a compact group. A neighborhood of $e$ puts a condition on finitely many factors only. So it contains the subgroup of all $(z_k)$ with $z_1 = \dots = z_N = 1$ for some $N$.
2. Let $G = \mathbb{Z}_p$ be the additive group of the [[p-adic-number|p-adic integers]] (@def:cmpl-p-adic-numbers). The balls $p^m \mathbb{Z}_p$ are subgroups, and they form a basis of the neighborhoods of $0$.

So neither group is a Lie group. The quotients by these small subgroups are Lie groups: $T^N$ and the finite group $\mathbb{Z}_p/p^m\mathbb{Z}_p$.
:::

## Hilbert's fifth problem

In 1900 Hilbert asked how far Lie's theory of groups of transformations can be built without the assumption that the functions are differentiable [@hilbert1902b]. For a group that acts on itself the question is: which topological groups are Lie groups?

::: theorem thm:gexp-gleason-yamabe (Gleason and Yamabe) {lean="none: the proof needs the structure theory of locally compact groups, which Mathlib does not have"}
Let $G$ be a locally compact Hausdorff topological group.

1. For each neighborhood $U$ of $e$ there are an open subgroup $G'$ of $G$ and a compact normal subgroup $K \subseteq U$ of $G'$ such that $G'/K$ is a Lie group.
2. If $G$ has a countable basis of its topology and no small subgroups, then $G$ is a Lie group.
3. If $G$ is a topological manifold, then $G$ is a Lie group.
:::

We state this theorem without proof. The proof is in [@tao2014, Chapter 5], and no later proof of this volume uses the theorem. Part 2 follows from part 1 and @thm:gexp-continuous-smooth. Choose $U$ without subgroups except $\{e\}$. Then $K = \{e\}$, and the open subgroup $G'$ is a Lie group. For $g \in G$ the conjugation by $g$ is a continuous homomorphism from the open subgroup $G' \cap g^{-1} G' g$ to $G'$, so it is smooth. So the charts of $G'$, moved to the cosets $gG'$, make $G$ a Lie group.

Two later results use such ideas, and we give them in words. A finite set $A$ in a group, with $e \in A$ and $A = A^{-1}$, is an approximate group if the products $ab$ with $a, b \in A$ are covered by a bounded number of translates of $A$. Breuillard, Green and Tao proved that such sets are, up to a bounded factor, built from finite groups and nilpotent groups [@breuillardgreentao2012]. Their proof passes to a limit that is a locally compact group, and there it uses the theorem of Gleason and Yamabe. Second, let a locally compact group act faithfully on a connected manifold of dimension $3$. Pardon proved that the group is a Lie group [@pardon2013]. For every dimension this is the conjecture of Hilbert and Smith. A preprint of OpenAI, dated September 23, 2026, claims a proof [@openai2026ab]. It is not refereed at the time of writing, and this chapter does not use it.

::: check chk:gexp-small
1. Does the closed arc $|\theta| \le 120^\circ$ of $S^1$ contain a subgroup other than $\{1\}$?
2. Is $\mathbb{Q}$ with the topology of $\mathbb{R}$ a group with no small subgroups? Is it locally compact?
3. Find for $G = \mathbb{Z}_p$ and the neighborhood $U = p^m \mathbb{Z}_p$ the groups $G'$ and $K$ of part 1 of @thm:gexp-gleason-yamabe.
:::
