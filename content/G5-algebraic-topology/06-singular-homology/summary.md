---
title: Summary
---

- Euler's count $V - E + F$ is $2$ for a polyhedron and $0$ for a torus. Homology explains the difference: it counts the cycles that do not bound, and the torus has two of them in degree $1$ (@sec:shom-examples).
- A chain complex is a sequence of abelian groups with $\partial \partial = 0$. Its homology is cycles modulo boundaries. Chain maps act on homology, and chain homotopic maps act in the same way (@def:shom-chain-complex, @prop:shom-chain-map-homology, @def:shom-chain-homotopy, @prop:shom-chain-homotopy).
- For a finite free complex, the Smith normal form of the boundary matrices gives $H_n \cong \mathbb{Z}^{c_n - r_n - r_{n+1}}$ plus the cyclic groups of the invariant factors larger than $1$ (@thm:shom-snf-homology, @alg:shom-snf, @alg:shom-homology).
- A Delta complex glues simplices along their faces in an order. Its simplicial homology comes from the chains of simplices with the alternating boundary (@def:shom-standard-simplex, @def:shom-simplicial-complex, @def:shom-delta-complex, @prop:shom-dd, @def:shom-simplicial-homology).
- Two triangles give the torus, $\mathbb{R}P^2$ and the Klein bottle, with $H_1 \cong \mathbb{Z}^2$, $\mathbb{Z}/2$ and $\mathbb{Z} \oplus \mathbb{Z}/2$, and $H_2 \cong \mathbb{Z}$, $0$ and $0$. A program computes the same groups from the $7$-vertex torus and the $6$-vertex $\mathbb{R}P^2$ (@prop:shom-torus, @prop:shom-rp2, @prop:shom-klein, @alg:shom-boundary).
- Singular homology uses all maps $\Delta^n \to X$. It is a functor, it splits over path components, $H_0$ is free on the path components, and a point has $H_0 \cong \mathbb{Z}$ and no other homology (@def:shom-singular, @lem:shom-functor, @lem:shom-components, @thm:shom-h0, @thm:shom-point, @def:shom-reduced).
- The prism operator is a chain homotopy between $f_\sharp$ and $g_\sharp$ for homotopic maps $f$ and $g$. So homotopy equivalent spaces have isomorphic homology, and contractible spaces have the homology of a point (@prop:shom-prism, @thm:shom-homotopy-invariance, @cor:shom-contractible).
- A loop is a $1$-cycle. The Hurewicz map $\pi_1(X, x_0) \to H_1(X)$ is onto with the commutator subgroup as its kernel, so $H_1$ is the abelianization of $\pi_1$. This gives $H_1$ of spheres, graphs, surfaces, projective spaces and lens spaces (@lem:shom-paths, @def:shom-hurewicz, @thm:shom-hurewicz, @cor:shom-h1-examples).
- Simplicial and singular homology agree for Delta complexes. The Betti numbers and the torsion coefficients are invariants of the space, and the alternating sum of the Betti numbers is the Euler characteristic (@lem:shom-comparison-chain-map, @thm:shom-simplicial-singular, @def:shom-betti, @prop:shom-euler).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\partial_n$ | the boundary homomorphism $C_n \to C_{n-1}$ | @sec:shom-chain-complex |
| $Z_n(C)$, $B_n(C)$ | the cycles and the boundaries of degree $n$ | @sec:shom-chain-complex |
| $H_n(C)$ | the homology $Z_n(C) / B_n(C)$ of a chain complex | @sec:shom-chain-complex |
| $c_n$, $r_n$ | the rank of $C_n$ and the rank of $\partial_n$ | @sec:shom-chain-complex |
| $\Delta^n$ | the standard $n$-simplex in $\mathbb{R}^{n+1}$ | @sec:shom-simplicial |
| $\delta_i$ | the $i$-th face map $\Delta^{n-1} \to \Delta^n$ | @sec:shom-simplicial |
| $[v_0, \ldots, v_n]$ | the affine simplex with the vertices $v_0, \ldots, v_n$ in this order | @sec:shom-simplicial |
| $d_i$ | the $i$-th face map of a Delta complex; also the $i$-th invariant factor of an integer matrix | @sec:shom-simplicial |
| $\mathcal{K}$ | a simplicial complex | @sec:shom-simplicial |
| $C^\Delta_n(X)$, $H^\Delta_n(X)$ | the simplicial chains and the simplicial homology of a Delta complex | @sec:shom-simplicial |
| $C_n(X)$, $H_n(X)$ | the singular chains and the singular homology of a space | @sec:shom-singular |
| $f_\sharp$ | the chain map on singular chains induced by a map $f$ | @sec:shom-singular |
| $\varepsilon$ | the augmentation $C_0(X) \to \mathbb{Z}$ | @sec:shom-singular |
| $\tilde{H}_n(X)$ | the reduced homology of a space | @sec:shom-singular |
| $P$ | the prism operator of a homotopy | @sec:shom-invariance |
| $h$ | the Hurewicz homomorphism $\pi_1(X, x_0) \to H_1(X)$ | @sec:shom-hurewicz |
| $b_n(X)$ | the $n$-th Betti number of a space | @sec:shom-comparison |
| $\chi(X)$ | the Euler characteristic of a finite Delta complex | @sec:shom-comparison |
