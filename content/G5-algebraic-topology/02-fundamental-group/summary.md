---
title: Summary
---

- A loop at $x_0$ is a path that starts and ends at $x_0$, the same as a map from the circle; the loops $\omega_n$ go $n$ times round $S^1$ (@def:fgrp-loop, @eq:fgrp-omega).
- Path homotopy keeps the ends fixed. It respects products, and the products of paths obey the laws of a group up to path homotopy, by reparametrization (@def:fgrp-path-homotopy, @lem:fgrp-product-classes, @prop:fgrp-path-laws).
- The classes of loops at $x_0$ form the fundamental group $\pi_1(X, x_0)$. A path $h$ from $x_0$ to $x_1$ gives an isomorphism $\beta_h$, and convex sets are simply connected (@thm:fgrp-group, @thm:fgrp-basepoint, @ex:fgrp-convex).
- A map $f$ induces a homomorphism $f_*$, with $(g f)_* = g_* f_*$. A homotopy changes $f_*$ only by a change of basepoint, so a homotopy equivalence induces an isomorphism, and $\pi_1(X \times Y) \cong \pi_1(X) \times \pi_1(Y)$ (@def:fgrp-induced, @thm:fgrp-homotopy-invariance, @prop:fgrp-product).
- Paths and homotopies in the circle lift uniquely to the line. The degree of a loop is the change of its lift, and it gives $\pi_1(S^1) \cong \mathbb{Z}$ and $\pi_1(T^2) \cong \mathbb{Z}^2$ (@prop:fgrp-path-lifting, @prop:fgrp-homotopy-lifting, @thm:fgrp-circle, @cor:fgrp-torus).
- Maps $S^1 \to S^1$ are homotopic exactly when they have the same degree, and the degree of a composite is the product of the degrees. The figure eight is not simply connected and not homotopy equivalent to the circle (@prop:fgrp-circle-classes, @ex:fgrp-figure-eight).
- The disc has no retraction onto its boundary, so each map $D^2 \to D^2$ has a fixed point. Each complex polynomial of positive degree has a root, $S^n$ is simply connected for $n \ge 2$, and $\mathbb{R}^2 \not\cong \mathbb{R}^n$ for $n \ge 3$ (@cor:fgrp-no-retraction, @thm:fgrp-brouwer, @cor:fgrp-algebra, @prop:fgrp-sphere, @cor:fgrp-plane-not-space).
- The fixed point theorem holds for each nonempty compact convex set in the plane. It gives a positive eigenvector of a $3 \times 3$ matrix with positive entries, and a vector field on the disc that points outward on the boundary has a zero (@ex:fgrp-positive-matrix, @ex:fgrp-vector-field).
- Each map $S^2 \to \mathbb{R}^2$ takes the same value at two antipodal points (@thm:fgrp-borsuk-ulam-two).
- For a polygon loop, the degree round $0$ is the sum of the angle steps over $2\pi$, or the signed count of the crossings of a ray (@alg:fgrp-winding, @alg:fgrp-crossing). Section 2.7 shows that the degree round $0$ is the winding number of N2.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $c_x$ | the constant path or loop at $x$ | @sec:fgrp-examples |
| $\omega_n$ | the loop that goes $n$ times round $S^1$ | @sec:fgrp-examples |
| $f \simeq_p g$ | the paths $f$ and $g$ are path homotopic | @sec:fgrp-path-homotopy |
| $[f]$ | the path homotopy class of a path $f$ | @sec:fgrp-path-homotopy |
| $f \cdot g$ | the product of paths: first $f$, then $g$ | @sec:fgrp-path-homotopy |
| $\bar{f}$ | the reverse path, $\bar{f}(s) = f(1 - s)$ | @sec:fgrp-path-homotopy |
| $\pi_1(X, x_0)$ | the fundamental group of $X$ at $x_0$ | @sec:fgrp-group |
| $\beta_h$ | the change of basepoint along a path $h$ | @sec:fgrp-group |
| $f_*$ | the homomorphism induced by a map $f$ | @sec:fgrp-functor |
| $p$ | the map $\mathbb{R} \to S^1$, $p(x) = (\cos 2\pi x, \sin 2\pi x)$ | @sec:fgrp-circle |
| $\tilde{f}$ | a lift of $f$ to $\mathbb{R}$ | @sec:fgrp-circle |
| $\deg(f)$ | the degree of a loop in the circle, or of a loop in the plane without the origin | @sec:fgrp-circle |
| $\sigma(u, v)$ | the signed angle from $u$ to $v$ | @sec:fgrp-circle |
