---
title: The Abel-Jacobi theorem
---

On a torus $\mathbb{C}/\Lambda$ the differential $dz$ has no zero, and its integral from a base point to $p$ gives back the point $p$ itself, up to a period. @fig:ajac-opening shows this. A surface of genus $g$ has $g$ independent holomorphic differentials. We integrate all of them at once. The result is a vector in $\mathbb{C}^g$, defined up to a lattice of periods, and so a map from the surface to a torus of complex dimension $g$, the Jacobian of the surface. This map tells us which divisors of degree $0$ are divisors of functions. Chapter 5 left this question open for $g \geq 2$.

::: figure fig:ajac-opening {fig=g6-ajac-opening width=1}
The integral of $dz$ on the torus $\mathbb{C}/(\mathbb{Z} + \tau\mathbb{Z})$. (a) Two paths from $p_0$ to $p$ on the torus. The solid path is short. The dashed path goes once around the torus before it reaches $p$. (b) The lifts of the paths to the plane end at two points that differ by the period $1$. So $\int_{p_0}^p dz$ is defined up to a period, and modulo $\Lambda$ it is $p - p_0$.
:::

Section 7.1 rewrites the results on the torus as statements about integrals. Section 7.2 chooses $2g$ cycles that cross each other in a standard way. Section 7.3 finds the relations between the periods of two closed forms, and the period matrix. Section 7.4 defines the Jacobian and the Abel-Jacobi map. Section 7.5 proves Abel's theorem, and Section 7.6 proves that each point of the Jacobian comes from $g$ points of the surface. As a consequence, each compact surface of genus $1$ is a torus. Section 7.7 constructs the theta function of a period matrix. Section 7.8 is a link to elliptic curves.

## Goals

After this chapter you can:

- find intersection numbers of cycles, and a canonical homology basis of $y^2 = h(x)$;
- derive the bilinear relations for closed forms, and use them to show that the period matrix is symmetric and has a positive definite imaginary part;
- compute period matrices by hand for a torus and for $y^2 = x^5 - 1$, and with the Go package `periodmatrix`;
- explain why the periods form a lattice in $\mathbb{C}^g$, and define the Jacobian and the Abel-Jacobi map;
- prove both directions of Abel's theorem, and decide with integrals whether a divisor is principal;
- describe the symmetric power of a surface by charts, and prove the Jacobi inversion theorem;
- show that a compact surface of genus $1$ is a torus;
- prove the convergence and the transformation rules of the Riemann theta function, and find its zeros in genus $1$.

## Prerequisites

From G5 you need the first homology of surfaces (@cor:shom-h1-examples), polygon words (@def:cw-polygon-word), the cup product on a surface (@prop:cup-surfaces), and Poincaré duality with the intersection form (@thm:pdual-closed, @def:pdual-intersection-form). From G4 you need de Rham's theorem (@thm:drc-de-rham) and Poincaré duality for forms (@prop:drc-poincare-duality). From Chapter 1 you need the genus (@def:rsurf-genus). From Chapter 3 you need periods (@def:sdf-period, @thm:sdf-period-map), Stokes's theorem (@eq:sdf-stokes), the positivity theorem (@thm:sdf-positivity) and the differentials on $y^2 = h(x)$ (@prop:sdf-hyperelliptic-differentials). From Chapter 4 you need @thm:hodg-dimension and @cor:hodg-dbar. From Chapter 5 you need divisors, the class group (@eq:divl-class-group) and the classes on a torus (@prop:divl-torus-classes). From Chapter 6 you need the Riemann-Roch theorem (@thm:rroc-riemann-roch) and @prop:rroc-canonical. From N5 you need elliptic functions and the argument principle.
