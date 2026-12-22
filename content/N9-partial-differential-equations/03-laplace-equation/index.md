---
title: "The Laplace equation: mean values and the maximum principle"
---

A square metal plate has one side held at temperature $1$ and the other three sides at temperature $0$. After a long time the temperature no longer changes. What is it at the center of the plate? No calculation with series is needed: it is $\frac14$. @fig:plp-opening shows the whole plate.

::: figure fig:plp-opening {fig=n9-plp-opening width=0.55}
The steady temperature of a square with the top side at $1$ and the other sides at $0$. The curves join points of equal temperature. At the center the temperature is $\frac14$, and no point inside is as hot as the top side or as cold as the other sides.
:::

The steady temperature solves the Laplace equation. Its solutions, the harmonic functions, have one property from which nearly all the others follow: the value at a point is the mean of the values over each sphere around it. So a harmonic function has no hot spot inside. It is determined by its boundary values. It has derivatives of all orders, and it cannot oscillate fast.

N5 proved much of this in the plane with holomorphic functions. In $\mathbb{R}^n$ there are no holomorphic functions to help, and the mean value property takes their place. Most of the proofs use only means and connected sets, so they also work for other equations and on a grid.

## Goals

After this chapter you can:

- prove the mean value property in $\mathbb{R}^n$, and use it in both directions;
- apply the maximum principle on sets that are connected and on sets that are not;
- show that the Dirichlet problem has at most one solution, and bound the solution by quadratic functions;
- prove Hopf's lemma, and use it for the Neumann problem;
- estimate the derivatives of a harmonic function by its size;
- compare the values of a positive harmonic function with Harnack's inequality;
- recognize a harmonic function from an integral identity;
- work with subharmonic functions and their lifts;
- solve the Laplace equation on a grid, with a bound for the error.

## Prerequisites

From N2 you need Taylor's formula, the volume $\omega_n$ of the unit ball and the divergence theorem (@thm:taylor-higher-order-rn, @thm:volume-ball, @thm:gauss-general). From N3 you need compact and connected sets in $\mathbb{R}^n$ (@thm:mcon-open-path-connected). From N6 you need polar coordinates, dominated convergence and mollifiers (@thm:cvar-polar, @thm:mct-dominated, @prop:lsp-mollify). N5 has the results in the plane (@thm:harm-mean-value, @thm:harm-dirichlet-disc). They serve as examples, and no proof depends on them unless the text says so.

$U$ is an open set in $\mathbb{R}^n$ with $n \ge 2$, $\partial U$ is its boundary, and $\nu$ is the outward unit normal. $B(x, r)$ is the open ball, and $\bar B(x, r)$ is the closed ball. Functions are real, unless the text says otherwise.
