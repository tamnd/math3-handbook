---
title: Summary
---

- An affine group scheme is a functor $R \mapsto G(R)$ with a commutative Hopf algebra $\mathcal{O}(G)$. The classical groups, $\mu_n$, $\alpha_p$ and the constant groups have the Hopf algebras of @prop:agsc-examples.
- The kernel of a homomorphism is a closed subgroup scheme (@prop:agsc-kernel). The Frobenius kernels $G_{(r)}$ are finite, have one point over every field, and $\mathcal{O}(\mathrm{GL}_{n,(r)})$ has dimension $p^{rn^2}$ (@prop:agsc-frobenius-kernel).
- Every finite-dimensional representation lies in a sum of copies of the regular one (@prop:agsc-regular). Every closed subgroup scheme is the stabilizer of a subspace of a finite-dimensional representation, for every algebra $R$ (@prop:agsc-stabilizer).
- $\operatorname{Lie}(G)$ is the kernel of $G(k[\varepsilon]) \to G(k)$. It is the space of derivations into $k_e$, the dual of $I/I^2$ and the space of left invariant derivations, with the bracket @eq:agsc-bracket; for $\mathrm{GL}_n$ it is $\mathfrak{gl}_n$ with $XY - YX$ (@thm:agsc-lie-algebra).
- Always $\dim \operatorname{Lie}(G) \geq \dim \mathcal{O}(G)$, with equality exactly for smooth $G$ (@prop:agsc-smooth). In characteristic $0$ every algebraic group scheme is smooth (@thm:agsc-cartier).
- Over an algebraically closed field, smooth algebraic group schemes are the same as affine algebraic groups (@thm:agsc-points), and $G_{\mathrm{red}}$ has the same points as $G$ (@prop:agsc-reduced).
- $\operatorname{Lie}(G_{(r)}) = \operatorname{Lie}(G)$ (@prop:agsc-frobenius-lie). The groups $\mu_p$, $\alpha_p$ and $\mathbb{Z}/p$ of order $p$ are separated by their group-like and primitive elements (@prop:agsc-order-p). Cartier duality exchanges $\mu_n$ and $\mathbb{Z}/n$ and fixes $\alpha_p$ (@prop:agsc-cartier-duality).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{O}(G)$ | the Hopf algebra of the affine group scheme $G$ | @sec:agsc-examples |
| $\mathbb{G}_a$, $\mathbb{G}_m$ | the additive group $R \mapsto R$ and the multiplicative group $R \mapsto R^\times$ | @sec:agsc-examples |
| $\mu_n$ | the group of $n$-th roots of unity, $R \mapsto \{ r : r^n = 1 \}$ | @sec:agsc-examples |
| $\alpha_p$ | the group $R \mapsto \{ r : r^p = 0 \}$ in characteristic $p$ | @sec:agsc-examples |
| $I$, $I_G$ | the augmentation ideal, the kernel of the counit of $\mathcal{O}(G)$ | @sec:agsc-subgroups |
| $F_G$ | the Frobenius morphism of $G = G_0 \otimes k$ | @sec:agsc-subgroups |
| $G_{(r)}$ | the $r$-th Frobenius kernel, the kernel of $F_G^r$ | @sec:agsc-subgroups |
| $\rho_g$ | the action of $g \in G(R)$ on $V \otimes R$ for a comodule $V$ | @sec:agsc-representations |
| $k[\varepsilon]$ | the ring $k[x]/(x^2)$ of dual numbers, with the class $\varepsilon$ of $x$, so $\varepsilon^2 = 0$ | @sec:agsc-lie-algebra |
| $k_e$ | the module $k$ over $\mathcal{O}(G)$ with $f \cdot c = f(e)c$ | @sec:agsc-lie-algebra |
| $\operatorname{Lie}(G)$ | the Lie algebra of $G$ | @sec:agsc-lie-algebra |
| $X_D$ | the left invariant derivation $(\mathrm{id} \otimes D) \circ \Delta$ | @sec:agsc-lie-algebra |
| $G_{\mathrm{red}}$ | the reduced subgroup scheme, defined by the nilradical | @sec:agsc-varieties |
| $G^D$ | the Cartier dual of a finite commutative group scheme | @sec:agsc-finite |
