---
title: Summary
---

- A sheaf of modules is coherent if it has finitely many generators near each point and if the relations between finitely many sections have the same property (@def:ochr-coherent). Generators at a point generate near it (@lem:ochr-near).
- The sheaf $\mathcal{O}$ and its powers $\mathcal{O}^p$ are coherent (@thm:ochr-oka). The proof divides by Weierstrass polynomials and solves a linear system with one variable fewer.
- If two of three sheaves in a short exact sequence are coherent, so is the third (@thm:ochr-serre). Kernels, images, cokernels, sums, intersections, tensor products, $\mathcal{H}om$, annihilators and $(\mathcal{F} : g)$ are coherent (@cor:ochr-calculus).
- The support of a coherent sheaf is analytic (@prop:ochr-support). Off an analytic set without interior points the sheaf is locally free (@prop:ochr-free).
- The ideal sheaf of an analytic set is coherent (@thm:ochr-cartan). So the singular points form an analytic set of smaller dimension (@thm:ochr-singular).
- A complex space has local models with the rings $\mathcal{O}/\mathcal{I}$, and nilpotent elements are allowed (@def:ochr-space).
- Direct images of coherent sheaves under finite maps are coherent, and their stalks are products over the fiber (@thm:ochr-finite). The number of a fiber is constant exactly if the direct image of $\mathcal{O}_X$ is locally free (@prop:ochr-count).
- A coherent sheaf has near each point a free resolution of length at most $n$ (@thm:ochr-syzygies, @cor:ochr-resolution).
- Stated without proof: @thm:ochr-grauert and @thm:ochr-cartan-serre.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{R}(s_1, \dots, s_p)$ | the sheaf of relations between the sections $s_1, \dots, s_p$ | @sec:ochr-coherent |
| $(\mathcal{F} : g)$ | the sheaf of the sections $s$ with $gs \in \mathcal{F}$ | @sec:ochr-calculus |
| $\mathcal{H}om(\mathcal{F}, \mathcal{G})$ | the sheaf of the homomorphisms from $\mathcal{F}$ to $\mathcal{G}$ | @sec:ochr-calculus |
| $\operatorname{Ann}(\mathcal{F})$ | the sheaf of the functions that annihilate $\mathcal{F}$ | @sec:ochr-calculus |
| $\mathcal{F}(x)$ | the fiber $\mathcal{F}_x/\mathfrak{m}_x\mathcal{F}_x$ of the sheaf $\mathcal{F}$ at $x$ | @sec:ochr-calculus |
| $\mathcal{I}_A$ | the ideal sheaf of the analytic set $A$ | @sec:ochr-cartan |
| $V(\mathcal{I})$ | the zero set of the sheaf of ideals $\mathcal{I}$ | @sec:ochr-cartan |
| $F^{\#}$ | the homomorphism $\mathcal{O}_Y \to F_\ast\mathcal{O}_X$ of a holomorphic map $F$ | @sec:ochr-spaces |
| $F_\ast\mathcal{F}$ | the direct image of $\mathcal{F}$ under $F$ | @sec:ochr-finite |
| $\nu(y)$ | the number of the fiber over $y$, with multiplicities | @sec:ochr-finite |
| $R^qF_\ast\mathcal{F}$ | the sheaf of the cohomology over the sets $F^{-1}(V)$ | @sec:ochr-grauert |
