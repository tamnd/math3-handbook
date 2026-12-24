---
title: Summary
---

- The variation $|Du|(U)$ is a supremum over vector fields (@def:fper-bv). It is the total variation of a vector measure $Du$ (@prop:fper-derivative). The perimeter of $E$ is the variation of $1_E$ (@def:fper-perimeter), and for a Lipschitz boundary it is the area (@prop:fper-lipschitz).
- The perimeter is lower semicontinuous (@prop:fper-semicontinuous). A limit can lose perimeter, as the pixel sets do, but it cannot gain any.
- Smooth functions approximate a BV function with convergence of the variations (@thm:fper-approximation). Sets in a ball with bounded perimeters have a convergent subsequence (@thm:fper-compactness).
- The variation of $u$ is the integral of the perimeters of its superlevel sets (@thm:fper-coarea). So smooth sets approximate each set of finite measure and perimeter (@cor:fper-smooth-sets).
- For $n \ge 2$ the smaller part of a ball has at most the measure $(C(n) P(E; B))^{n/(n-1)}$ (@thm:fper-relative).
- At a point of the reduced boundary both sides have positive density (@lem:fper-density), and the blow-ups tend to a half-space. The reduced boundary is rectifiable, and $|D1_E| = \mathcal{H}^{n-1} \llcorner \partial^*E$ (@thm:fper-degiorgi).
- The reduced boundary, the points of density $\frac12$ and the essential boundary are the same up to a null set for $\mathcal{H}^{n-1}$ (@thm:fper-federer). This gives the Gauss-Green formula (@cor:fper-gauss-green).
- The perimeters of union and intersection have at most the sum $P(E) + P(F)$ (@prop:fper-union).
- With fixed data outside a bounded open set there is a set of least perimeter (@thm:fper-plateau). On a grid it is a minimum cut (@alg:fper-min-cut).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $Du$ | the derivative of a function $u$ of bounded variation, a vector measure | @sec:fper-definition |
| $\lvert Du \rvert(V)$ | the variation of $u$ in the open set $V$ | @sec:fper-definition |
| $P(E; U)$ | the perimeter of a set $E$ in the open set $U$, and $P(E)$ for $U = \mathbb{R}^n$ | @sec:fper-definition |
| $\nu_E$ | the outer normal of a set $E$ | @sec:fper-reduced |
| $\partial^*E$ | the reduced boundary of a set $E$ | @sec:fper-reduced |
| $E^{(t)}$ | the set of the points of density $t$ of a set $E$ | @sec:fper-gauss-green |
| $\partial^eE$ | the essential boundary of a set $E$ | @sec:fper-gauss-green |
