---
title: Summary
---

- A geodesic is a curve with $D_t \gamma' = 0$ (@def:rgeo-geodesic). In a chart this is @eq:rgeo-geodesic. Its speed is constant, and isometries map geodesics to geodesics.
- For each $v \in TM$ there is one geodesic $\gamma_v$ on a largest interval. The curves $\gamma_v'$ are the flow of a smooth field on $TM$. On a compact manifold they run for all times (@thm:rgeo-geodesic-flow).
- The geodesics of $\mathbb{R}^n$, $S^n$ and $\mathbb{H}^n$ are given by @eq:rgeo-models.
- $\exp_p(v) = \gamma_v(1)$ is a diffeomorphism near $0$, with the derivative $1$ at $0$ (@prop:rgeo-exp-local). Near each point one radius works for all centres (@lem:rgeo-uniformly-normal).
- In normal coordinates $g_{ij} = \delta_{ij}$ and $\Gamma^k_{ij} = 0$ at the centre (@prop:rgeo-normal-coordinates).
- A local isometry of a connected manifold is determined by its value and its derivative at one point (@thm:rgeo-isometry-rigidity). The components of the fixed points of an isometry are totally geodesic (@prop:rgeo-fixed-set).
- The rays from $p$ stay orthogonal to the geodesic spheres (@thm:rgeo-gauss-lemma). So in a normal ball the radial geodesics are the shortest curves, and $d(p, \exp_p v) = |v|$ (@thm:rgeo-locally-shortest).
- Short pieces of geodesics are shortest, and shortest curves of constant speed are geodesics (@cor:rgeo-shortest-is-geodesic). On a compact manifold $\operatorname{inj}(M) > 0$ (@prop:rgeo-injectivity-compact).
- The first variation @eq:rgeo-first-variation shows that the critical curves of the energy are the geodesics (@cor:rgeo-critical). Shortest curves between submanifolds are orthogonal to them (@cor:rgeo-perpendicular).
- Small balls are strongly convex (@thm:rgeo-convex). So each manifold has a good cover (@cor:rgeo-good-cover).
- A Killing field $X$ gives the constant $\langle X, \gamma' \rangle$ (@prop:rgeo-killing-clairaut). For a bi-invariant metric the geodesics are $g \exp(tX)$ (@prop:rgeo-lie-group).
- A geodesic that is horizontal at one time is always horizontal, and it projects to a geodesic (@prop:rgeo-horizontal). All geodesics of $\mathbb{CP}^n$ are closed, with the length $\pi$ (@ex:rgeo-cpn).
- Steps of order $4$ follow a geodesic (@alg:rgeo-flow), and Newton steps find one between two points (@alg:rgeo-shooting).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\gamma_v$ | the geodesic with the velocity $v$ at the time $0$ | @sec:rgeo-geodesics |
| $UM$ | the unit tangent bundle of $M$ | @sec:rgeo-geodesics |
| $\exp_p$ | the exponential map at $p$ | @sec:rgeo-exp |
| $B_\rho(p)$ | the open ball of the distance $d$ | @sec:rgeo-gauss |
| $\operatorname{inj}(p)$ | the injectivity radius at $p$ | @sec:rgeo-gauss |
| $L(c)$ | the length of the curve $c$ | @sec:rgeo-first-variation |
| $E(c)$ | the energy of the curve $c$ | @sec:rgeo-first-variation |
