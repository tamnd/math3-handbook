---
title: What comes next
---

On other manifolds there are no global coordinates $x$ and $y$. Floer used the action on the space of all contractible loops in $M$ instead. The theory is the subject of the volume G36 on Floer theory.

## What changes

Each step of our proof has a partner in the theory of Floer.

| On the torus | On a closed manifold $M$ |
| --- | --- |
| the space $X_N$ of broken paths | the space of contractible loops in $M$, of infinite dimension |
| the discrete action $\mathcal{A}$ | the action, the integral of $\omega$ over a disc with the loop as boundary minus the integral of $H_t$ |
| the index $n(N - 1) + q$ | a difference of indices, since both parts of the quadratic form have infinite dimension |
| a line of the gradient flow | a map of a cylinder to $M$ that solves an equation like that of the holomorphic curves in Chapter 9 |
| the cohomology of $(X^b, X^a)$ | a homology made from the closed orbits and the cylinders between them |

The gradient of the action has no flow on the loops, but its single lines make sense as cylinders. Compactness is the hard point. Spheres can split off from a sequence of cylinders, as in Chapter 9. The early theorems exclude them by a hypothesis on $\pi_2$ or control them.

::: theorem thm:genf-floer (Floer) {lean="none: Mathlib has no symplectic manifolds"}
1. Let $L$ be a closed Lagrangian submanifold of a closed symplectic manifold $P$ with $\pi_2(P, L) = 0$. If $\varphi \in \operatorname{Ham}(P)$ and $\varphi(L)$ is transversal to $L$, then they have at least $\sum_i \dim H^i(L; \mathbb{F}_2)$ common points.
2. Let $(M, \omega)$ be a closed symplectic manifold whose class $[\omega]$ is a positive real multiple of the first Chern class of $TM$. If all contractible fixed points of $\varphi \in \operatorname{Ham}(M)$ are nondegenerate, then there are at least $\sum_i \dim H^i(M; \mathbb{F}_2)$ of them.
:::

We state this theorem and do not prove it. Part 1 is in [@floer1988] and part 2 in [@floer1989].

## Two conjectures at the end of 2026

As of December 2026 the state of two questions of this volume is as follows.

| Question | Proved | Claimed in preprints, not refereed |
| --- | --- | --- |
| Arnold's conjecture | (b) over $\mathbb{Q}$ (@thm:genf-arnold-betti); (A) if $\pi_2(M) = 0$ | a stronger bound that sees torsion [@baixu2022]; counterexamples to (A), (B) and (a), listed in @sec:genf-arnold |
| Nearby Lagrangian conjecture (@sec:lagr-exact) | some cases, among them $T^*S^2$ and $T^*T^2$ | a counterexample in $T^*(S^9 \times S^{N - 1})$ for some large even $N$ [@openai2026ca]; a proof for the Klein bottle [@gaowuyuan2026] |

For the strong form (B) no refereed work settles the general case. The preprint [@openai2026ce] claims a counterexample in dimension $12$.

::: check chk:genf-next
1. Which row of the first table replaces the broken paths? Why is no number $N$ needed there?
2. Show that part 2 of @thm:genf-floer does not apply to $T^{2n}$.
3. Apply part 1 to the diagonal of $T^{2n} \times T^{2n}$ with the form $\omega \oplus (-\omega)$ and the map $\mathrm{id} \times \varphi$. Which theorem of this chapter follows?
:::
