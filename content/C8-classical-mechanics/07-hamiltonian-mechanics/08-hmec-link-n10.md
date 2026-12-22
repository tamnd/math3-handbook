---
title: The area-preserving maps of N10
---

N10 studies maps of the plane that keep area. This section shows how the flows of this chapter give such maps.

## Area-preserving maps {#sec:hmec-link-n10-maps link=N10}

For one degree of freedom, the flow $\Phi_t$ over a fixed time is an area-preserving map in the sense of @def:apm-area-preserving. The lemma @lem:apm-flow-omega is part 1 of @thm:hmec-liouville in $\mathbb{R}^{2n}$ for an $H$ without $t$. The matrices $X$ with $X^{\mathsf T}JX = J$ are the [[symplectic-matrix|symplectic matrices]] of @def:apm-symplectic-matrix. If $H$ depends on $t$ with a period $\tau$, the map $\Phi_{\tau,0}$ keeps area too, and its iterates give the state after each period.

A more important source is a system with two degrees of freedom. Its phase space has dimension $4$, and each level of $H$ has dimension $3$. A surface in this level that the motions cross gives a map: follow a motion from one crossing to the next. By @thm:apm-poincare-section this map keeps the area $dq_2\,dp_2$. So a picture in the plane shows the whole system at one energy. For the spherical pendulum the constant $p_\varphi$ puts the points of this map on curves. For most systems of two degrees of freedom there is no second constant, and the points can fill regions.

N10 proves @thm:apm-recurrence for such maps, in the same way as here, and @prop:apm-no-attractor: no point can attract its neighbors. Its chapter on averages asks for more than a return. It asks which part of the time a state spends in each region (@sec:erg-recurrence and the sections before it). This question is the start of statistical mechanics.
