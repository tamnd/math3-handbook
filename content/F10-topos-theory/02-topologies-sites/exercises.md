---
title: Exercises
---

::: exercise exr:gtop-one-point {level=1}
List all topologies on the poset with one element, and the sheaves for each of them.
:::

::: exercise exr:gtop-all-cover {level=1}
Let every sieve cover in a small category $\mathcal{C}$. Show that the sheaves are the presheaves with exactly one element at each stage, and that any two of them are isomorphic.
:::

::: exercise exr:gtop-graph-sieve {level=1}
In the category $\mathbb{G}$ of graphs, find the sieve on $E$ that the family $(s, 1_E)$ generates, and the sieve that $(s, t)$ generates. Which arrows into $E$ does each leave out?
:::

::: exercise exr:gtop-group-atomic {level=1}
Let $\mathcal{C}$ be a groupoid. Show that $\mathcal{C}$ satisfies the condition on squares, that each nonempty sieve is maximal, and that the atomic topology on $\mathcal{C}$ is the trivial one.
:::

::: exercise exr:gtop-chain-three {level=2}
Find the eight topologies on the chain $[3]$ directly from the three axioms, without @thm:gtop-finite-poset. Then match each with its subset $X$.
:::

::: exercise exr:gtop-graph-topologies {level=2}
Prove that the category $\mathbb{G}$ of graphs has exactly the four topologies of the table in Section 2.6, and check the column of sheaves.
:::

::: exercise exr:gtop-idempotent {level=2}
Show that the monoid $\{1, e\}$ with $ee = e$ has exactly three topologies, and find the sheaves for each.
:::

::: exercise exr:gtop-plane-bases {level=2}
On $\mathsf{Open}(\mathbb{R}^2)$, let $K_1(U)$ be the families of open disks in $U$ with union $U$, together with the family $(U)$. Let $K_2(U)$ be the same with open squares in place of disks. Show that $K_1$ and $K_2$ are bases, and that both generate the open cover topology.
:::

::: exercise exr:gtop-slice {level=2}
Let $J$ be a topology on $\mathcal{C}$, and let $c$ be an object. An arrow into $(d, f)$ in the slice $\mathcal{C}/c$ is an arrow $g$ into $d$ in $\mathcal{C}$, so sieves on $(d, f)$ are sieves on $d$. Let $J_c(d, f) = J(d)$. Show that $J_c$ is a topology on $\mathcal{C}/c$. Show that it is subcanonical if $J$ is the canonical topology of $\mathcal{C}$.
:::

::: exercise exr:gtop-finite-joins {level=2}
Let $L$ be a distributive lattice with a least element. Let a sieve $S$ on $a$ cover if $S$ contains finitely many elements with the join $a$. Show that this is a topology on $L$. Show that it is the join topology of @prop:gtop-join-topology when $L$ is finite, and that it is not for $L = \mathsf{Open}(\mathbb{R})$.
:::

::: exercise exr:gtop-bounded {level=2}
For $U \in \mathsf{Open}(\mathbb{R})$ let $B(U)$ be the set of bounded continuous functions $U \to \mathbb{R}$. Show that $B$ is separated for the open cover topology and that it is not a sheaf.
:::

::: exercise exr:gtop-units {level=2}
Let $U(R)$ be the set of the units of a ring $R$ in $\mathsf{CRing}_{\mathrm{fp}}$. Show that $U$ is a representable presheaf on the Zariski site, with the object $\mathbb{Z}[x_1, x_2]/(x_1 x_2 - 1)$, and conclude that $U$ is a sheaf. Compare with @prop:yon-ring-units.
:::

::: exercise exr:gtop-idempotent-ring {level=2}
Let $e$ be an idempotent of a ring $R$. Show that $R[1/e]$ and $R[1/(1-e)]$ cover $R$, and that the ring $R[1/(e(1-e))]$ is zero. Deduce from @lem:gtop-zariski-glue that $R \cong R[1/e] \times R[1/(1-e)]$.
:::

::: exercise exr:gtop-lean-intersection {level=2 lean=true}
In Lean with Mathlib, prove that the intersection of two covering sieves covers. Use the axioms `GrothendieckTopology.transitive` and `GrothendieckTopology.pullback_stable` and lemmas of Mathlib on sieves, but not `GrothendieckTopology.intersection_covering`.
:::

::: exercise exr:gtop-omega {level=3}
Let $P$ be the set of the natural numbers with the reversed order, so that ${\downarrow} n = \{m : m \ge n\}$. Show that the nonempty sieves form a topology on $P$, and that it is not $J_X$ for any $X \subseteq P$. Find a second topology that is not a $J_X$.
:::

::: exercise exr:gtop-frame-iff {level=3}
Let $L$ be a complete lattice. Show that the sieves $S$ on $a$ with $\bigvee S = a$ form a topology on $L$ if and only if $L$ is a frame. Find the step of @prop:gtop-join-topology that fails for the lattice $M_3$ of @ex:gtop-frames.
:::

::: exercise exr:gtop-finset {level=3}
Let $\mathsf{FinSet}$ be the category of the finite subsets of a countably infinite set, with all maps. Show that a sieve covers $c$ in the canonical topology if and only if its members are jointly surjective onto $c$.
:::

::: exercise exr:gtop-frame-of-topologies {level=4 source=johnstone2002}
Show that the topologies on a small category $\mathcal{C}$ form a frame. By @prop:gtop-lattice they form a complete lattice. Follow these steps.

1. Let $J$ and $J_k$, for $k \in K$, be topologies, and let $L = \bigvee_k (J \wedge J_k)$. Show that $L \le J \wedge \bigvee_k J_k$ holds in each complete lattice, so that it remains to show $J \wedge \bigvee_k J_k \le L$.
2. Let $Q(c)$ be the set of the sieves $S$ on $c$ such that $f^* S \cup T \in L(d)$ for each arrow $f \colon d \to c$ and each $T \in J(d)$. Show that $Q$ is a topology and that $J_k \le Q$ for each $k$.
3. Conclude that each $S \in J(c)$ with $S \in \bigl(\bigvee_k J_k\bigr)(c)$ is in $L(c)$.
:::

## Talk about it

1. *Teach it.* Explain to a friend who knows open covers why a sieve, and not a family, is the right notion of a cover. Use the example of two families with the same sieve.
2. In Section 2.6 a larger topology has fewer sheaves. Is this a loss or a gain? Discuss with the examples of graphs and of $\mathsf{FinInj}$.
3. Project: extend the package `examples/F10/sites` to count the topologies on all monoids with three elements, and find which of them are atomic.
