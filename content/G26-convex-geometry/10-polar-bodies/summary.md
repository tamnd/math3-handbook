---
title: Summary
---

- The regular $m$-gon has the volume product $m^2 \sin^2(\pi/m)$, which is less than $\pi^2$ and tends to $\pi^2$ (@eq:plbd-polygons). The product of the square depends on the centre of the polar (@eq:plbd-square).
- The polar reverses inclusions and turns $TA$ into $(T^{\mathsf T})^{-1} A^\circ$ (@prop:plbd-polar-rules). If $0 \in \operatorname{int} K$, then $K^{\circ\circ} = K$ (@thm:plbd-bipolar), $h_K$ is the gauge of $K^\circ$, and $\operatorname{vol}(K^\circ) = \frac1n \int h_K^{-n} \, d\sigma$ (@prop:plbd-radial). In a subspace, the polar turns sections into projections (@prop:plbd-sections).
- The function $\Phi_K(z) = \operatorname{vol}((K - z)^\circ)$ is strictly convex on $\operatorname{int} K$ and tends to $\infty$ at the boundary. Its least point, the Santaló point $s(K)$, is the only point at which the polar has its centroid at $0$ (@thm:plbd-santalo-point). The volume product $\mathcal{P}(K)$ does not change under invertible affine maps.
- One Steiner symmetrization does not lower $M(K)$ (@prop:plbd-steiner-step), by @lem:plbd-one-dimensional and the inequality of Brunn and Minkowski. The limit of Chapter 8 gives $\mathcal{P}(K) \le \kappa_n^2$ (@thm:plbd-blaschke-santalo), with equality only for ellipsoids (@thm:plbd-equality).
- Unconditional bodies have $\mathcal{P}(K) \ge 4^n/n!$ (@thm:plbd-unconditional). Hanner polytopes reach this value (@prop:plbd-hanner), so in general dimension many bodies reach it.
- In the plane, $\mathcal{P}(K) \ge 27/4$, and $\mathcal{P}(K) \ge 8$ if $K = -K$ (@thm:plbd-plane). The proof moves one vertex of a polygon at a time (@lem:plbd-vertex). Zonoids have $\mathcal{P}(K) \ge 4^n/n!$ (@thm:plbd-zonoids), by @lem:plbd-moment and induction.
- In general dimension, $\operatorname{vol}(K) \operatorname{vol}(K^\circ) > 2^{-n} \kappa_n^2$ for $K = -K$ (@thm:plbd-bourgain-milman), and the symmetric conjecture holds in $\mathbb{R}^3$ (@thm:plbd-dimension-three). Both are stated without proof.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\kappa_n$ | the volume of the unit ball $B$ of $\mathbb{R}^n$ | @sec:plbd-opening |
| $K^\circ$ | the polar of a set $K$, the $y$ with $\langle x, y \rangle \le 1$ for all $x \in K$ | @sec:plbd-polar |
| $\lVert x \rVert_K$ | the gauge of a convex body $K$ with $0 \in \operatorname{int} K$ | @sec:plbd-polar |
| $\rho_K$ | the radial function $1/\lVert u \rVert_K$ of $K$ | @sec:plbd-polar |
| $\Phi_K(z)$ | the volume of $(K - z)^\circ$ for $z \in \operatorname{int} K$ | @sec:plbd-santalo-point |
| $s(K)$ | the Santaló point of $K$, the least point of $\Phi_K$ | @sec:plbd-santalo-point |
| $M(K)$ | the least value of $\Phi_K$ | @sec:plbd-santalo-point |
| $\mathcal{P}(K)$ | the volume product $\operatorname{vol}(K) M(K)$ | @sec:plbd-santalo-point |
| $\operatorname{St}_u K$ | the Steiner symmetral of $K$ in the direction $u$ | @sec:plbd-inequality |
| $K_+$ | the part of $K$ in the closed positive orthant | @sec:plbd-mahler |
| $K \oplus L$ | the convex hull of $(K \times \{ 0 \}) \cup (\{ 0 \} \times L)$ | @sec:plbd-mahler |
