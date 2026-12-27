---
title: Symplectic reduction
---

Two bodies move on a line and pull at each other. The center of mass moves with constant speed, so we ignore it and look at the distance. @fig:redu-two-bodies shows both pictures. The phase space of two bodies has dimension $4$, and that of the distance has dimension $2$. There is one symmetry, the translation of the line, but two dimensions are gone. One went away when we fixed the total momentum, and one when we forgot the position of the center.

::: figure fig:redu-two-bodies {fig=g16-redu-two-bodies width=0.95}
Two bodies of the masses $1$ and $3$ with a spring. (a) The positions as functions of time. The center of mass, dashed, moves with constant speed. (b) The coordinates of the phase space, before and after the two steps. The total momentum is $P$, the center is $Q$, and $r$ and $p$ belong to the distance.
:::

Two questions guide the chapter. Why does each symmetry count twice? Why is the result a phase space again?

@sec:redu-opening answers them for two bodies. @sec:redu-quotient shows when the orbits of a group form a manifold, and @sec:redu-coisotropic does the same for the leaves of a coisotropic submanifold. @sec:redu-mwm has the main theorem: a level of the moment map divided by the group is symplectic. @sec:redu-examples applies it to complex subspaces, cotangent bundles and polygons in space. @sec:redu-stages treats other levels and products of groups. @sec:redu-duistermaat-heckman changes the level, and @sec:redu-cuts uses reduction to cut manifolds.

## Goals

After this chapter you can:

- reduce a phase space by a compact group, and find the dimension and the form;
- recognize projective spaces, Grassmannians and polygon spaces as reduced spaces;
- reduce at a level that is not zero, and find the magnetic term in a cotangent bundle;
- predict the areas and volumes of reduced spaces when the level changes;
- cut a manifold along a level, and blow up a point.

## Prerequisites

We use moment maps and coadjoint orbits (@def:momt-moment-map, @thm:momt-kks), the quotient $W/W^\omega$ (@prop:slin-reduction) and neighborhoods of submanifolds (@thm:darb-tubular, @cor:darb-equivariant). From G4 we use submersions, the theorem of Frobenius (@thm:frb-global-frobenius) and de Rham classes (@thm:drc-homotopy-invariance).

The signs are those of the volume: $\omega_0 = \sum_i dq_i \wedge dp_i$ and $\omega(X_H, \cdot) = dH$. The circle is $S^1 = \mathbb{R}/\mathbb{Z}$, and on $\mathbb{C}$ it has the moment map $\pi\lvert z\rvert^2$ for $z \mapsto e^{-2\pi it}z$.
