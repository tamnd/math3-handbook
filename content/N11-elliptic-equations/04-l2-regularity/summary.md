---
title: Summary
---

- For $u \in H_0^2(U)$ the integrals of $|D^2 u|^2$ and of $(\Delta u)^2$ are equal (@eq:edq-identity). Regularity theory extends this bound to weak solutions, which have only one derivative at the start.
- For $1 < p < \infty$ a function has a weak derivative $\partial_k u \in L^p(U)$ with the norm at most $K$ if its difference quotients have norms of at most $K$ on all $V \Subset U$ (@prop:edq-quotients). For $p = 1$ this is false (@ex:edq-step).
- The energy of a solution in $B_\rho$ is at most $\frac{C}{(R - \rho)^2}$ times the integral of $u^2$ over $B_R$, if $f = 0$ (@prop:edq-caccioppoli).
- If $A$ is Lipschitz and $f \in L^2(U)$, a weak solution is in $H^2(V)$ for each $V \Subset U$ (@thm:edq-interior). Test with $-D_k^{-h}(\zeta^2 D_k^h u)$. For a coefficient with a jump this is false (@ex:edq-jump).
- By induction $f \in H^k$ and smooth coefficients give $u \in H^{k+2}$ inside $U$, and smooth data give a smooth solution (@thm:edq-interior-smooth).
- Up to a boundary of class $C^2$ the same is true for $u \in H_0^1(U)$ (@thm:edq-boundary). Flatten the boundary, use difference quotients along it, and take the last derivative from the equation (@lem:edq-half-ball).
- For a smooth domain and smooth data the weak solution is the classical solution of N9 (@cor:edq-classical).
- In a sector with the angle $\omega$ the function $r^{\pi/\omega} \sin \frac{\pi\theta}{\omega}$ is harmonic and $0$ on the sides. It is in $H^2$ if and only if $\omega \le \pi$ (@prop:edq-corner).
- In every bounded convex domain $\lVert D^2 u \rVert \le \lVert \Delta u \rVert$ for $u \in H_0^1(U)$ with $\Delta u \in L^2(U)$ (@thm:edq-convex). The reason is the sign of the curvature in @lem:edq-curvature.
- In a convex polygon linear finite elements have the order $h$ in the energy norm and the order $h^2$ in $L^2$ (@thm:edq-l2-error). In the L-shaped domain the orders are $\frac23$ and $\frac43$, and a graded mesh repairs them (@ex:edq-rates).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $D_k^h u$ | the difference quotient of a function in the direction $k$ with the step $h$ | @sec:edq-quotients |
| $\Phi$ | the map that flattens the boundary near one of its points | @sec:edq-boundary |
| $S_\omega$ | the sector with the angle $\omega$ and the radius 1, as $S_{\omega}$ | @sec:edq-corners |
| $s$ | the corner function $r^\alpha \sin(\alpha\theta)$ of a sector | @sec:edq-corners |
| $\alpha$ | the exponent $\pi/\omega$ of the corner function in a sector with the angle $\omega$ | @sec:edq-corners |
| $H$ | the sum of the curvatures of the boundary at one of its points | @sec:edq-corners |
