---
title: Summary
---

- The normal space comes first: $T_xX = H \oplus T_xW$ for $W = f^{-1}(Z)$, where $H$ has the orientation of the normal space of $Z$ (@def:oint-preimage-orientation). Then $\partial(f^{-1}(Z)) = (-1)^k (\partial f)^{-1}(Z)$ with $k = \operatorname{codim} Z$ (@lem:oint-boundary-sign).
- The sum $I(f, Z)$ of the signs of the crossings is a homotopy invariant for compact $X$ without boundary and a closed subset $Z$ (@def:oint-intersection-number, @thm:oint-homotopy). It is $0$ if $f$ extends to a compact oriented $V$ with $\partial V = X$ (@thm:oint-boundary).
- $I(g, f) = (-1)^{pq} I(f, g)$. So a closed oriented submanifold of odd dimension $p$ in dimension $2p$ has $S \cdot S = 0$ (@prop:oint-symmetry). On the torus the classes $(a, b)$ and $(c, d)$ have the number $ad - bc$ (@ex:oint-torus).
- The degree is the number of $f$ and a point. It is the degree of G4 by integrals and that of G5 by homology (@lem:oint-degree-homology).
- Let $M$ be closed, connected and oriented of dimension $n$. Two maps $M \to S^n$ are homotopic exactly if their degrees are equal. A map $\partial W \to S^n$ extends to a compact connected oriented $W$ exactly if its degree is $0$ (@thm:oint-hopf-degree).
- The index of an isolated zero is the degree of the direction of the field on a small sphere. It needs no orientation, and at a nondegenerate zero it is the sign of $\det dV_p$ (@def:oint-index, @lem:oint-index-diffeo). The sum of the indices depends only on the field on $\partial M$ (@thm:oint-index-sum).
- The dual form $\eta_S$ is a closed form in a tube around $S$ with the integral $1$ along each fibre. It satisfies $\int_S \omega = \int_M \eta_S \wedge \omega$, and $S \cdot T = \int_M \eta_S \wedge \eta_T$ (@prop:oint-dual-form, @thm:oint-intersection-form).
- The Euler number $e(E)$ is the self-intersection of the zero section, and it is the number of zeros of a section with signs (@def:oint-euler-number). For the clutching function $R_m$ it is $m$ (@ex:oint-clutching).
- For nondegenerate fixed points $\sum \operatorname{sign} \det(1 - df_x) = L(f)$ (@thm:oint-lefschetz-count).
- On a closed manifold the indices of a field with finitely many zeros have the sum $\chi(M)$ (@thm:oint-poincare-hopf). A closed connected manifold of positive dimension has a field without zeros exactly if $\chi(M) = 0$ (@thm:oint-hopf-field).
- The linking number is the degree of the direction from $K$ to $L$. For curves it counts the passages of $L$ through a surface bounded by $K$. It is also the integral of Gauss, and half of the sum of the signed crossings of $K$ with $L$ (@def:oint-linking-number, @prop:oint-linking-bound, @prop:oint-crossings).
- Two polygons with integer corners have an exact linking number by signs of determinants (@alg:oint-linking). Bernstein coefficients give the exact winding number of a polynomial field (@alg:oint-planar-index).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $-M$ | the manifold $M$ with the opposite orientation | @sec:oint-orientation |
| $I(f, Z)$ | the oriented intersection number of a map $f$ with a submanifold $Z$ | @sec:oint-number |
| $S \cdot Z$ | the same number for the inclusion of a compact submanifold $S$ | @sec:oint-number |
| $\deg(f)$ | the degree of a map, the number of the preimages of a point with signs | @sec:oint-number |
| $\operatorname{ind}_p(V)$ | the index of an isolated zero $p$ of a vector field $V$ | @sec:oint-index |
| $\eta_S$ | a dual form of a submanifold $S$ | @sec:oint-duality |
| $e(E)$ | the Euler number of an oriented vector bundle $E$ | @sec:oint-duality |
| $\operatorname{lk}(K, L)$ | the linking number of $K$ and $L$ | @sec:oint-linking |
