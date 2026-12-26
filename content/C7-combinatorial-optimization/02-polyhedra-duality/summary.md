---
title: Summary
---

- A set $F \subseteq E$ becomes the point $\chi^F$, and its cost becomes a linear function (@def:pldy-incidence-vector). The best feasible set is the best corner of the polytope of the problem (@prop:pldy-linear-over-hull).
- A system of inequalities is right for a problem if its polytope has exactly the feasible sets as corners (@cor:pldy-right-system).
- Duality has rules for all signs (@prop:pldy-duality). Two feasible points are optimal exactly when complementary slackness holds (@prop:pldy-slackness). A system without a solution has a short proof of this (@thm:pldy-farkas).
- The nonempty faces of a polyhedron come from sets of tight rows. The minimal ones are affine subspaces with the dimension $n - \operatorname{rank} A$ (@thm:pldy-faces).
- If $P$ has full dimension, the facets are the rows of the only system without superfluous rows (@thm:pldy-facets).
- Rational equations have an integer solution, or a rational combination of them proves that they have none (@lem:pldy-integer-farkas).
- A rational polyhedron is integral exactly when each finite maximum with an integer $c$ is an integer (@thm:pldy-edmonds-giles).
- A totally dual integral system with an integer right side describes an integral polyhedron (@thm:pldy-tdi). This property belongs to the system, not to the polyhedron.
- The ellipsoid method needs a separation routine and at most $2n(n+1) \ln(R/r)$ steps (@thm:pldy-ellipsoid). Separation and optimization are equally hard for rational polyhedra (@thm:pldy-gls, stated).
- In practice a loop adds violated inequalities, and the dual simplex method goes on from the old basis (@alg:pldy-cutting-loop).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\chi^F$ | the incidence vector of the set $F$ | @sec:pldy-polytope |
| $x(F)$ | the sum of the coordinates $x_e$ with $e \in F$ | @sec:pldy-polytope |
| $P_{\mathcal{F}}$ | the polytope of the problem with the family $\mathcal{F}$ of feasible sets | @sec:pldy-polytope |
| $\delta(v)$ | the set of the edges at the vertex $v$ | @sec:pldy-polytope |
| $a_i$ | row $i$ of the matrix $A$ | @sec:pldy-duality |
| $A_j$ | column $j$ of the matrix $A$ | @sec:pldy-duality |
| $A_I x \le b_I$ | the rows of the system $Ax \le b$ with numbers in $I$ | @sec:pldy-faces |
| $P_I$ | the integer hull of the polyhedron $P$ | @sec:pldy-integral |
| $E(z, M)$ | the ellipsoid with the center $z$ and the matrix $M$ | @sec:pldy-separation |
