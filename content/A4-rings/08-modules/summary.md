---
title: Summary
---

- A module over a commutative ring $R$ is an abelian group with a product by the elements of $R$ that obeys the rules of a vector space (@def:modh-module). Vector spaces are the modules over a field, abelian groups are the modules over $\mathbb{Z}$, and an operator $T$ on $V$ makes $V$ a module $V_T$ over $F[x]$. A module homomorphism preserves sums and products by scalars (@def:modh-homomorphism).
- A submodule is a subgroup closed under the scalars, and the quotient $M/N$ is again a module (@def:modh-submodule, @def:modh-quotient). The submodules of $V_T$ are the $T$-invariant subspaces. The isomorphism theorems hold for modules in the same form as for groups and rings (@thm:modh-isomorphism-theorems).
- $\operatorname{Hom}_R(M, N)$ is an $R$-module, and $\operatorname{Hom}_R(R, M) \cong M$ (@prop:modh-hom-from-r). A homomorphism has a kernel, an image and a cokernel. Over $\mathbb{Z}$, $\operatorname{Hom}(\mathbb{Z}/m, \mathbb{Z}/n) \cong \mathbb{Z}/\gcd(m, n)$ (@prop:modh-hom-cyclic).
- $M = N \oplus K$ exactly when $N \cap K = 0$ and $N + K = M$ (@prop:modh-internal). A submodule is a direct summand exactly when some homomorphism $M \to N$ fixes $N$ (@prop:modh-summand). Over $\mathbb{Z}$ a submodule need not have a complement: $2\mathbb{Z}$ has none in $\mathbb{Z}$.
- A free module has a basis, and a homomorphism out of it may send the basis anywhere (@thm:modh-free-universal). Every module is a quotient of a free module (@prop:modh-quotient-of-free). Over a nonzero commutative ring, $R^m \cong R^n$ only when $m = n$ (@thm:modh-rank). A matrix over $R$ is invertible exactly when its determinant is a unit. $\mathbb{Z}/n$ and $\mathbb{Q}$ are not free over $\mathbb{Z}$ (@prop:modh-q-not-free).
- A short exact sequence $0 \to N \to M \to P \to 0$ splits exactly when $M \cong N \oplus P$ compatibly with the maps (@thm:modh-split). Every short exact sequence that ends in a free module splits (@prop:modh-free-splits). The sequence $0 \to \mathbb{Z}/2 \to \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$ does not.
- $Rm \cong R/\operatorname{Ann}(m)$ (@prop:modh-cyclic). Over a domain the torsion elements form a submodule, and $M/M_{\mathrm{tors}}$ is torsion-free (@prop:modh-torsion-submodule).
- A matrix $A$ presents the module $R^n / AR^k$ (@def:modh-presentation). Equivalent matrices present isomorphic modules, and $xI - A$ presents $V_A$ over $F[x]$. Over $\mathbb{Z}$ a column reduction to echelon form gives the order of $\mathbb{Z}^n / A\mathbb{Z}^k$ as the product of the pivots, and $|\det A|$ for a square matrix (@alg:modh-quotient-order, @prop:modh-quotient-order).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $V_T$ | the module over $F[x]$ of an operator $T$ on $V$ | @sec:modh-modules |
| $\operatorname{Hom}_R(M, N)$ | the module of the homomorphisms from $M$ to $N$ | @sec:modh-homomorphisms |
| $\operatorname{coker} \varphi$ | the cokernel of $\varphi$, the quotient of its target by its image | @sec:modh-homomorphisms |
| $M \oplus N$ | the direct sum of two modules | @sec:modh-direct-sums |
| $\operatorname{Ann}(m)$ | the annihilator of $m$, the scalars $r$ with $rm = 0$ | @sec:modh-torsion |
| $M_{\mathrm{tors}}$ | the torsion submodule of a module over a domain | @sec:modh-torsion |
