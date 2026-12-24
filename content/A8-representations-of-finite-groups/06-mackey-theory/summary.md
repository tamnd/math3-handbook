---
title: Summary
---

- The double cosets $HgK$ partition $G$, and $|HgK| = |H|\,|K|/|H \cap gKg^{-1}|$ (@def:mck-double-coset, @prop:mck-double-coset-size).
- Mackey formula: $\operatorname{Res}_K\operatorname{Ind}_H\psi = \sum_{s}\operatorname{Ind}_{K_s}^K\operatorname{Res}_{K_s}{}^s\psi$ over $K \backslash G / H$, with $K_s = K \cap sHs^{-1}$ (@thm:mck-formula, @cor:mck-intertwining).
- $\operatorname{Ind}\psi$ is irreducible exactly when $\psi$ is irreducible and ${}^s\psi$, $\psi$ are disjoint on $H_s$ for $s \notin H$. For $H$ normal, ${}^s\psi \ne \psi$ (@thm:mck-criterion, @prop:mck-normal-criterion).
- Clifford: $\operatorname{Res}_N\chi = e(\theta_1 + \dots + \theta_t)$ with $t = [G : I_G(\theta)]$, and induction from $I_G(\theta)$ is a bijection on the characters over $\theta$ (@thm:mck-clifford, @prop:mck-clifford-correspondence, @cor:mck-index-two).
- For $A \rtimes H$ with $A$ abelian, the irreducible characters come from orbits on $\hat A$ and little groups (@thm:mck-little-group, @prop:mck-affine-group).
- $\mathrm{GL}_2$ over a field with $q$ elements has $q - 1$ characters of each degree $1$ and $q$, $(q - 1)(q - 2)/2$ of degree $q + 1$, and $q(q - 1)/2$ cuspidal ones of degree $q - 1$ (@thm:mck-principal-series, @thm:mck-gl2-degrees).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $H \backslash G / K$ | the set of the double cosets HgK | @sec:mck-opening |
| ${}^s\psi$ | the conjugate of $\psi$ by $s$, a class function on $sHs^{-1}$ | @sec:mck-formula |
| $K_s$ | the intersection of $K$ and $sHs^{-1}$ | @sec:mck-formula |
| $I_G(\theta)$ | the inertia group of a character $\theta$ of a normal subgroup | @sec:mck-clifford |
| $\operatorname{Irr}(G \mid \theta)$ | the irreducible characters of $G$ over $\theta$ | @sec:mck-clifford |
| $\operatorname{Aff}(F)$ | the affine group of the maps $x \mapsto ax + b$ of a finite field | @sec:mck-little-group |
| $\mathrm{St}$ | the Steinberg character of GL2 over a finite field | @sec:mck-gl2 |
| $W(\alpha, \beta)$ | the principal series character induced from $B$ | @sec:mck-gl2 |
