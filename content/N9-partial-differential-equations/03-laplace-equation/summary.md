---
title: Summary
---

- A function of class $C^2$ is harmonic if and only if its value at each point is its mean over each sphere around the point whose closed ball lies in the set (@thm:plp-mean-value). A continuous function with this property is harmonic, and it has derivatives of all orders (@thm:plp-converse).
- The radial harmonic functions are $A \log r + B$ for $n = 2$ and $A r^{2-n} + B$ for $n \ge 3$ (@prop:plp-radial). Rigid motions and scaling keep harmonic functions harmonic (@prop:plp-rotation).
- On a connected open set a harmonic function with a maximum inside is constant. On each bounded open set the maximum over the closure lies on the boundary (@thm:plp-strong-maximum).
- The Dirichlet problem on a bounded set has at most one solution, and an error in the boundary values does not grow (@cor:plp-uniqueness). Quadratic functions bound the solutions of $-\Delta u = f$ (@prop:plp-bound).
- Let $u$ be harmonic, and let a boundary point have an interior ball in which $u$ is smaller than at the point. Then the outward derivative there is positive, if it exists (@thm:plp-hopf). So the solution of the Neumann problem is unique up to a constant on a connected set (@cor:plp-neumann).
- The derivatives of order $k$ of a harmonic function $u$ at $x$ are at most $(nk/r)^k \max |u|$ (@prop:plp-gradient). So harmonic functions are analytic (@prop:plp-analytic), bounded ones on $\mathbb{R}^n$ are constant (@cor:plp-liouville), and uniform limits are harmonic (@prop:plp-limits).
- For harmonic $u \ge 0$ the maximum over a compact subset of a connected set is at most a constant times the minimum (@thm:plp-harnack). An increasing sequence converges everywhere or nowhere (@cor:plp-harnack-principle).
- A locally integrable function with $\int u \, \Delta\varphi \, dx = 0$ for all test functions is harmonic, after a change on a null set (@thm:plp-weyl).
- Subharmonic functions lie below their means (@def:plp-subharmonic). The maximum of two and the lift on a ball are again subharmonic (@prop:plp-subharmonic-rules, @prop:plp-lift).
- The five-point equations have a discrete maximum principle, and their error is at most $M h^2/48$ if $|u_{xxxx}| \le M$ and $|u_{yyyy}| \le M$ (@prop:plp-five-point). Relaxation converges for $0 < \omega < 2$ (@prop:plp-relax).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $M_u(x, r)$ | the mean of $u$ over the sphere of radius $r$ with center $x$ | @sec:plp-mean-values |
| $\omega_n$ | the volume of the unit ball; the unit sphere has the area $n$ times this number | @sec:plp-mean-values |
| $dS$ | the surface measure of a boundary | @sec:plp-mean-values |
| $\partial_\nu u$ | the derivative in the direction of the outward unit normal | @sec:plp-hopf |
| $C_c^\infty(U)$ | the smooth functions that vanish outside a compact subset of $U$ | @sec:plp-weyl |
| $r_x$ | a radius up to which $v(x)$ is at most the mean of $v$ | @sec:plp-subharmonic |
| $V$ | the harmonic lift of $v$ on a ball | @sec:plp-subharmonic |
| $\Delta_h$ | the five-point Laplacian on a grid with the step $h$ | @sec:plp-discrete |
| $\omega$ | the factor of relaxation | @sec:plp-discrete |
