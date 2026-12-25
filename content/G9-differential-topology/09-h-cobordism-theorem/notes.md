---
title: Notes
---

## History

Poincaré asked in 1904 whether a closed simply connected 3-manifold is the sphere [@poincare1904]. In the same paper he built the homology sphere of @ex:hcob-homology-sphere, which shows that homology is not enough. For more than fifty years nobody could answer the question in any dimension above $2$.

The trick with the disc is from 1944. Whitney used it to embed each $n$-manifold in $\mathbb{R}^{2n}$: he removed pairs of double points of an immersed manifold [@whitney1944]. In 1960 Smale found the proof for high dimensions. The first paper orders the critical points of a function by their indices and proves that a homotopy sphere of dimension at least $5$ is homeomorphic to the sphere [@smale1961]. The second one has the h-cobordism theorem and its consequences for discs and for the structure of manifolds [@smale1962]. At about the same time Stallings gave another proof for triangulated manifolds of dimension at least $7$ [@stallings1960], and Zeeman extended it to the dimensions $5$ and $6$ [@zeeman1961]. In their proofs a sphere is a union of two sets that can be engulfed by balls.

The two missing dimensions took longer. Freedman proved the topological conjecture in dimension $4$ in 1982 [@freedman1982]. Donaldson showed a few years later that the h-cobordism theorem is false for smooth 4-manifolds [@donaldson1987]. Perelman proved the conjecture in dimension $3$ with the Ricci flow [@perelman2002]. The question whether each homotopy sphere of dimension $4$ is diffeomorphic to $S^4$ is open. A preprint of December 2026, which has not been refereed, claims that some are not [@openai2026k].

The case of a fundamental group that is not trivial began with Milnor's example of 1961 [@milnor1961b]. Barden, Mazur and Stallings found the s-cobordism theorem independently, and Kervaire's paper has their names in its title [@kervaire1965].

## Where it goes

Chapter 10 builds homotopy spheres of dimension $7$ that are not diffeomorphic to $S^7$. By @thm:hcob-poincare each of them is two discs with a gluing map, and by @cor:hcob-diffeomorphic they form a group with the h-cobordism as equivalence relation. There you also meet the products $\Sigma \times \mathbb{R}$.

Mathlib [@mathlib2026] states the generalized Poincaré conjecture as a wanted result: for topological manifolds in all dimensions, and for smooth manifolds in dimension $3$. The proofs are missing. It has no handles and no cobordisms, so the theorem of this chapter cannot be stated there with little effort. The solution of @exr:hcob-lean-matrices proves the algebraic part for matrices of size $2$.

## Other books

Milnor's lectures [@milnor1965b] are the classical source. He works with functions and gradient-like fields. His Sections 5 and 6 have the two cancellation theorems, and Section 7 has the change of basis. Section 8 treats the indices $0$ and $1$, and Section 9 has the theorem with its consequences. Kosinski [@kosinski1993, Chapters 6 to 8] uses handles as we do and treats manifolds with boundary at the same time. For torsion and the s-cobordism theorem read Milnor's survey [@milnor1966].
