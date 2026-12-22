---
title: The Abel-Jacobi theorem
---

On a torus $\mathbb{C}/\Lambda$ the differential $dz$ has no zero, and its integral from a base point to $p$ gives back the point $p$ itself, up to a period. @fig:ajac-opening shows this. A surface of genus $g$ has $g$ independent holomorphic differentials. Their integrals together give a vector in $\mathbb{C}^g$, defined up to a lattice of periods, and so a map from the surface to a torus of complex dimension $g$, the Jacobian. This map tells us which divisors of degree $0$ are divisors of functions. Chapter 5 left this question open for $g \geq 2$.

::: figure fig:ajac-opening {fig=g6-ajac-opening width=1}
The integral of $dz$ on the torus $\mathbb{C}/(\mathbb{Z} + \tau\mathbb{Z})$. (a) Two paths from $p_0$ to $p$ on the torus. The solid path is short. The dashed path goes once around the torus before it reaches $p$. (b) The lifts of the paths to the plane end at two points that differ by the period $1$. So $\int_{p_0}^p dz$ is defined up to a period, and modulo $\Lambda$ it is $p - p_0$.
:::

Sections 7.1 to 7.3 treat the torus, a standard choice of $2g$ cycles, and the relations between periods. Section 7.4 defines the Jacobian and the Abel-Jacobi map. Section 7.5 proves Abel's theorem, and Section 7.6 the inversion theorem and that each compact surface of genus $1$ is a torus. Section 7.7 constructs the theta function of a period matrix, and Section 7.8 is a link to elliptic curves.

## Goals

After this chapter you can:

- find intersection numbers of cycles, and a canonical homology basis of $y^2 = h(x)$;
- derive the bilinear relations, and show that the period matrix is symmetric with a positive definite imaginary part;
- compute period matrices by hand for a torus and for $y^2 = x^5 - 1$, and with the Go package `periodmatrix`;
- define the period lattice, the Jacobian and the Abel-Jacobi map;
- prove both directions of Abel's theorem, and decide with integrals whether a divisor is principal;
- describe the symmetric power by charts, prove the Jacobi inversion theorem, and show that a compact surface of genus $1$ is a torus;
- prove the basic properties of the Riemann theta function, and find its zeros in genus $1$.

## Prerequisites

From G5 you need the homology of surfaces (@cor:shom-h1-examples), polygon words (@def:cw-polygon-word), the cup product on a surface (@prop:cup-surfaces) and Poincaré duality (@thm:pdual-closed). From G4 you need de Rham's theorem (@thm:drc-de-rham) and Poincaré duality for forms (@prop:drc-poincare-duality). From this volume you need the genus (@def:rsurf-genus), periods (@def:sdf-period, @thm:sdf-period-map), Stokes's theorem (@eq:sdf-stokes), the differentials on $y^2 = h(x)$ (@prop:sdf-hyperelliptic-differentials), @thm:hodg-dimension, @cor:hodg-dbar, the class group (@eq:divl-class-group) and the Riemann-Roch theorem (@thm:rroc-riemann-roch). From N5 you need elliptic functions and the argument principle.
