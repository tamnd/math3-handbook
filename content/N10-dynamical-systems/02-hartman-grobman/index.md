---
title: Linearization and the Hartman-Grobman theorem
---

Hénon wanted a map of the plane that does what the flow of the Lorenz equations does, and that can be iterated millions of times on a computer [@henon1976]. He found $H(x, y) = (1 - a x^2 + y, \, b x)$. With $a = 1.4$ and $b = 0.3$ its orbits fill a strange folded set, the subject of Chapters 9 and 10. Near each of its two fixed points, though, the map is tame. In @fig:hgr-opening the orbits of $H$ near its fixed point $p_+$ and the orbits of its derivative $DH(p_+)$ follow the same pattern, the first along curves and the second along straight lines. Why should a nonlinear map copy its linear part?

::: figure fig:hgr-opening {fig=n10-hgr-opening panels=2 width=1.0}
The Hénon map $H(x, y) = (1 - 1.4 x^2 + y, \, 0.3 x)$ near its fixed point $p_+ = (0.6314, 0.1894)$, with the eigenvalues $-1.9237$ and $0.1559$; both panels are drawn relative to $p_+$, with the coordinate axes through it. (a) Orbits of $H$ from four points near $p_+$, with the stable and unstable curves of $p_+$. (b) Orbits of the linear map $DH(p_+)$ from the same four points, with its eigenlines. Each orbit comes in along the steep stable direction and leaves along the shallow unstable one, and its dots alternate between the two sides of the stable line, since the unstable eigenvalue is negative.
:::

This chapter answers the question. A fixed point is hyperbolic when the derivative has no eigenvalue of modulus $1$, and the Hartman-Grobman theorem says that near such a point the map is topologically conjugate to its derivative. N4 stated the version for flows and used it to read the phase portraits of nonlinear systems; here we prove it, first for maps, then for flows through the time-one map. The proof finds the conjugacy as the fixed point of a contraction on a space of bounded functions, and the same iteration computes it. We then ask how smooth the conjugacy can be, which leads to resonances among the eigenvalues. The last two sections treat hyperbolic periodic orbits, through their Floquet multipliers, and the one-dimensional case, where Koenigs gave the conjugacy as a limit.

## Goals

After this chapter you can:

- classify a linear map of $\mathbb{R}^n$ by the moduli of its eigenvalues, split $\mathbb{R}^n$ into its stable and unstable subspaces, and build an adapted norm;
- decide whether a fixed point of a map, an equilibrium of a flow or a periodic orbit is hyperbolic, and relate the three through the time-one map and the Poincaré map;
- prove the Hartman-Grobman theorem for maps by a contraction on bounded functions, and compute the conjugacy from its series;
- derive the theorem for flows from the version for maps;
- explain why the conjugacy need not be smooth, and find the resonances that block a $C^2$ linearization;
- compute the Floquet multipliers of a periodic orbit in $\mathbb{R}^3$;
- prove Koenigs' theorem for an attracting fixed point of a map of the line, and compute Koenigs' function.

## Prerequisites

From @sec:orb-systems and the rest of Chapter 1 you need orbits, attracting fixed points and the Poincaré map. From N4 you need the linearization of flows (@thm:lzn-hartman-grobman, @lem:lzn-adapted), Grönwall's inequality (@thm:dep-gronwall), the monodromy matrix (@def:lvar-monodromy) and the multiplier of a planar cycle (@eq:pbt-multiplier). From A2 you need generalized eigenspaces (@def:jor-generalized-eigenspace) and the spectral radius (@thm:man-gelfand). From N3 you need the contraction mapping theorem (@thm:cmap-banach), the Banach space of bounded continuous functions (@thm:nsp-ck-banach) and the mean value inequality (@thm:bder-mean-value).
