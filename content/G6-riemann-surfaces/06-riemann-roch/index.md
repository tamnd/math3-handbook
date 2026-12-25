---
title: The Riemann-Roch theorem
---

The meromorphic functions with at most the poles that a divisor $D$ allows form a vector space $L(D)$ of finite dimension $l(D)$. For $\mathbb{P}^1$, a torus and $y^2 = x^5 - 1$ we found $l(D)$ in Chapter 5. @fig:rroc-opening shows the result: the points leave the line $\deg D + 1 - g$ for small degrees and stay on it for large ones. The Riemann-Roch theorem says that the distance from the line is the dimension of another space of the same kind, $l(K - D)$, where $K$ is a canonical divisor. With this one formula we find all surfaces of genus $0$, equations for all surfaces of genus $1$, and special points on every surface of genus at least $2$.

::: figure fig:rroc-opening {fig=g6-rroc-opening width=1}
The dimension $l(n p)$ as a function of the degree $n$ (dots) and the line $n + 1 - g$ (dashed). (a) $\mathbb{P}^1$, $g = 0$. (b) A torus, $g = 1$. (c) The surface $y^2 = x^5 - 1$ with $p = \infty$, $g = 2$. The vertical bars show the distance from the line, which is $l(K - n p)$.
:::

Section 6.1 states the problem with tables. Section 6.2 proves Riemann's inequality by counting differentials. Section 6.3 measures the obstruction to finding a function with given Laurent tails by a space $H^1(D)$, and proves a first form of the theorem. Section 6.4 identifies this space by residues with a space of differentials, and this gives the theorem. Section 6.5 draws consequences for genus $0$ and $1$, for plane curves and for special divisors. Section 6.6 studies the orders of poles that are possible at one point. Section 6.7 is a link to elliptic curves.

## Goals

After this chapter you can:

- compute $l(D)$ from $\deg D$ and $l(K - D)$, and decide when the second term is $0$;
- decide with residues whether a meromorphic function with given principal parts exists;
- explain each step of the proof: the first cohomology $H^1(D)$, the step from $D$ to $D + p$, $h^1(0) = g$, and Serre duality;
- show that a surface of genus $0$ is $\mathbb{P}^1$, and find the cubic equation of a surface of genus $1$;
- find the holomorphic differentials of a smooth plane curve, and use Clifford's bound for special divisors;
- find the gaps and the weight at a point, by hand and with the Go package `riemannroch`, and locate the Weierstrass points of hyperelliptic surfaces and of two quartics.

## Prerequisites

From Chapter 1 you need @thm:rsurf-compact-constant, @prop:rsurf-onto and smooth projective plane curves (@def:rsurf-projective-curve). From Chapter 2 you need the degree of a map with @cor:brc-simple-pole, the Riemann-Hurwitz formula (@thm:brc-riemann-hurwitz), the genus of a plane curve (@prop:brc-plane-curve-genus), hyperelliptic surfaces (@def:brc-hyperelliptic) and the Klein quartic (@prop:brc-klein-automorphisms). From Chapter 3 you need the operators $\partial$ and $\bar\partial$, Stokes's theorem (@eq:sdf-stokes), residues with the residue theorem (@def:sdf-residue, @thm:sdf-residue-theorem), the degree of a differential (@thm:sdf-degree) and the differentials on plane curves (@thm:sdf-plane-curve-differentials). From Chapter 4 you need $\dim \Omega(X) = g$ (@thm:hodg-dimension), the criterion for $\eta = \bar\partial f$ (@cor:hodg-dbar), differentials with given poles (@thm:hodg-singularities) and the proof of @thm:hodg-functions-exist. From Chapter 5 you need divisors and linear equivalence (@def:divl-divisor, @def:divl-linear-equivalence), canonical divisors (@def:divl-canonical), the spaces $L(D)$ with @thm:divl-dimension-bound, base points, and the map of a linear system (@thm:divl-linear-system-map). From N5 you need the $\wp$-function, as in Chapter 5.
