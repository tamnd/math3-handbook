---
title: Summary
---

- The cylinder $E_0$ and the Möbius band $E_1$ are line bundles over $S^1$. The cylinder has a section with no zero, and each section of the band has a zero (@ex:vbd-mobius-section). The tangent bundle $TS^1$ is the cylinder.
- A vector bundle of rank $k$ is a smooth map $\pi \colon E \to M$ whose fibres are vector spaces of dimension $k$, and which is a product over small open sets through local trivializations (@def:vbd-vector-bundle, @def:vbd-trivialization).
- Two trivializations differ by a transition function with values in $\mathrm{GL}(k, \mathbb{R})$ (@def:vbd-transition). The transition functions satisfy the cocycle condition, and each cocycle comes from a bundle (@thm:vbd-cocycle). The Möbius band comes from the cocycle $\pm 1$ on two arcs (@prop:vbd-mobius). For $TM$ the transition functions are the Jacobian matrices of the chart changes.
- A bundle homomorphism that is an isomorphism on each fibre is an isomorphism of bundles (@lem:vbd-fibrewise-iso).
- A local frame is a family of $k$ sections that is a basis of each fibre (@def:vbd-frame). A bundle is trivial exactly when it has a global frame (@thm:vbd-frame-trivial). The circle, the torus and $S^3$ are parallelizable (@prop:vbd-ts3-trivial), and $S^2$ is not (@thm:vbd-ts2-nontrivial).
- Whitney sums, duals, tensor products, Hom bundles and pullbacks are built fibre by fibre, with the matching operations on the transition functions (@def:vbd-whitney-sum, @def:vbd-pullback). Each bundle has a bundle metric @eq:vbd-bundle-metric. The bundle $TS^2 \oplus \varepsilon^1$ is trivial, though $TS^2$ is not (@prop:vbd-ts2-sum).
- The normal bundle of a submanifold of $\mathbb{R}^n$ is a subbundle with $TM \oplus NM$ trivial (@def:vbd-normal-bundle, @prop:vbd-normal-subbundle). The normal bundle of $S^2$ is trivial, and that of the core circle of a Möbius surface is the Möbius band (@ex:vbd-mobius-core).
- For a compact submanifold $M$ of $\mathbb{R}^n$ and small $\varepsilon$, the map $(p, v) \mapsto p + v$ is a diffeomorphism from the normal vectors of length less than $\varepsilon$ onto the $\varepsilon$-neighbourhood of $M$ (@thm:vbd-tubular). The tube round a closed curve in $\mathbb{R}^3$ is a solid torus.
- The tautological bundle $\gamma^1_n$ over $\mathbb{R}P^n$ has the line $[\mathbf{x}]$ as the fibre over $[\mathbf{x}]$ (@def:vbd-tautological). It is not trivial (@prop:vbd-tautological-nontrivial), and $\gamma^1_1$ is the Möbius band (@prop:vbd-tautological-mobius).
- A bundle over $S^2$ is glued from two products by a clutching function, a loop of invertible matrices on the equator (@def:vbd-clutching). The winding number of the first column does not change under deformation (@lem:vbd-winding-homotopy). The clutching function of $TS^2$ turns twice (@prop:vbd-clutching-degree), and this proves that $TS^2$ is not trivial.
- Each line bundle over $S^1$ is the cylinder or the Möbius band, told apart by the product of the signs of its transition functions (@thm:vbd-line-bundles-circle).
- By computer, the cocycle condition for $TS^2$ holds to about $10^{-14}$ at random points (@alg:vbd-cocycle), and a sum of angle steps finds the winding number $2$ of the clutching function of $TS^2$ (@alg:vbd-clutching).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $g_{\alpha\beta}$ | the transition function of two local trivializations of a vector bundle | @sec:vbd-definition |
| $\Gamma(E)$ | the vector space of the smooth sections of a vector bundle $E$ | @sec:vbd-sections |
| $\varepsilon^k$ | the trivial bundle $M \times \mathbb{R}^k$ | @sec:vbd-sections |
| $f^*E$ | the pullback of a vector bundle $E$ by a smooth map $f$ | @sec:vbd-constructions |
| $NM$ | the normal bundle of a submanifold $M$ of $\mathbb{R}^n$ | @sec:vbd-normal |
| $N_pM$ | the normal space of $M$ at $p$, the orthogonal complement of $T_pM$ | @sec:vbd-normal |
| $\gamma^1_n$ | the tautological line bundle over $\mathbb{R}P^n$ | @sec:vbd-tautological |
| $\gamma^k(\mathbb{R}^n)$ | the tautological bundle over the Grassmannian $\mathrm{Gr}(k, \mathbb{R}^n)$ | @sec:vbd-tautological |
| $E_c$ | the bundle over $S^2$ with the clutching function $c$ | @sec:vbd-clutching |
