---
title: Summary
---

- An $n$-cochain is a homomorphism $\varphi \colon C_n \to G$, with the coboundary $\delta \varphi = \varphi \circ \partial$. A cocycle need not be a coboundary, and a hole is the obstruction (@eq:coh-annulus, @eq:coh-coboundary).
- The tensor product satisfies $\mathbb{Z}/n \otimes B \cong B / n B$ and is right exact. Homology with coefficients is the homology of $C_\bullet \otimes G$ (@def:coh-tensor, @lem:coh-tensor-rules, @lem:coh-right-exact, @eq:coh-coefficients, @prop:coh-rp2).
- Subgroups of free abelian groups are free, so each abelian group has a free resolution $0 \to F_1 \to F_0 \to A \to 0$ (@def:coh-resolution, @prop:coh-subgroup-free).
- $\operatorname{Ext}(A, G)$ is the cokernel of $\operatorname{Hom}(F_0, G) \to \operatorname{Hom}(F_1, G)$ and $\operatorname{Tor}(A, G)$ the kernel of $F_1 \otimes G \to F_0 \otimes G$, independent of the resolution. $\operatorname{Ext}(\mathbb{Z}/n, G) \cong G / n G$, and $\operatorname{Tor}(\mathbb{Z}/n, G)$ is the $n$-torsion of $G$ (@def:coh-ext, @def:coh-tor, @thm:coh-ext-well-defined, @prop:coh-ext-cyclic, @prop:coh-tor-cyclic).
- Singular cohomology $H^n(X; G)$ is the cohomology of $\operatorname{Hom}(C_\bullet(X), G)$, and it satisfies the duals of the axioms of homology. Simplicial, cellular and singular cohomology agree (@def:coh-cochain, @lem:coh-dual, @def:coh-cohomology, @thm:coh-cohomology-axioms, @prop:coh-cellular).
- The universal coefficient theorem: for a free chain complex $C$, $0 \to \operatorname{Ext}(H_{n-1}(C), G) \to H^n(C; G) \to \operatorname{Hom}(H_n(C), G) \to 0$ is exact and natural, and it splits, but not naturally. With $G = \mathbb{Z}$ the free part stays in degree $n$ and the torsion moves up one degree (@thm:coh-uct, @eq:coh-uct-space, @eq:coh-uct-z).
- For homology the terms are $H_n(C) \otimes G$ and $\operatorname{Tor}(H_{n-1}(C), G)$. A chain map of free complexes that is an isomorphism on homology is one with all coefficients (@thm:coh-uct-homology, @cor:coh-quasi-iso, @alg:coh-coboundary, @alg:coh-uct).
- $H^k(\mathbb{R}P^n)$ is $\mathbb{Z}/2$ in the even degrees $0 < k \le n$, the Klein bottle has $H^* = \mathbb{Z}, \mathbb{Z}, \mathbb{Z}/2$ and $L(m, r)$ has $H^* = \mathbb{Z}, 0, \mathbb{Z}/m, \mathbb{Z}$. Free homology gives $H^n(X; G) \cong G^{b_n}$ (@prop:coh-rpn, @eq:coh-klein-boundary, @eq:coh-lens, @prop:coh-free-case).
- $H^1(X; G) \cong \operatorname{Hom}(\pi_1(X, x_0), G)$, and for a connected CW complex $[X, S^1] \cong H^1(X; \mathbb{Z})$ by $[f] \mapsto f^* u$. The circle represents $H^1(\cdot; \mathbb{Z})$ (@prop:coh-h1-hom, @thm:coh-circle-maps, Section 9.8).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\delta$ | the coboundary $\varphi \mapsto \varphi \circ \partial$ of cochains, and the connecting homomorphism of a long exact sequence in cohomology | @sec:coh-examples |
| $A \otimes B$, $a \otimes b$ | the tensor product of abelian groups and its elements | @sec:coh-coefficients |
| $H_n(X; G)$ | the homology with coefficients in $G$ | @sec:coh-coefficients |
| $\operatorname{Ext}(A, G)$ | the Ext group of $A$ and $G$ | @sec:coh-ext |
| $\operatorname{Tor}(A, G)$ | the Tor group of $A$ and $G$ | @sec:coh-ext |
| $Z^n(C)$, $B^n(C)$ | the cocycles and the coboundaries of a cochain complex | @sec:coh-cohomology |
| $C^n(X; G)$ | the singular $n$-cochains of $X$ with values in $G$ | @sec:coh-cohomology |
| $H^n(X; G)$, $H^n(X, A; G)$ | the singular cohomology of a space and of a pair | @sec:coh-cohomology |
| $f^\sharp$ | the cochain map $\varphi \mapsto \varphi \circ f_\sharp$ induced by a map $f$ | @sec:coh-cohomology |
| $\operatorname{Hom}(A, G)$ | the group of homomorphisms from $A$ to $G$ | @sec:coh-ext |
| $\operatorname{ev}$ | the evaluation $H^n(C; G) \to \operatorname{Hom}(H_n(C), G)$, $\operatorname{ev}[\varphi]([z]) = \varphi(z)$ | @sec:coh-uct |
| $[X, S^1]$ | the group of homotopy classes of maps from $X$ to the circle | @sec:coh-circle-maps |
| $u$ | the class in $H^1(S^1)$ that gives the degree of each loop | @sec:coh-circle-maps |
| $\Theta$ | the isomorphism $[X, S^1] \to H^1(X; \mathbb{Z})$, $[f] \mapsto f^* u$ | @sec:coh-circle-maps |
