---
title: "Flows and maps: orbits, fixed points and periodic points"
---

Take a population of insects that breed once a year, and let $x_n$ be its size in year $n$, as a fraction of the largest size its habitat allows. A simple model says that $x_{n+1} = \mu x_n (1 - x_n)$, with a growth rate $\mu$. In @fig:orb-opening the rate $2.8$ gives a population that settles down, and the rate $3.3$ gives one that alternates between a good year and a bad one. The rate $3.9$ gives a population that never settles and that cannot be predicted far ahead, though the rule has no chance in it. How can one formula do all three?

::: figure fig:orb-opening {fig=n10-orb-opening panels=3 width=1.0}
Orbits of the logistic map $f_\mu(x) = \mu x (1 - x)$ from $x_0 = 0.2$, drawn as the points $(n, x_n)$ for $0 \le n \le 40$. (a) For $\mu = 2.8$ the orbit tends to the fixed point $9/14 = 0.6429$. (b) For $\mu = 3.3$ it tends to the $2$-cycle $\{0.4794, 0.8236\}$. (c) For $\mu = 3.9$ it shows no pattern, and the orbit of $0.2 + 10^{-10}$ is more than $0.3$ away from it at some step $n \le 40$.
:::

This chapter sets up the language in which the question can be asked. A map $f$ is applied again and again, and the orbit of a point is the sequence of its images. We find the fixed points and the periodic points, decide from the derivative whether nearby orbits approach them, and draw orbits on the graph of the map. Two maps that differ by a change of coordinates are conjugate, and they have the same orbits; so the tent map, the logistic map with $\mu = 4$ and the doubling map share their periodic points. On the circle, the rotations show the first dense orbits. The last section links maps to the flows of N4 through the Poincaré map, and lays out the plan of the book.

## Goals

After this chapter you can:

- iterate a map, and describe its forward and backward orbits, its invariant sets and its $\omega$-limit sets;
- find the periodic points of a map and their prime periods, and count the periodic points of the doubling map and of the tent map from their graphs;
- draw cobweb diagrams, and decide from $|f'(p)|$ whether a fixed point or a cycle attracts or repels, with proofs;
- treat neutral fixed points by the Taylor expansion, as for $x + x^2$ and $\sin x$;
- prove that a conjugacy keeps orbits, periods, limit sets and attracting points, and use the conjugacy of the tent map and the logistic map;
- lift a circle map, compute its degree, and prove that every orbit of an irrational rotation is dense;
- build the Poincaré map of a periodic orbit in $\mathbb{R}^n$, and the suspension of a homeomorphism.

## Prerequisites

From N1 you need the fixed points of an iteration (@cor:num-local-fixed-point) and Newton's method. From N4 you need flows, orbits and invariant sets (@def:exu-flow, @def:exu-orbit, @def:exu-invariant), the differentiability of the flow (@thm:dep-differentiable), the continuous angle (@lem:phpl-lift), limit sets (@def:pbt-omega-limit, @thm:pbt-limit-set) and the Poincaré map in the plane (@def:pbt-poincare-map). From N3 you need metric spaces and the implicit function theorem (@thm:bder-implicit-function). The iterates of a function are those of S17.
