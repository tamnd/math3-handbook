---
title: The statement
---

::: definition def:hcob-h-cobordism (The h-cobordism) {lean="none: Mathlib has no cobordism relation"}
Let $W$ be a [[cobordism|cobordism]] from $V$ to $V'$: a compact manifold with $\partial W = V \sqcup V'$. It is an **h-cobordism** if the inclusions $V \to W$ and $V' \to W$ are homotopy equivalences. If there is one, then $V$ and $V'$ are *h-cobordant*.
:::

The letter h stands for homotopy. As before $n$ is the dimension of $W$, so $V$ and $V'$ have the dimension $n - 1$. A cylinder is an h-cobordism. If $V = \emptyset$, then an h-cobordism $W$ is empty, and so is $V'$. We leave this case out. A *simply connected* space is not empty and path connected, by definition.

For an h-cobordism $H_*(W, V) = 0$ and $H_*(W, V') = 0$, by the exact sequence of the pair (@prop:exc-pair-sequence). This is the condition that we can compute. With trivial fundamental groups it is equivalent to the definition.

::: proposition prop:hcob-homology-form (Homology is enough) {lean="none: Mathlib has no relative homology of a pair of manifolds"}
Let $W$ be a compact manifold with $\partial W = V \sqcup V'$, and let $W$, $V$ and $V'$ be simply connected. Then the following are equivalent.

1. $W$ is an h-cobordism.
2. $H_*(W, V) = 0$.
3. $H_*(W, V') = 0$.
:::

That 1 implies 2 and 3 is said above. That 2 and 3 are equivalent is @exr:hcob-other-side. The step from 2 and 3 back to 1 is a theorem of Whitehead that we do not prove. A map between simply connected spaces that are homotopy equivalent to CW complexes is a homotopy equivalence if it induces isomorphisms on all homology groups [@hatcher2002, Section 4.2; @whitehead1949]. We use it only for the word "h-cobordism". The next theorem has the hypothesis on homology, and its proof does not need the theorem of Whitehead.

::: theorem thm:hcob-h-cobordism (Smale) {lean="none: Mathlib has no handle decompositions"}
Let $W$ be a compact manifold of dimension $n \geq 6$ with $\partial W = V \sqcup V'$. Let $W$, $V$ and $V'$ be simply connected, and let $H_*(W, V; \mathbb{Z}) = 0$. Then there is a diffeomorphism
$$ W \to V \times [0, 1] $$ {#eq:hcob-cylinder}
that maps each $x \in V$ to $(x, 0)$. In particular $V'$ is diffeomorphic to $V$.
:::

This is the **h-cobordism theorem** of Smale [@smale1962]. The proof takes the next four sections and ends in @sec:hcob-matrix. The following table says where each hypothesis is used. Come back to it when you have read the proof.

| Hypothesis | Where it is used | What it gives |
| --- | --- | --- |
| $W$ is compact | @cor:hndl-existence | finitely many handles |
| $W$, $V$ and $V'$ are connected | @prop:hndl-one-zero-handle | no handles of index $0$ and $n$ |
| $\pi_1(W) = 1$ | @prop:hcob-index-0-1 | 1-handles are traded for 3-handles |
| $\pi_1(V) = 1$ | @lem:hcob-levels | the complement of a belt sphere is simply connected, so there are Whitney discs |
| $\pi_1(V') = 1$ | the same from above | the last two indices |
| $H_*(W, V) = 0$ | @thm:hcob-basis | the matrices become identity matrices |
| $n \geq 6$ | @thm:hcob-second-cancellation | a level of dimension at least $5$, and room for the indices $2$ and $3$ |

What if one hypothesis is missing? For $H_*(W, V) \neq 0$ the conclusion is false, since a cylinder has the relative homology $0$. For the fundamental groups there are counterexamples in @sec:hcob-spheres and @sec:hcob-limits. In dimension $5$ the theorem is false for smooth manifolds.

::: pitfall pit:hcob-only-ends (Equal ends are not enough)
It is not enough that $V$ and $V'$ are diffeomorphic. Take $S^5 \times [0, 1]$ and the connected sum with $S^3 \times S^3$. It is a cobordism from $S^5$ to $S^5$, simply connected with simply connected ends. But $H_3(W, V) = \mathbb{Z}^2$, and $W$ is no cylinder.
:::

::: check chk:hcob-statement
1. Let $V$ be simply connected and $W = V \times [0, 1]$. Check each hypothesis of @thm:hcob-h-cobordism.
2. Is $D^n$ without an open ball in its interior an h-cobordism? From what to what?
3. Which row of the table would you need for a cobordism whose ends $V$ and $V'$ have two components each?
:::
