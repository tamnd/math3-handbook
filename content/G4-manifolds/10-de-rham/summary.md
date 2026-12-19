---
title: Summary
---

- The de Rham group $H^k(M)$ is the space of closed $k$-forms modulo the exact ones (@def:drc-de-rham-group). $H^0(M)$ is the space of locally constant functions (@prop:drc-h0), and $H^1(S^1) \cong \mathbb{R}$ through $\int_{S^1}$ (@prop:drc-circle). A smooth map gives a linear map $F^*$ in the other direction (@def:drc-induced-map).
- The homotopy operator $K$ gives $\omega$ on $M \times \mathbb{R}$ the relation $d K\omega + K d\omega = i_1^*\omega - i_0^*\omega$ (@lem:drc-homotopy-formula). So homotopic maps induce the same map on cohomology (@thm:drc-homotopy-invariance), and a star-shaped open set has the groups of a point (@thm:drc-poincare-lemma).
- An open cover $M = U \cup V$ gives the long exact Mayer-Vietoris sequence (@thm:drc-mayer-vietoris), with the connecting map of @eq:drc-connecting.
- $H^k(S^n)$ is $\mathbb{R}$ for $k = 0, n$ and $0$ otherwise (@thm:drc-spheres). The torus has the Betti numbers $1, 2, 1$, with $H^1(T^2)$ given by the periods (@prop:drc-torus). The Betti numbers define the Euler characteristic (@def:drc-betti-number).
- $\mathbb{R}P^n$ has the invariant classes of $S^n$: the groups of a point for $n$ even, and an extra $\mathbb{R}$ in degree $n$ for $n$ odd (@prop:drc-projective). On a compact connected manifold, $H^n(M) \cong \mathbb{R}$ by the integral if $M$ is oriented, and $H^n(M) = 0$ if it is not orientable (@thm:drc-top-cohomology).
- The degree of a map of compact connected oriented manifolds of the same dimension is an integer, the signed count of the preimages of a regular value (@def:drc-degree, @prop:drc-degree-count). The antipodal map of $S^n$ has the degree $(-1)^{n+1}$ (@prop:drc-antipodal), so even spheres have no vector field without zeros (@prop:drc-hairy-ball). Each complex polynomial of positive degree has a root (@prop:drc-fundamental-algebra).
- The de Rham theorem: integration over chains is an isomorphism of $H^k(M)$ onto the dual of the real singular homology (@thm:drc-de-rham). On a compact oriented manifold, Poincaré duality gives $b_k = b_{n-k}$ (@prop:drc-poincare-duality).
- The Euler characteristic of de Rham equals the count $V - E + F$ of G3 (@prop:drc-euler), the curvature form $K \, dA$ has the class $2\pi\chi$ times the generator, and the Gauss map of a surface has the degree $\frac{1}{2}\chi$ (@eq:drc-gauss-map-degree).
- By computer, the Betti numbers come from the ranks of the boundary matrices of a triangulation (@alg:drc-betti), and the degree from Newton's method and the signs of Jacobians (@alg:drc-degree).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $H^k(M)$ | the $k$-th de Rham cohomology group of a manifold $M$ | @sec:drc-definition |
| $[\omega]$ | the cohomology class of a closed form $\omega$ | @sec:drc-definition |
| $F^*$ | the map induced on cohomology by a smooth map $F$ | @sec:drc-definition |
| $K$ | the homotopy operator $\Omega^k(M \times \mathbb{R}) \to \Omega^{k-1}(M)$ | @sec:drc-homotopy |
| $\delta$ | the connecting map of the Mayer-Vietoris sequence | @sec:drc-mayer-vietoris |
| $b_k(M)$ | the $k$-th Betti number, $\dim H^k(M)$ | @sec:drc-spheres-tori |
| $\chi(M)$ | the Euler characteristic $\sum_k (-1)^k b_k(M)$ | @sec:drc-spheres-tori |
| $\deg F$ | the degree of a smooth map of compact oriented manifolds | @sec:drc-degree |
