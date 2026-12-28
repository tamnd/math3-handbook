---
title: Duality for a morphism
---

## What stays the same for families

The dualizing sheaf belongs to a scheme over a field. In families the field becomes a scheme $S$, and $X \to \operatorname{Spec} k$ becomes a proper morphism $f : X \to S$. We state the general theorem, the **Grothendieck duality** theorem, without proof. It lives in derived categories. For a scheme $X$ let $D_{qc}(X)$ be the category of the complexes of $\mathcal{O}_X$-modules with quasi-coherent cohomology sheaves, in which quasi-isomorphisms are inverted. The exponent $+$ or $-$ means that the cohomology is $0$ in all low or in all high degrees. The letters $R$ and $L$ mark derived functors.

::: theorem thm:sdua-grothendieck (Grothendieck duality, stated) {lean="none: not in Mathlib at the pinned version"}
Let $S$ be a Noetherian scheme, let $X$ and $Y$ be separated schemes of finite type over $S$, and let $f : X \to Y$ be a proper morphism over $S$.

1. The functor $Rf_\ast : D_{qc}(X) \to D_{qc}(Y)$ has a right adjoint. On $D^+_{qc}(Y)$ we write $f^!$ for it.
2. For $\mathcal{K} \in D^-_{qc}(X)$ with coherent cohomology sheaves and $\mathcal{M} \in D^+_{qc}(Y)$ there is an isomorphism $Rf_\ast R\mathcal{H}om(\mathcal{K}, f^!\mathcal{M}) \cong R\mathcal{H}om(Rf_\ast\mathcal{K}, \mathcal{M})$.
3. If $f$ is finite, then $f_\ast f^!\mathcal{M} = R\mathcal{H}om(f_\ast\mathcal{O}_X, \mathcal{M})$. If $f$ is smooth of relative dimension $d$, then $f^!\mathcal{M} \cong f^\ast\mathcal{M} \otimes \omega_{X/Y}[d]$, where $[d]$ shifts a complex by $d$ places to the left.
:::

The theorem is due to Grothendieck. The first full account is in [@hartshorne1966]. The form above is in the Stacks project [@stacksproject2026], Tag 0A9E for part 1 and Tag 0AU3 for the rest.

For $Y = \operatorname{Spec} k$ and $\mathcal{M} = k$ the complex $f^!k$ replaces the dualizing sheaf. If $X$ is Cohen-Macaulay with all components of dimension $n$, it is $\omega^\circ_X[n]$, and part 2 is @thm:sdua-duality. For the two planes of Section 5.1 it has two cohomology sheaves: $\omega_{Y_1} \oplus \omega_{Y_2}$ in degree $-2$ and $k(P)$ in degree $-1$. They are the two sheaves in @eq:sdua-planes-omega. So with complexes every projective scheme has a duality in all degrees. Part 3 for finite $f$ is @prop:sdua-finite, now in all degrees.

What this volume uses is only what it proves. The later chapters use the duality theorem for smooth projective curves and surfaces over a field, the trace by residues, and @prop:sdua-finite.

::: check chk:sdua-grothendieck

1. Let $f : X \to \operatorname{Spec} k$ be smooth and projective of relative dimension $n$. Take $\mathcal{K} = \mathcal{E}$ locally free in part 2, and read off the duality of @cor:sdua-smooth.
2. Let $X \subseteq P = \mathbb{P}^N_k$ be a closed subscheme of dimension $n$ with the inclusion $i$. Use $(gi)^! = i^!g^!$ for $g : P \to \operatorname{Spec} k$ to find the cohomology sheaves of $(gi)^!k$.
:::
