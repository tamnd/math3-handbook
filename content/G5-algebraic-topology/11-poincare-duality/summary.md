---
title: Summary
---

- The dual cells of a triangulated surface form a second cell structure whose chain complex is the cochain complex of the first, with the degrees reversed. Over $\mathbb{Z}$ this needs coherently oriented triangles (@def:pdual-dual-cells, @prop:pdual-dual-surface, @eq:pdual-dual-matrices, @alg:pdual-dual-complex).
- A local orientation is a generator of $H_n(M \mid x) \cong \mathbb{Z}$, and an orientation is a locally consistent choice of them. The local orientations form a two-sheeted cover $\hat{M}$, and a connected $M$ is orientable when $\hat{M}$ is not connected. Each manifold has a unique $\mathbb{Z}/2$-orientation (@def:pdual-local-orientation, @def:pdual-orientation, @def:pdual-r-orientation, @prop:pdual-orientation-cover, @prop:pdual-z2-orientable).
- A closed connected $n$-manifold has $H_n(M) \cong \mathbb{Z}$ if it is orientable and $H_n(M) = 0$ if not, and $H_k(M) = 0$ for $k > n$. An orientation gives the fundamental class $[M]$, which restricts to the local orientation at each point (@lem:pdual-compact, @thm:pdual-top-homology, @def:pdual-fundamental-class, @thm:pdual-fundamental-class, @alg:pdual-orient).
- The cap product $\varphi \frown \sigma = \varphi(\sigma \vert [v_0, \ldots, v_p]) \, \sigma \vert [v_p, \ldots, v_n]$ satisfies a Leibniz rule, is natural, and gives $\langle b, a \frown x \rangle = \langle a \smile b, x \rangle$ (@def:pdual-cap, @eq:pdual-cap-boundary, @prop:pdual-cap-cup).
- Cohomology with compact supports is the direct limit of $H^k(M \mid K)$ over the compact sets $K$. For an $R$-oriented $n$-manifold, $D_M \colon H^k_c(M; R) \to H_{n-k}(M; R)$ is an isomorphism. The proof goes from convex sets to all manifolds by Mayer-Vietoris and direct limits (@def:pdual-direct-limit, @def:pdual-compact-supports, @def:pdual-duality-map, @lem:pdual-mv, @thm:pdual-duality).
- For a closed $R$-oriented manifold, $a \mapsto a \frown [M]$ is an isomorphism $H^k(M; R) \to H_{n-k}(M; R)$, and with $\mathbb{Z}/2$ this holds for every closed manifold (@thm:pdual-closed).
- The cup product pairing is nondegenerate over a field and unimodular modulo torsion over $\mathbb{Z}$. So $b_k = b_{n-k}$, the torsion of $H_k$ and $H_{n-k-1}$ agree, and closed manifolds of odd dimension have $\chi = 0$ (@thm:pdual-pairing, @cor:pdual-betti-symmetry, @prop:pdual-odd-euler).
- The intersection form of a closed oriented $2m$-manifold is unimodular, symmetric for even $m$ and alternating for odd $m$. Duality gives the rings of $\mathbb{C}P^n$ and of $\mathbb{R}P^n$ with $\mathbb{Z}/2$, and shows that $S^2 \vee S^4$ has the homotopy type of no closed manifold (@def:pdual-intersection-form, @alg:pdual-pairing, @prop:pdual-cpn, @prop:pdual-wedge).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $[M]$ | the fundamental class of a closed oriented manifold $M$ | @sec:pdual-fundamental-class |
| $\varphi \frown \sigma$, $a \frown x$ | the cap product of a cochain and a chain, or of a cohomology class and a homology class | @sec:pdual-cap |
| $\varinjlim$ | the direct limit of a directed system of abelian groups | @sec:pdual-duality |
| $H^k_c(M; R)$ | the cohomology with compact supports $H^k_c(M; R)$ of a manifold $M$ | @sec:pdual-duality |
| $D_M$ | the Poincaré duality map from $H^k_c(M; R)$ to $H_{n-k}(M; R)$ of an oriented manifold $M$ | @sec:pdual-duality |
| $Q_M$ | the intersection form of a closed oriented manifold $M$ of even dimension | @sec:pdual-consequences |
