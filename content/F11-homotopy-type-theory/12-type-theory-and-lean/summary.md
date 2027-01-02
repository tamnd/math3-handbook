---
title: Summary
---

- In Lean the equality `a = b` is a proposition, and the kernel identifies any two proofs of a proposition. So every type of Lean is a set for `Eq`, and the proof is `rfl` (@prop:hlea-sets).
- An identity type `Ident` of your own in `Type` has the same defect. A proof of `a = b` may be eliminated into data, and this gives a map back from `Eq` to `Ident` (@prop:hlea-own-identity).
- Read in Lean, univalence, $\Omega(S^1) \simeq \mathbb{Z}$ and "isomorphic groups are equal in as many ways as there are isomorphisms" are false. Hedberg's theorem and the theorem of Freudenthal are true and say nothing. Function extensionality and "contractible fibers give an equivalence" are true and useful (@fig:hlea-status).
- A type of Lean with the universal property of the circle has one element. The proof uses only the uniqueness half of the property, for the type itself (@prop:hlea-circle-collapse). The set-level suspension of a type with an element has one element, and that of an empty type has two (@prop:hlea-suspension-collapse).
- Each algebraic structure given by operations and equations moves along an `Equiv`, in exactly one way (@prop:hlea-transport). The operations must be written out for each structure. Univalence moves every property at once.
- A simplicial set has simplices in each dimension, with maps for all order-preserving $\theta : [m] \to [n]$. A Kan complex fills every horn $\Lambda^n_k$ (@def:hlea-simplicial-set). The nerve of a category has the chains of $n$ arrows as its $n$-simplices (@def:hlea-nerve, @lem:hlea-nerve-edges).
- The nerve of a groupoid is a Kan complex, and for $n \ge 2$ each horn has exactly one filler (@thm:hlea-nerve-kan). Inverses are needed only for the outer horns in dimensions 2 and 3.
- Mathlib has the fundamental group of the circle and the homotopy groups of spaces. In December 2026 we found no Hopf fibration, no long exact sequence and no theorem of Freudenthal in it (@sec:hlea-classical).
- A checker with based path induction and no proof irrelevance rejects the usual term for axiom K, since its motive is not a type (@sec:hlea-checker). That no other term proves K is the theorem of Hofmann and Streicher.
- The axioms sort the theorems of this volume. In this book each theorem that finds a loop different from $\mathrm{refl}$ uses univalence (@fig:hlea-volume).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Phi_B$ | the map $f \mapsto (f(\mathrm{base}), \mathrm{ap}_f(\mathrm{loop}))$ from $C \to B$ to the pairs $(b, p)$ with $p : b = b$ | @sec:hlea-collapse |
| $[n]$ | the ordered set $\{0, 1, \ldots, n\}$ | @sec:hlea-groupoids |
| $X_n$, $\theta^*$ | the $n$-simplices of a simplicial set, and the map $X_n \to X_m$ of $\theta : [m] \to [n]$ | @sec:hlea-groupoids |
| $d_i$, $s_i$ | the face that leaves out the vertex $i$, and the degeneracy that repeats it | @sec:hlea-groupoids |
| $\Lambda^n_k$ | a horn: the faces $x_i$ with $i \ne k$ of an $n$-simplex, with their common faces equal | @sec:hlea-groupoids |
| $N(\mathcal{C})$ | the nerve of the category $\mathcal{C}$ | @sec:hlea-groupoids |
