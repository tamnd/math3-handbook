---
title: Summary
---

- The transform in $x$ turns an equation with constant coefficients into one ordinary equation in $t$ for each frequency. Testing with a solution that runs backwards proves uniqueness (@lem:fpde-product).
- $K_t * f$ solves the heat equation for each $f \in \mathcal{S}'(\mathbb{R}^n)$, and it tends to $f$ in the sense that fits $f$, but not in the norm of $L^\infty$ (@thm:fpde-heat). It is smooth for $t > 0$ (@cor:fpde-heat-smoothing), and it is unique among solutions of polynomial growth (@prop:fpde-heat-uniqueness).
- The wave equation has the factors $\cos(2\pi t|\xi|)$ and $\frac{\sin(2\pi t|\xi|)}{2\pi|\xi|}$ (@thm:fpde-wave). For $n = 1$ this is d'Alembert's formula (@prop:fpde-dalembert). The energy is constant (@prop:fpde-wave-energy).
- $P_y * f$ is the only bounded harmonic function on the half-plane with the bounded continuous boundary values $f$ (@thm:fpde-half-plane). Its conjugate has the boundary values $Hf$ (@prop:fpde-conjugate).
- A Fourier multiplier of temperate growth acts on $\mathcal{S}'$, and a bounded one on $L^2$ (@def:fpde-multiplier). For $u - \Delta u = f$ the solution has two derivatives more than $f$ (@thm:fpde-elliptic).
- The free Schrödinger equation keeps every $H^s$ norm (@thm:fpde-schrodinger), while $|u| \le (4\pi|t|)^{-n/2} \lVert f \rVert_1$ (@prop:fpde-dispersion).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $K_t$ | the heat kernel on the whole space | @sec:fpde-heat |
| $C_t$ | the factor of the position in the wave equation | @sec:fpde-wave |
| $S_t$ | the factor of the velocity in the wave equation | @sec:fpde-wave |
| $E(t)$ | the energy of a wave at the time $t$ | @sec:fpde-wave |
| $P_y$ | the Poisson kernel for the half-plane | @sec:fpde-half-plane |
| $\tilde P_y$ | the conjugate kernel for the half-plane | @sec:fpde-half-plane |
| $T_m$ | the operator with the multiplier $m$ | @sec:fpde-multipliers |
| $h_t$ | the multiplier of the free Schrödinger equation | @sec:fpde-schrodinger |
| $g_z$ | the heat kernel at a complex time $z$ | @sec:fpde-schrodinger |
