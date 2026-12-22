---
title: Convex functions
---

Three villages lie on a straight road, at the kilometre marks 1, 2 and 6. They want to dig one well on the road. Where should it be, so that the sum of the distances from the villages to the well is the smallest? With the well at $x$, the sum is
$$ f(x) = \lvert x - 1 \rvert + \lvert x - 2 \rvert + \lvert x - 6 \rvert . $$ {#eq:cvxf-wells}
The graph in @fig:cvxf-opening is a broken line with corners at 1, 2 and 6, and its slopes on the four pieces are $-3$, $-1$, $1$ and $3$. The slope only grows from left to right, so the graph bends only upward: $f$ is convex. The minimum is at the corner $x = 2$, the middle village, with $f(2) = 5$.

::: figure fig:cvxf-opening {fig=c4-cvxf-opening width=0.8}
The sum of the distances @eq:cvxf-wells, with the region above its graph tinted. The five lines through $(2, 5)$ with the slopes $-1$, $-\frac12$, $0$, $\frac12$ and $1$ lie below the graph. The horizontal one shows that $f \ge 5$.
:::

At the minimum $f$ has no derivative, so the test $f'(x) = 0$ does not apply. Lines below the graph take its place. The slopes of the two pieces at $2$ are $-1$ and $1$, so each line through $(2, 5)$ with a slope between $-1$ and $1$ stays below the graph. The horizontal line is one of them, and it proves that $f(x) \ge 5$ for all $x$. In the words of @sec:cvxf-subgradients, $0$ is a subgradient of $f$ at $2$, and this shows that $2$ is a minimizer.

This chapter studies convex functions on $\mathbb{R}^n$. @sec:cvxf-definition ties them to the convex sets of Chapter 1 by the epigraph, the region above the graph, and @sec:cvxf-operations and @sec:cvxf-first-order give the ways to prove convexity. @sec:cvxf-strong-smooth bounds how much a function bends by two constants $\mu$ and $L$, which control the speed of the gradient methods of Chapter 6. @sec:cvxf-subgradients treats functions with corners, @sec:cvxf-conjugate describes a convex function by the lines below its graph, and @sec:cvxf-quasiconvex treats the functions whose sublevel sets are convex.

The programs are in `examples/C4/convfn/`. Each figure is drawn by a program in `figs/C4/` that checks its numbers.

## Goals

After this chapter you can:

- prove that a function is convex from the definition, from its epigraph, by the rules for sums, maxima and compositions, or by its Hessian;
- find the constants $\mu$ and $L$ of a strongly convex and smooth function, and use the descent lemma;
- compute subgradients and subdifferentials, and test a point for a minimum by $0 \in \partial f(x)$;
- compute the conjugates of the standard functions, and use the Fenchel-Young inequality;
- compute a conjugate on a grid in linear time;
- decide whether a function is quasiconvex or log-concave.

## Prerequisites

From N1 you need the [[convex-function|convex functions]] of one variable and Jensen's inequality (@def:convex-function, @prop:jensen-finite). From N2 you need the [[gradient|gradient]] and the [[hessian-matrix|Hessian matrix]] (@def:gradient, @def:hessian), the mean value inequality (@thm:mean-value-inequality) and Fermat's rule (@thm:fermat-rn). You also need the [[convex-function-rn|convex functions]] of several variables with their tests and minima (@def:convex-function-rn, @prop:ext-convex-tangent, @prop:ext-convex-hessian, @thm:convex-critical-global) and the existence of minima of coercive functions (@prop:ext-coercive-min). From N3 you need [[lipschitz-map|Lipschitz maps]] (@def:mcont-lipschitz). From A1 you need [[positive-semidefinite|positive semidefinite]] matrices (@def:positive-semidefinite), the Rayleigh quotient (@thm:rayleigh), the singular value decomposition (@thm:svd) and the [[condition-number|condition number]] (@def:condition-number). From A2 you need the theorem of Courant and Fischer (@thm:man-courant-fischer). From Chapter 1 you need convex combinations and polyhedra (@lem:cvxs-combinations, @prop:cvxs-intersection-halfspaces), the projection and the separation and supporting hyperplanes (@thm:cvxs-projection, @eq:cvxs-obtuse, @thm:cvxs-separation, @thm:cvxs-supporting).
