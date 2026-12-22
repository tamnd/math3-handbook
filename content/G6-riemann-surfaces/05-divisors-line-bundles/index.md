---
title: Divisors and line bundles
---

A polynomial is determined up to a constant factor by its zeros and their multiplicities. The same holds for a meromorphic function on a compact Riemann surface, if the poles are listed too. This list of points with integer coefficients is the divisor of the function. @fig:divl-opening shows it for the two functions $x$ and $y$ on a surface of genus $2$. Not every list with as many zeros as poles belongs to a function. This chapter studies which lists do, how many functions have at most given poles, and how these functions map the surface to projective space.

::: figure fig:divl-opening {fig=g6-divl-opening width=1}
The surface $y^2 = x^5 - 1$. The half turn about the dashed axis is the map $(x, y) \mapsto (x, -y)$. It fixes six points: the point $\infty$, and the five points $Q_0, \dots, Q_4$ with $y = 0$. (a) The function $x$ has simple zeros at $P_+$ on the front and $P_-$ on the back (hollow dot), and a double pole at $\infty$. (b) The function $y$ has simple zeros at the five points $Q_k$ and a pole of order $5$ at $\infty$. The number at $\infty$ is the order there.
:::

Section 5.1 collects examples. Section 5.2 defines divisors, their degree and their classes, and finds the classes on the sphere and on a torus. Section 5.3 studies the vector space $L(D)$ of the functions with poles bounded by $D$. Sections 5.4 and 5.5 give a second view: a divisor is the divisor of a section of a line bundle, and the degree of the bundle is an integral of curvature. Section 5.6 uses a basis of $L(D)$ as homogeneous coordinates and draws the surface in projective space. Section 5.7 is a link to sheaves.

## Goals

After this chapter you can:

- compute the divisor of a function or a differential, on $\mathbb{P}^1$, on a torus and on $y^2 = h(x)$, by hand and with the Go package `divisors`;
- decide when two divisors on $\mathbb{P}^1$ or on $\mathbb{C}/\Lambda$ are linearly equivalent;
- find a basis of $L(D)$ in these examples, and bound $\dim L(D)$ by the degree of $D$ on every compact surface;
- write the transition functions of the line bundle $O(D)$, and pass between its sections and the functions in $L(D)$;
- compute the degree of a line bundle from a hermitian metric;
- find the base points of a linear system and its map to projective space, and prove that $(\wp : \wp' : 1)$ embeds a torus as a cubic curve.

## Prerequisites

From Chapter 1 you need orders of meromorphic functions (@eq:rsurf-order), the identity theorem (@prop:rsurf-identity), @thm:rsurf-compact-constant, the rational functions on $\mathbb{P}^1$ (@prop:rsurf-sphere-functions), projective plane curves (@thm:rsurf-projective-curve) and the surface $y^2 = x^5 - 1$ with @eq:rsurf-second-chart. From Chapter 2 you need the degree of a holomorphic map (@thm:brc-degree, @cor:brc-simple-pole). From Chapter 3 you need differentials and their orders (@def:sdf-meromorphic-differential, @def:sdf-order, @prop:sdf-quotient), their degree (@thm:sdf-degree), the operators $\partial$ and $\bar{\partial}$ (@def:sdf-dolbeault) and residues (@def:sdf-residue). From Chapter 4 you need one theorem: a compact Riemann surface has a meromorphic function that is not constant (@thm:hodg-functions-exist). From N5 you need the $\wp$-function, its differential equation (@thm:ell-differential-equation), and the theorems on the zeros and poles of an elliptic function (@thm:ell-zeros-poles, @thm:ell-abel). From G4 you need vector bundles and transition functions (@def:vbd-vector-bundle, @def:vbd-transition, @thm:vbd-cocycle) and Stokes's theorem (@thm:stk-stokes).
