---
title: Stein manifolds and Cartan's theorems A and B
---

Take the shell $1 \le |x| \le 2$ in $\mathbb{C}^2$ and glue each point $x$ of the inner sphere to the point $2x$ of the outer sphere, as in @fig:stei-hopf. The result $X$ has no edge, and near each point it looks like an open set in $\mathbb{C}^2$. So the local theory of the last three chapters holds on it.

::: figure fig:stei-hopf {fig=n15-stei-hopf width=0.75}
A shell in $\mathbb{C}^2$, drawn in the plane of the points $(z, w)$ with real $z$ and $w$. The arrows take the inner sphere to the outer one by $x \mapsto 2x$. Each orbit of this map has one point in the shell, or two points on its edges.
:::

Which holomorphic functions does $X$ have? Only the constants: $X$ is compact, and the maximum principle forbids all others. No global function separates two points of $X$, and no global function gives a coordinate at a point. On $X$ the local theory never becomes global.

The curve $\{zw = 1\}$ in $\mathbb{C}^2$ is the other extreme. All polynomials in $z$ and $w$ are functions on it. We shall see that each holomorphic function on it extends to $\mathbb{C}^2$, and that each problem of a certain type which is solvable near each point is solvable on the whole curve.

What must a manifold have so that local solutions can be joined to a global one? Karl Stein gave conditions, and Cartan and Serre proved two theorems from them. Theorem A says that there are enough global sections. Theorem B says that the obstruction to joining, a cohomology group, is $0$. In this chapter we prove both, first on boxes in $\mathbb{C}^m$ and then on each Stein manifold.

## Goals

After this chapter you can:

- decide for many manifolds whether they are Stein manifolds;
- compute the cohomology of the sheaf $\mathcal{O}$ by $\bar\partial$, and by Laurent series on a cover;
- split an invertible holomorphic matrix into two factors, one for each of two boxes;
- prove Theorems A and B, first on boxes and then on Stein manifolds;
- extend functions from an analytic set, divide by functions without common zeros, and solve the second problem of Cousin when topology allows it.

## Prerequisites

Chapter 1: @def:hsev-submanifold, @prop:hsev-dbar, @prop:hsev-equations, @thm:hsev-identity, @thm:hsev-inverse, @thm:hsev-maximum, @thm:hsev-poincare. Chapter 2: @cor:hart-isolated, @cor:hart-polydisc, @thm:hart-laurent.

Chapter 3: @def:dhol-hull, @prop:dhol-hull, @thm:dhol-cartan-thullen. Chapter 4: @thm:plsh-holomorphy. Chapter 5: @cor:dbar-local, @lem:dbar-weyl.

Chapter 7: @thm:wprp-closure. Chapter 8: @def:aset-analytic. Chapter 9: @lem:ochr-near, @cor:ochr-calculus, @thm:ochr-cartan, @lem:ochr-quotient, @def:ochr-space.

A10, for the cohomology of sheaves: @thm:drvf-flasque, @thm:drvf-acyclic, @thm:drvf-mayer-vietoris, @thm:drvf-milnor, @thm:drvf-lim, @prop:drvf-mittag-leffler, @prop:drvf-closed, @prop:drvf-locally-zero, @prop:lexh-filtered, @thm:chcx-five, @cor:grss-leray-cover, @prop:grss-cech-h1. A6: @cor:jrad-lift-generators.

G4: @thm:pou-partition-exists, @lem:pou-compact-exhaustion, @thm:stk-stokes, @lem:drc-homotopy-formula.

A function is holomorphic *near* a set $K$ if it is holomorphic on some open set that contains $K$. All sheaves are sheaves of abelian groups. $H^q(X, \mathcal{F})$ is the cohomology of the sheaf $\mathcal{F}$ on $X$, and $\mathcal{O}$ is the sheaf of the holomorphic functions on $X$.

The programs are in `examples/N15/cartan-lemma/`.
