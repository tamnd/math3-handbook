---
title: Beyond rigid motions
---

Hadwiger's theorem needs invariance under rotations. If we keep only translations, the space of continuous valuations becomes infinite dimensional, and no finite list describes it. Two results give its shape: a split into homogeneous parts, and a dense family of mixed volumes. We state both and prove neither. A third result moves Hadwiger's theorem from space to the sphere.

::: theorem thm:vltn-mcmullen (McMullen's decomposition) {lean="none: Mathlib has no valuations on convex bodies"}
Let $\mu$ be a continuous translation invariant valuation on $\mathcal{K}^n$. Then $\mu = \mu_0 + \dots + \mu_n$, where each $\mu_j$ is a continuous translation invariant valuation that is homogeneous of degree $j$.
:::

We do not prove this theorem here. McMullen proved it [@mcmullen1977], and we state it in the form of [@ludwig2023, Theorem 4.2]. For motion invariant valuations it follows from @thm:vltn-hadwiger, with $\mu_j = c_j V_j$. In degree $n$, a theorem of Hadwiger gives $\mu_n = c V_n$ on polytopes [@ludwig2023, Theorem 4.3], which we do not prove, and continuity gives it on all bodies. A valuation of degree $0$ is constant, since $\mu_0(K) = \mu_0(sK) \to \mu_0(\{0\})$ as $s \to 0$. The degree argument in Step 3 of the proof of @thm:vltn-kinematic is the same idea for a valuation that we already know to be a polynomial in $s$.

::: theorem thm:vltn-alesker (Alesker's density theorem) {lean="none: Mathlib has no valuations on convex bodies"}
Let $0 \le j \le n$. The linear combinations of the valuations $K \mapsto V(K[j], K_1, \dots, K_{n-j})$, with $K_1, \dots, K_{n-j} \in \mathcal{K}^n$, are dense in the space of continuous translation invariant valuations that are homogeneous of degree $j$. The norm is $\|\mu\| = \sup\{|\mu(K)| : K \in \mathcal{K}^n, K \subseteq B\}$.
:::

We do not prove this theorem here. Alesker proved it [@alesker2001], and we state it in the form of [@ludwig2023, Theorem 4.5]. It confirms a conjecture of McMullen. The proof rests on Alesker's irreducibility theorem. In the form of [@hofstaetterknoerr2025, Theorem 1.1], it says the following. Split the valuations of degree $j$ into even ones, with $\mu(-K) = \mu(K)$, and odd ones, with $\mu(-K) = -\mu(K)$. The group of invertible linear maps acts by $(g\mu)(K) = \mu(g^{-1}K)$. Then each nonzero invariant subspace of the even part, or of the odd part, is dense. Hofstätter and Knoerr give a new proof of this theorem in a preprint of October 2025, revised in November 2025 [@hofstaetterknoerr2025]. Mixed volumes span such an invariant subspace, and this is how irreducibility gives @thm:vltn-alesker [@hofstaetterknoerr2025, Section 1].

On the sphere, convex bodies become closed convex cones in $\mathbb{R}^n$, and rotations take the place of rigid motions. Each such cone $C$ has conic intrinsic volumes $v_0(C), \dots, v_n(C)$. A preprint of September 2026 by Lotz [@lotz2026, Theorem 1.1] states the spherical Hadwiger theorem as follows. Let $n \ge 2$. Every continuous valuation $\varphi$ on the closed convex cones, invariant under $SO(n)$, has the unique form $\varphi(C) = \sum_{i=0}^n \varphi(L_i) v_i(C)$, where $L_i$ is any linear subspace of dimension $i$. Lotz names Knoerr, and independently Wang and Wu, as the first to settle this conjecture of McMullen. His own proof cuts cones into orthoschemes with signs [@lotz2026, Section 1], which recalls the cuts of @sec:vltn-volume.

::: check chk:vltn-beyond

1. Write $\mu(K) = \operatorname{vol}(K + [0, e_1])$ on $\mathcal{K}^2$ as $\mu_0 + \mu_1 + \mu_2$, with $\mu_j$ homogeneous of degree $j$.
2. Is $K \mapsto V(K, [0, e_1])$ on $\mathcal{K}^2$ invariant under rotations? Is it even or odd?
3. Why does @thm:vltn-hadwiger not follow from @thm:vltn-alesker?
:::
