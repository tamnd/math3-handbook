---
title: Hamiltonian systems and area-preserving maps
---

A rotor that turns without friction and gets a kick at every whole time is the simplest mechanical system whose motion is not regular. If $\theta$ is its angle and $r$ its speed after a kick, one period takes $(\theta, r)$ to $(\theta + r + K \sin\theta, \ r + K \sin\theta)$, where $K$ measures the strength of the kicks. @fig:apm-opening shows the orbits of this map for $K = 0.97$.

::: figure fig:apm-opening {fig=n10-apm-opening panels=1 width=1.0}
The map $(\theta, r) \mapsto (\theta + r + K\sin\theta, \ r + K\sin\theta)$ at $K = 0.97$ on the square $[0, 2\pi)^2$, with both coordinates taken modulo $2\pi$. Of $30$ orbits of $800$ steps, started on the lines $\theta = 0$ and $\theta = \pi$, the $18$ that stay regular are dark. They form closed loops about $(\pi, 0)$, chains of islands and a few curves across. The light cells are visited by one orbit of $10^5$ steps from $(0.001, 0.001)$. The accent curve is a periodic orbit of type $377/610$ through $\theta = \pi$, close to a curve on which the map turns points by $(\sqrt5 - 1)/2$ of a full turn.
:::

The picture has three kinds of orbit. Some fill closed curves that go once round the square, and the map moves points along them like a rotation of a circle. Some fill small loops in chains of islands. The rest wander through a sea in which no curve holds them. No disc of starting points is drawn into a fixed point, since the map keeps area, as every map that comes from a mechanical system without friction does. This chapter explains why such maps keep area, what that forbids, and what it allows.

After symplectic matrices and recurrence, the chapter treats twist maps and their invariant circles, then billiards, and returns at the end to the chaotic sea.

## Goals

After this chapter you can:

- explain why the time maps and the Poincaré maps of a Hamiltonian system keep area, and prove it for a section of a system with two degrees of freedom;
- test a matrix for the symplectic condition, pair its eigenvalues, and classify a fixed point of an area-preserving map by its trace;
- prove Poincaré's recurrence theorem with Jordan content, and deduce that an area-preserving map has no attracting fixed point;
- write a twist map with a generating function, find its periodic orbits as critical points of a sum, and compute Greene's residue;
- state the Poincaré-Birkhoff theorem and the theorem of Kolmogorov, Arnold and Moser, with the Diophantine condition;
- compute the billiard map of a convex table, prove that it keeps area, find its orbits of period $2$, and find the caustics of the ellipse.

## Prerequisites

N4, Chapter 4 gives Liouville's formula and the flows that keep volume (@thm:dep-liouville, @prop:dep-volume), and N4, Chapter 10 the Hamiltonian systems (@def:lyap-hamiltonian). N2, Chapters 10 and 11 give Jordan content and the change of variables (@def:jordan-measurable, @prop:volume-additive, @thm:change-of-variables). A2, Chapter 10 gives alternating forms and symplectic bases (@thm:form-symplectic-basis). From this volume you need Poincaré maps (@thm:orb-poincare-map), hyperbolic fixed points (@def:hgr-hyperbolic-fixed-point), homoclinic points and Melnikov's theorem (@def:stm-homoclinic-point, @thm:stm-melnikov), rotation numbers (@def:rotn-rotation-number) and the horseshoe of Smale and Birkhoff (@thm:hors-smale-birkhoff).
