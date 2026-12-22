---
title: Summary
---

- A geodesic polygon with $n$ vertices has the area $(n - 2) \pi$ minus the sum of its angles (@prop:fuch-triangle-area, @cor:fuch-polygon-area).
- The trace decides whether an element of $\operatorname{PSL}(2, \mathbb{R})$ is elliptic, parabolic or hyperbolic. A group is Fuchsian, that is, discrete, exactly when it acts properly discontinuously on $H$. Then its stabilizers are finite cyclic groups (@prop:fuch-trace-types, @def:fuch-fuchsian, @thm:fuch-discrete).
- A Dirichlet domain is a convex fundamental domain. Its side pairings generate the group (@def:fuch-dirichlet-domain, @lem:fuch-bisector, @thm:fuch-dirichlet, @def:fuch-side-pairing, @prop:fuch-pairings-generate). For the modular group it is the modular domain, and an algorithm with $S$ and $T$ moves each point into it (@prop:fuch-modular-domain, @alg:fuch-reduce).
- A compact polygon with a side pairing is a fundamental domain if each vertex cycle has an angle sum $\frac{2 \pi}{m}$. The relations come from the cycles (@thm:fuch-poincare-polygon). So there are surfaces of each genus $g \geq 2$ and the triangle groups (@prop:fuch-triangle-groups).
- The area is $2 \pi (2g - 2 + s + \sum (1 - \frac{1}{m_i}))$ for the signature $(g; m_1, \dots, m_r; s)$ (@def:fuch-cusp, @def:fuch-signature, @thm:fuch-area). The least area is $\frac{\pi}{21}$, for $(0; 2, 3, 7)$ (@prop:fuch-least-area). So a compact surface of genus $g \geq 2$ has at most $84(g - 1)$ automorphisms (@prop:fuch-hurwitz-area).
- $H/\Gamma$ is a Riemann surface, and compact with the cusps added if $\Gamma$ has finite index in the modular group (@thm:fuch-quotient, @def:fuch-modular-curve). $X(1)$ is $\mathbb{P}^1$ by $j$ (@prop:fuch-j-invariant). The genus of $X(\Gamma)$ follows from the index, the elliptic points and the cusps (@thm:fuch-genus-formula, @alg:fuch-genus). $X_0(11)$ has genus $1$ (@prop:fuch-x011).
- The tori up to biholomorphic maps are the points of $H/\operatorname{PSL}(2, \mathbb{Z})$ (@prop:fuch-moduli-tori). For $g \geq 2$ there are $3g - 3$ independent holomorphic quadratic differentials (@prop:fuch-moduli-count).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Gamma_p$ | the stabilizer of $p$ in $\Gamma$ | @sec:fuch-groups |
| $\Gamma(N)$, $\Gamma_0(N)$ | the congruence groups of level $N$ | @sec:fuch-groups |
| $D_p$ | the Dirichlet domain with centre $p$ | @sec:fuch-dirichlet |
| $S$, $T$ | the maps $-1/z$ and $z + 1$ | @sec:fuch-dirichlet |
| $\Delta(p, q, r)$ | the triangle group with the angles $\frac{\pi}{p}$, $\frac{\pi}{q}$, $\frac{\pi}{r}$ | @sec:fuch-polygon |
| $X(\Gamma)$, $X_0(N)$, $X(N)$ | the modular curves of the groups $\Gamma$, $\Gamma_0(N)$, $\Gamma(N)$ | @sec:fuch-quotients |
| $\mathcal{M}_g$ | the moduli space of compact Riemann surfaces of genus $g$ | @sec:fuch-moduli |
| $\mathcal{T}_g$ | the Teichmüller space of genus $g$ | @sec:fuch-moduli |
