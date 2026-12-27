---
title: Summary
---

- An open set $\Omega$ is a domain of holomorphy if there is no pair $V$, $W$ through which all functions in $\mathcal{O}(\Omega)$ extend (@def:dhol-domain). Open plane sets are domains of holomorphy, and so are products of domains of holomorphy (@prop:dhol-first).
- The hull $\hat K_\Omega$ is the set of points where no function in $\mathcal{O}(\Omega)$ is larger than its maximum on $K$. It is bounded and closed in $\Omega$. It is compact exactly if it stays away from the boundary (@prop:dhol-hull).
- At each point of the hull all functions have Taylor series on a polydisc whose radius depends on $K$ only (@lem:dhol-radius). So in a domain of holomorphy the hull has the same distance to the complement as $K$ (@cor:dhol-radius).
- The theorem of Cartan and Thullen: $\Omega$ is a domain of holomorphy exactly if it is holomorphically convex, and exactly if one single function stops at the whole boundary (@thm:dhol-cartan-thullen).
- Convex open sets, finite intersections, preimages and analytic polyhedra are domains of holomorphy (@prop:dhol-operations). Unions need not be.
- A compact set that is its own hull has small analytic polyhedra around it (@cor:dhol-polyhedra).
- The Hartogs triangle is a domain of holomorphy, but each function that is holomorphic near its closure extends to $\Delta^2$ (@ex:dhol-triangle).
- A complete Reinhardt domain is a domain of holomorphy exactly if it is logarithmically convex, and exactly if it is the domain of convergence of a power series (@thm:dhol-reinhardt).
- A polynomially convex set in the plane has a connected complement. In $\mathbb{C}^2$ the topology does not decide: one of two circles is polynomially convex and the other one is not (@ex:dhol-circles).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $V$, $W$ | the open sets in the definition of a domain of holomorphy | @sec:dhol-definitions |
| $C$, $p$ | a component of $V \cap \Omega$ and a point of its boundary in $V$ | @sec:dhol-definitions |
| $\hat K_\Omega$ | the holomorphically convex hull of $K$ in $\Omega$ | @sec:dhol-hull |
| $\delta_r(z)$ | the largest $t$ with $P(z, tr) \subseteq \Omega$ | @sec:dhol-radius |
| $\delta_r(M)$ | the infimum of $\delta_r$ on the set $M$ | @sec:dhol-radius |
| $\lVert z \rVert_r$ | the norm $\max_j \lvert z_j \rvert / r_j$ | @sec:dhol-radius |
| $T$ | the Hartogs triangle | @sec:dhol-examples |
| $\hat K$ | the polynomial hull of $K$ | @sec:dhol-polynomial |
