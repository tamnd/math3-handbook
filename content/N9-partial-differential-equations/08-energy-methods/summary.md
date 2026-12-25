---
title: Summary
---

- Multiply the equation by $u$ or by $u_t$, integrate by parts, and read the sign (@def:pne-energy-method). For the difference of two solutions this gives uniqueness.
- Solutions of $-\Delta u = f$ of class $C^2$ on $\bar U$ are unique for Dirichlet and Robin conditions, and unique up to a constant on each component for Neumann conditions (@prop:pne-elliptic).
- A harmonic function of class $C^2$ on $\bar U$ has the least Dirichlet integral among all functions with its boundary values (@thm:pne-dirichlet). But there are continuous boundary values for which all these integrals are infinite (@prop:pne-hadamard).
- In the energy space $V(U)$ the energy $\frac12 D(v) - \int_U f v \, dx$ has exactly one minimum for each $f \in L^2(U)$, on every bounded open set. It is the weak solution of $-\Delta u = f$ (@thm:pne-weak).
- The energy of a wave on a bounded set with fixed or free edge is constant, and the solution is unique (@thm:pne-wave-uniqueness).
- The energy in a cone that shrinks with the speed $1$ does not increase (@thm:pne-cone). So waves have finite speed in every dimension. In $\mathbb{R}^3$ the Cauchy problem is well posed (@cor:pne-wave-r3).
- For heat with cold walls $\lVert u \rVert^2$ falls at least with the rate $2\lambda_1$, and $D(u) \le \frac{\lVert g \rVert^2}{2t}$ (@prop:pne-heat-decay). The logarithm of $\lVert u \rVert$ is convex, so the past is unique (@thm:pne-backward).
- Damping gives exponential decay on a bounded set, and the best damping is $2\sqrt{\lambda_1}$ (@prop:pne-damped). On the line the two halves of the energy become equal (@prop:pne-equipartition).
- Crank-Nicolson decreases the norm for every step (@prop:pne-crank). Leapfrog keeps a discrete energy, which is positive for $\lambda < 1$ (@prop:pne-leapfrog).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $D(v)$ | the Dirichlet integral of $v$ | @sec:pne-laplace |
| $D(u, v)$ | the integral of the product of the gradients of $u$ and $v$ | @sec:pne-counterexample |
| $J(v)$ | the energy of $v$ with the source $f$ | @sec:pne-counterexample |
| $E(t)$ | the energy of a wave at the time $t$ | @sec:pne-waves |
| $e(t)$ | the energy in the slice of a cone at the time $t$ | @sec:pne-cone |
| $\langle V, W \rangle$ | the discrete inner product of two rows | @sec:pne-schemes |
| $E^{k+1/2}$ | the discrete energy of the leapfrog rows $k$ and $k + 1$ | @sec:pne-schemes |
