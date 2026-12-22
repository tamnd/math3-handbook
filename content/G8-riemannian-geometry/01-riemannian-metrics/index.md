---
title: "Riemannian metrics"
---

Take a square and glue its opposite sides. The result is a torus with the geometry of the plane near each point: a small triangle on it has the angle sum $\pi$. The surface of a ring is also a torus, but its Gauss curvature $K$ takes positive and negative values (@fig:rmet-opening). The two are diffeomorphic, but no map between them keeps all lengths. So lengths are an extra structure on a smooth manifold, a Riemannian metric.

::: figure fig:rmet-opening {fig=g8-rmet-opening width=0.95}
Two metrics on the torus. Left: the surface of revolution with the radii $2$ and $0.8$. Its curvature goes from $K = 0.4464$ on the outer circle to $K = -1.0417$ on the inner circle. Right: the square of side $2\pi$ with opposite sides glued, with $K = 0$ at each point. The closed line on it has the slope $2$.
:::

G4 defined Riemannian metrics, the length of a curve and the distance of two points. This chapter builds the examples that the volume uses, by a few constructions: products, warped products, and quotients by groups of isometries. They give spheres, projective spaces, flat tori, lens spaces and hyperbolic spaces.

## Goals

After this chapter you can:

- write a metric in a chart and in an orthonormal frame;
- decide if a rotational metric $dr^2 + f(r)^2 d\theta^2$ is smooth at $r = 0$;
- push a metric down along a submersion whose fibres are orbits of isometries;
- put metrics on projective spaces, lens spaces and tori, and decide when two flat tori are isometric;
- pass between the three models of hyperbolic space;
- recognize homogeneous and isotropic manifolds, and construct a bi-invariant metric on a compact Lie group;
- compute volumes with no orientation, and distances on a grid.

## Prerequisites

From G4 you need Riemannian metrics, lengths, distances and isometries (@def:tlie-riemannian-metric, @def:tlie-length, @def:tlie-riemannian-distance, @def:tlie-isometry), submersions (@def:sie-submersion), the integral of forms (@def:stk-integral) and Lie groups with their actions (@def:lgp-lie-group, @def:lgp-smooth-action). From G5 you need covering maps and the actions that give them (@def:covr-covering, @def:covr-action). From G3 you need the Gauss curvature and the hyperbolic plane (@thm:egr-theorema-egregium, @def:ccs-hyperbolic-plane).

In this volume $M$ is a connected smooth manifold of dimension $n \ge 1$ without boundary, unless we say something else, and $g$ is a Riemannian metric on it. We write $\langle X, Y \rangle = g(X, Y)$ and $|X| = \sqrt{\langle X, X \rangle}$. The sphere of radius $r$ about $0$ in $\mathbb{R}^{n+1}$ is $S^n(r)$, with its induced metric, and $S^n = S^n(1)$. The differential of $F$ at $p$ is $dF_p$, or $dF$ if the point is clear.
