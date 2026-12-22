---
title: Summary
---

- A Riemann surface is a connected Hausdorff space with a countable base and a maximal holomorphic atlas. It is an orientable smooth surface, since a holomorphic transition map has Jacobian determinant $|f'|^2 > 0$ (@def:rsurf-complex-chart, @def:rsurf-holomorphic-atlas, @def:rsurf-riemann-surface, @prop:rsurf-orientable).
- The first examples are the open sets of $\mathbb{C}$, the sphere $\mathbb{P}^1$ with the charts $z$ and $1/z$, and the tori $\mathbb{C}/\Lambda$, whose quotient map is a covering (@ex:rsurf-sphere, @ex:rsurf-torus).
- The order of a meromorphic function at a point does not depend on the chart. A holomorphic function on a compact surface is constant. The meromorphic functions on $\mathbb{P}^1$ are the rational functions, and their orders add up to $0$ (@def:rsurf-meromorphic, @thm:rsurf-compact-constant, @prop:rsurf-sphere-functions).
- A holomorphic map reads $z \mapsto z^k$ in suitable charts. So it is open, and a map from a compact surface is onto or constant. The meromorphic functions are the holomorphic maps to $\mathbb{P}^1$ other than the constant $\infty$ (@thm:rsurf-local-normal-form, @thm:rsurf-open-mapping, @prop:rsurf-onto, @prop:rsurf-meromorphic-maps).
- The automorphisms of $\mathbb{P}^1$ are the Möbius maps and those of $\mathbb{C}$ are the maps $az + b$ (@thm:rsurf-automorphisms).
- Let $F(x, y) = 0$ be a plane curve with no common zero of $F$, $F_x$ and $F_y$. Each connected component is a Riemann surface, with $x$ or $y$ as a chart at each point. A smooth projective curve is compact, so its components are compact Riemann surfaces, and the Fermat curves and the Klein quartic are smooth. A second chart closes up $y^2 = x^5 - 1$ with one point at infinity (@thm:rsurf-affine-curve, @thm:rsurf-projective-curve, @prop:rsurf-fermat-klein-smooth, @eq:rsurf-second-chart).
- A compact Riemann surface is homeomorphic to $S^2$ or to $M_g$, and its genus $g$ satisfies $\chi = 2 - 2g$. The sphere has genus $0$ and each torus genus $1$ (@def:rsurf-genus, @eq:rsurf-euler-genus).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbb{P}^1$ | the Riemann sphere, $\mathbb{C}$ with the point $\infty$, with the charts $z$ and $1/z$ | @sec:rsurf-first-examples |
| $H$ | the upper half-plane $\operatorname{Im} z > 0$ | @sec:rsurf-first-examples |
| $\mathbb{D}$ | the unit disc $\lvert z \rvert < 1$ | @sec:rsurf-first-examples |
| $\operatorname{ord}_p f$ | the order of a meromorphic function $f$ at a point $p$ | @sec:rsurf-functions |
| $\operatorname{Aut}(X)$ | the group of the automorphisms of a Riemann surface $X$ | @sec:rsurf-maps |
| $\mathbb{P}^2$ | the complex projective plane, the lines through $0$ in $\mathbb{C}^3$, with homogeneous coordinates $(x : y : z)$ | @sec:rsurf-projective-curves |
| $g(X)$ | the genus of a compact Riemann surface $X$ | @sec:rsurf-genus |
| $\chi(X)$ | the Euler characteristic of a compact Riemann surface $X$ | @sec:rsurf-genus |
