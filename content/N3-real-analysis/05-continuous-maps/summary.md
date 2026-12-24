---
title: Summary
---

- A map $f \colon X \to Y$ between metric spaces is continuous at $x$ when for each $\varepsilon > 0$ some $\delta > 0$ gives $d(f(x'), f(x)) < \varepsilon$ whenever $d(x', x) < \delta$ (@def:mcont-continuous). This holds exactly when $f$ maps each sequence that converges to $x$ to a sequence that converges to $f(x)$ (@prop:mcont-sequential), and compositions of continuous maps are continuous (@prop:mcont-composition). The distance from a point, the coordinates and evaluation at a point of $C[a, b]$ with $d_\infty$ are continuous. Evaluation is not continuous for $d_1$ (@ex:mcont-evaluation).
- A map is continuous exactly when the preimage of each open set is open, and exactly when the preimage of each closed set is closed (@thm:mcont-open-preimage). So level sets of continuous functions are closed, and continuity depends only on the open sets (@cor:mcont-equivalent-metrics).
- A homeomorphism is a continuous bijection with a continuous inverse (@def:mcont-homeomorphism). The interval $(-1, 1)$ is homeomorphic to $\mathbb{R}$ (@ex:mcont-line-homeomorphism), and the map $t \mapsto (\cos t, \sin t)$ from $[0, 2\pi)$ onto the circle is a continuous bijection whose inverse is not continuous (@ex:mcont-circle-bijection). Homeomorphisms keep convergence, open, closed and dense sets, isolated points, separability and compactness (@prop:mcont-topological), and they need not keep completeness or boundedness.
- A continuous map sends compact sets to compact sets (@thm:mcont-compact-image). So a continuous real function on a nonempty compact space has a largest and a least value (@thm:mcont-extreme-value), and a nonempty compact set has a nearest point to each point (@cor:mcont-nearest-point). A continuous bijection from a compact space onto a metric space is a homeomorphism (@thm:mcont-compact-bijection).
- A map is uniformly continuous when one $\delta$ serves all points for each $\varepsilon$ (@def:mcont-uniformly-continuous), and each continuous map on a compact space has this property (@thm:mcont-heine-cantor). Lipschitz maps (@def:mcont-lipschitz) and Hölder continuous maps (@def:mcont-holder) are uniformly continuous, and $x^\alpha$ is Hölder continuous with exponent $\alpha$ on $[0, \infty)$ (@ex:mcont-powers).
- The modulus of continuity $\omega_f(\delta)$ is the largest change of $f$ over a step of length at most $\delta$ (@def:mcont-modulus). The map is uniformly continuous exactly when $\omega_f(\delta) \to 0$, and Hölder continuous exactly when $\omega_f(\delta) \le C\delta^\alpha$ (@prop:mcont-modulus). For $\sqrt{x}$ on $[0, 1]$ the modulus is $\sqrt{\delta}$ (@ex:mcont-sqrt-modulus). The sliding window of @alg:mcont-modulus computes the modulus of sampled data in linear time.
- For disjoint nonempty closed sets $A$ and $B$, the function $d(x, A)/(d(x, A) + d(x, B))$ is continuous, equal to $0$ exactly on $A$ and to $1$ exactly on $B$ (@prop:mcont-urysohn). So each closed set is the zero set of a continuous function, and disjoint closed sets lie in disjoint open sets (@cor:mcont-closed-sets).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\omega_f(\delta)$ | the modulus of continuity of $f$, the supremum of $d(f(x), f(y))$ over $d(x, y) \le \delta$ | @sec:mcont-uniform |
