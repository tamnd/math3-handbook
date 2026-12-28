---
title: Summary
---

- A Stein manifold is holomorphically convex, and its functions separate points and give coordinates (@def:stei-stein). Domains of holomorphy, closed submanifolds of $\mathbb{C}^N$ and products are examples (@prop:stei-examples). Compact manifolds of positive dimension are not Stein.
- A Stein manifold is a union of polyhedra, and each of them is a closed submanifold near a box (@prop:stei-polyhedra).
- Sheaves of modules over the smooth functions have no cohomology in positive degrees (@lem:stei-fine). So $\bar\partial$ computes $H^q(X, \Omega^p)$ (@thm:stei-dolbeault). On pseudoconvex open sets $H^q(\Omega, \mathcal{O}) = 0$ for $q \ge 1$ (@cor:stei-vanishing).
- An invertible holomorphic matrix near $K' \cap K''$ is a product $c'c''$ (@lem:stei-cartan). The proof splits a sum and repeats the step, and the error is squared each time.
- On a Stein manifold each coherent sheaf has $H^q = 0$ for $q \ge 1$, and its global sections generate the stalks (@thm:stei-b). First this is proved near boxes (@thm:stei-box).
- Functions extend from analytic sets (@cor:stei-extension), and if functions have no common zeros, then $1$ is a combination of them (@cor:stei-division). Coefficients exist near suitable compact sets (@cor:stei-compact).
- Line bundles are classified by $H^2(X, \mathbb{Z})$ (@thm:stei-picard). So the second Cousin problem has only a topological obstruction.
- $H^q(X, \mathbb{C}) = 0$ for $q > \dim X$ (@cor:stei-topology). If $H^1(X, \mathcal{I}) = 0$ for all coherent ideals, then $X$ is Stein (@thm:stei-serre).
- Stated without proof: @thm:stei-embedding, @thm:stei-grauert, @thm:stei-surfaces and @thm:stei-bundles.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{E}^{p, q}$ | the sheaf of the smooth forms of type $(p, q)$ | @sec:stei-manifolds |
| $\Omega^p$ | the sheaf of the holomorphic forms of degree $p$ | @sec:stei-manifolds |
| $\hat K_X$ | the holomorphically convex hull of a compact set $K$ in a complex manifold $X$ | @sec:stei-stein |
| $Q$ | the closed square $\lvert\operatorname{Re}\zeta\rvert \le 1$, $\lvert\operatorname{Im}\zeta\rvert \le 1$ in $\mathbb{C}$ | @sec:stei-stein |
| $P_\nu$, $K_\nu$ | the open and the compact polyhedra that exhaust a Stein manifold | @sec:stei-stein |
| $H^{p, q}(X)$ | the Dolbeault cohomology of $X$, the $\bar\partial$-closed forms of type $(p, q)$ modulo the exact ones | @sec:stei-dolbeault |
| $N_r(K)$ | the open box around a closed box $K$ with sides that are longer by $r$ in both directions | @sec:stei-matrices |
| $H^q(K, \mathcal{F})$ | the colimit of the groups $H^q(U, \mathcal{F})$ over the open sets $U \supseteq K$ | @sec:stei-box |
| $\lvert s\rvert_\nu$ | the size of a section $s$ near $K_\nu$, by its coefficients for fixed generators | @sec:stei-theorem-b |
| $\mathcal{O}^\ast$ | the sheaf of the holomorphic functions without zeros | @sec:stei-consequences |
