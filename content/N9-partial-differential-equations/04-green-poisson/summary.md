---
title: Summary
---

- The function $\Phi$ is the potential of a point charge $1$, with the flux $-1$ of $\nabla\Phi$ through each sphere around it (@def:pgn-phi, @ex:pgn-flux).
- For $f$ of class $C^1$ that vanishes outside a ball, the Newtonian potential is of class $C^2$ and solves $-\Delta u = f$ (@thm:pgn-newtonian).
- A smooth function is determined by its Laplacian in $U$ and by its values and normal derivatives on $\partial U$ (@thm:pgn-representation). With the Green's function the normal derivatives are not needed (@def:pgn-green, @eq:pgn-green-solution).
- The Green's function is unique and not negative. It is positive if $U$ is connected, and it is symmetric if it is smooth up to a smooth boundary (@prop:pgn-symmetry).
- Image charges give the Green's function of the half-space, of the quarter-plane and of the ball (@prop:pgn-half-space, @ex:pgn-quarter-plane, @eq:pgn-ball-green).
- Poisson's integral solves the Dirichlet problem in a ball for each continuous boundary function (@thm:pgn-poisson-ball). The solution is unique and depends continuously on the data (@thm:pgn-dirichlet-ball).
- The formula gives Harnack's inequality with the best constants (@prop:pgn-harnack) and the reflection principle (@prop:pgn-reflection). The Kelvin transform exchanges the inside and the outside of a sphere (@prop:pgn-kelvin).
- The supremum of all subharmonic functions below the data is harmonic (@thm:pgn-perron). A barrier makes a boundary point regular (@lem:pgn-barrier).
- The Dirichlet problem has a solution for all continuous data if and only if all boundary points are regular. An exterior ball at each boundary point is enough (@thm:pgn-regular).
- An isolated boundary point and the tip of a thin spine are not regular (@ex:pgn-punctured-ball, @ex:pgn-spine). For $n \ge 3$ Wiener's criterion decides all cases (@rem:pgn-wiener).
- Charges outside a region give a function that is exactly harmonic, and the error on the boundary bounds the error inside (@alg:pgn-charges, @eq:pgn-error-bound).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Phi$ | the potential of a point charge 1 at the origin | @sec:pgn-opening |
| $G(x, y)$ | the Green's function of a region, with the pole $x$ | @sec:pgn-representation |
| $h_x$ | the harmonic function with the values of the potential on the boundary | @sec:pgn-representation |
| $\mathbb{R}^n_+$ | the points whose last coordinate is positive | @sec:pgn-half-space |
| $x^*$ | the mirror image of $x$ in the plane where the last coordinate is 0 | @sec:pgn-half-space |
| $P(x, y)$ | the Poisson kernel of the half-space | @sec:pgn-half-space |
| $\tilde x$ | the image point of $x$ in a sphere | @sec:pgn-ball |
| $K(x, y)$ | the Poisson kernel of a ball | @sec:pgn-ball |
| $\mathcal{K}u$ | the Kelvin transform of $u$ | @sec:pgn-consequences |
| $S_g$ | the subharmonic functions that are at most $g$ on the boundary | @sec:pgn-perron |
| $u_g$ | the Perron solution for the data $g$ | @sec:pgn-perron |
| $\operatorname{cap}(E)$ | the capacity of a compact set $E$ | @sec:pgn-irregular |
