---
title: "Riemannian metrics"
---

Take a square and glue its opposite sides. The result is a torus, and near each point it has the geometry of the plane: a small triangle on it has the angle sum $\pi$. The surface of a ring is also a torus, but its Gauss curvature $K$ takes positive and negative values (@fig:rmet-opening). The two are diffeomorphic, and no map between them keeps all lengths. A smooth manifold does not know its lengths. They are an extra structure, a Riemannian metric.

::: figure fig:rmet-opening {fig=g8-rmet-opening width=0.95}
Two metrics on the torus. Left: the surface of revolution with the radii $2$ and $0.8$. Its curvature goes from $K = 0.4464$ on the outer circle to $K = -1.0417$ on the inner circle. Right: the square of side $2\pi$ with opposite sides glued, with $K = 0$ at each point. The closed line on it has the slope $2$.
:::

G4 defined Riemannian metrics, the length of a curve and the distance of two points. This chapter builds the examples that the volume uses again and again, and it builds them by a few constructions. A product of two manifolds has a product metric, and a warped product lets one factor grow or shrink along the other. A group of isometries gives a metric on a quotient. Most examples come from these constructions: spheres, projective spaces, flat tori, lens spaces and hyperbolic spaces.

Many of the examples have large groups of isometries. For them a computation at one point holds at all points. At the end of the chapter we integrate functions on a Riemannian manifold, also when it has no orientation, and compute distances by a program.

## Goals

After this chapter you can:

- write a metric in a chart and in an orthonormal frame, and pass between the two;
- decide if a rotational metric $dr^2 + f(r)^2 d\theta^2$ is smooth at $r = 0$;
- push a metric down along a submersion whose fibres are orbits of isometries, and compute with horizontal lifts;
- put metrics on real and complex projective spaces, lens spaces and tori, and decide when two flat tori are isometric;
- move between the hyperboloid, the ball and the half-space as models of hyperbolic space;
- recognize homogeneous and isotropic manifolds, and construct a metric on a compact Lie group that both translations keep;
- compute volumes on manifolds with no orientation, and the volume of $\mathbb{C}P^n$;
- compute distances on a grid, and say which part of the error a finer grid does not remove.

## Prerequisites

From G4 you need Riemannian metrics with their lengths, distances and isometries (@def:tlie-riemannian-metric, @def:tlie-length, @def:tlie-riemannian-distance, @def:tlie-isometry). You also need submersions and their sections (@def:sie-submersion, @thm:sie-submersion-sections), the integral of forms (@def:stk-integral), and Lie groups with their actions (@def:lgp-lie-group, @def:lgp-smooth-action). From G5 you need covering maps and lifts (@def:covr-covering, @cor:covr-simply-connected-lift) and actions that give coverings (@def:covr-action, @thm:covr-orbit). From G3 you need the Gauss curvature and the hyperbolic plane (@thm:egr-theorema-egregium, @def:ccs-hyperbolic-plane).

In this volume $M$ is a connected smooth manifold of dimension $n \ge 1$ without boundary, unless we say something else, and $g$ is a Riemannian metric on it. We write $\langle X, Y \rangle = g(X, Y)$ and $|X| = \sqrt{\langle X, X \rangle}$. The sphere of radius $r$ about $0$ in $\mathbb{R}^{n+1}$ is $S^n(r)$, with its induced metric, and $S^n = S^n(1)$. The differential of $F$ at $p$ is $dF_p$, or $dF$ if the point is clear.
