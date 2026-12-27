---
title: Summary
---

- For $n \ge 2$ a function on a Hartogs figure extends to the whole polydisc, by Cauchy's integral over circles in one variable (@thm:hart-figure). So there are no isolated singularities, no isolated zeros and no holes in shells (@cor:hart-isolated).
- A holomorphic function on a Reinhardt domain has a Laurent series that converges normally on compact subsets (@thm:hart-laurent).
- The domain of convergence of a power series is complete and logarithmically convex (@prop:hart-log-convex). If a Reinhardt domain meets all planes $z_j = 0$, its functions extend to the least domain of this kind (@thm:hart-reinhardt).
- The Cauchy transform solves $\frac{\partial u}{\partial \bar z} = f$ in the plane (@prop:hart-transform). The solution has compact support exactly if all moments of $f$ are 0 (@cor:hart-moments).
- For $n \ge 2$ the equation $\bar\partial u = f$ has a solution with compact support whenever $f$ has compact support and $\bar\partial f = 0$ (@thm:hart-compact).
- So a compact hole $K$ closes if $n \ge 2$ and $\Omega \setminus K$ is connected (@thm:hart-extension).
- A function that is bounded near a zero set extends over it (@thm:hart-riemann). A zero set does not separate a domain (@cor:hart-connected). Over a set of codimension two each function extends (@prop:hart-codim2).
- On a polydisc each $\bar\partial$-closed smooth form of type $(p, q)$ with $q \ge 1$ is exact (@thm:hart-dolbeault, @cor:hart-polydisc). On $\mathbb{C}^2 \setminus \{0\}$ this is false (@prop:hart-punctured).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $H$ | the Hartogs figure, or its general form | @sec:hart-figure |
| $\lvert \Omega \rvert$ | the points $(\lvert z_1 \rvert, \ldots, \lvert z_n \rvert)$ with $z \in \Omega$ | @sec:hart-reinhardt |
| $\lvert \Omega \rvert^*$ | the points of $\lvert \Omega \rvert$ without a coordinate 0 | @sec:hart-reinhardt |
| $T_\rho$ | the torus with center 0 and radii $\rho_j > 0$ | @sec:hart-reinhardt |
| $c_\nu$ | the Laurent coefficient for $\nu \in \mathbb{Z}^n$ | @sec:hart-reinhardt |
| $\log \lvert \Omega \rvert$ | the logarithms of the points of $\lvert \Omega \rvert^*$ | @sec:hart-reinhardt |
| $\hat\Omega$ | the least complete, logarithmically convex Reinhardt domain around $\Omega$ | @sec:hart-reinhardt |
| $m_j$ | the moment $\int \zeta^j f \, d\lambda$ | @sec:hart-pompeiu |
| $\operatorname{supp} f$ | the support of a function or a form | @sec:hart-compact |
