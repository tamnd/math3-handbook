---
title: Summary
---

- The parallel body $Q + tB$ of a cube has a volume that is a polynomial in $t$ (@ex:mixv-cube). A polytope has $n \operatorname{vol}(P) = \sum_u h_P(u) |F(P, u)|_{n-1}$ (@prop:mixv-cone-formula), and its facets are balanced (@prop:mixv-closed).
- The volume of $\lambda_1 K_1 + \dots + \lambda_m K_m$ is a homogeneous polynomial of degree $n$ in $\lambda \ge 0$ (@thm:mixv-polynomial). Its symmetric coefficients are the mixed volumes, and alternating sums of volumes give them (@prop:mixv-alternating).
- Mixed volumes are symmetric, linear in each body, invariant under translations, continuous, nonnegative and monotone (@thm:mixv-rules). They are positive exactly for bodies with independent segments (@prop:mixv-positive). Minkowski's first inequality holds (@thm:mixv-first).
- Boxes give permanents (@prop:mixv-boxes), zonotopes give sums of determinants (@thm:mixv-zonotope), and mixed volumes of Newton polytopes count the zeros of generic systems (@thm:mixv-bernstein, stated without proof).
- $nV(K_1, \dots, K_{n-1}, L) = \int h_L \, dS(K_1, \dots, K_{n-1}, \cdot)$ for exactly one measure, the mixed area measure (@thm:mixv-area-measure). The ball has $S_B = \sigma$ (@prop:mixv-ball-measure).
- Steiner's formula $\operatorname{vol}(K + tB) = \sum_j \binom{n}{j} W_j(K) t^j$ (@thm:mixv-steiner) gives the quermassintegrals and the intrinsic volumes, which do not depend on the space (@prop:mixv-intrinsic).
- Cauchy's formula gives the mean area of the shadows as a multiple of $S(K)$ (@thm:mixv-cauchy). Kubota's formula gives $V_j$ as a multiple of the mean volume of the projections to subspaces of dimension $j$ (@thm:mixv-kubota).
- If $h_K$ is of class $C^2$, then $S_K$ has the density $\det H_K$ and $\operatorname{vol}(K) = \frac1n \int h_K \det H_K \, d\sigma$. Mixed area measures have mixed discriminants as densities (@thm:mixv-smooth).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\kappa_n$ | the volume of the unit ball $B$ of $\mathbb{R}^n$ | @sec:mixv-opening |
| $U(P)$ | the set of outer unit normals of the facets of a polytope $P$ | @sec:mixv-cones |
| $\lvert A \rvert_k$ | the $k$-dimensional volume of a set $A$ in a $k$-dimensional affine subspace | @sec:mixv-cones |
| $V(K_1, \dots, K_n)$ | the mixed volume of $n$ convex bodies | @sec:mixv-polynomial |
| $V(K[j], L[n - j])$ | the mixed volume with $j$ copies of $K$ and $n - j$ copies of $L$ | @sec:mixv-polynomial |
| $v(F_1, \dots, F_{n-1})$ | the mixed volume of faces in a hyperplane | @sec:mixv-rules |
| $S(K_1, \dots, K_{n-1}, \cdot)$ | the mixed area measure | @sec:mixv-area |
| $S_K$ | the area measure $S(K, \dots, K, \cdot)$ of $K$ | @sec:mixv-area |
| $W_j(K)$ | the $j$-th quermassintegral $V(K[n - j], B[j])$ | @sec:mixv-steiner |
| $S(K)$ | the surface area $nW_1(K)$ | @sec:mixv-steiner |
| $V_j(K)$ | the $j$-th intrinsic volume | @sec:mixv-steiner |
| $M_j(K)$ | the mean volume of the projections of $K$ to subspaces of dimension $j$ | @sec:mixv-projections |
| $H_K(u)$ | the restriction of $D^2 h_K(u)$ to $u^\perp$ | @sec:mixv-smooth |
| $D(A_1, \dots, A_k)$ | the mixed discriminant of $k$ linear maps | @sec:mixv-smooth |
