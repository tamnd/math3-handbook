---
title: Stein manifolds and Cartan's theorems A and B
---

Take the shell $1 \le |x| \le 2$ in $\mathbb{C}^2$ and glue each point $x$ of the inner sphere to the point $2x$ of the outer sphere, as in @fig:stei-hopf. The result $X$ has no edge, and near each point it looks like an open set in $\mathbb{C}^2$. So the local theory of the last three chapters holds on it.

::: figure fig:stei-hopf {fig=n15-stei-hopf width=0.75}
A shell in $\mathbb{C}^2$, drawn in the plane of the points $(z, x)$ with real $z$ and $x$. The arrows take the inner sphere to the outer one by $x \mapsto 2x$. Each orbit of this map has one point in the shell, or two points on its edges.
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

PREREQ

The programs are in `examples/N15/cartan-lemma/`.
