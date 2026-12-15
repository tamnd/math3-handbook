---
title: The contraction mapping principle and its uses
---

Many equations of analysis have the form $x = f(x)$, where the unknown $x$ is a number, a vector, a function or a set. A solution is a fixed point of $f$. If $f$ brings points closer together by a fixed factor, a simple method finds the solution: start anywhere and apply $f$ again and again. In @fig:cmap-opening the iterates of the cosine on $[0, 1]$ go round a spiral, and they converge to the one point where the graph meets the diagonal.

::: figure fig:cmap-opening {fig=n3-cmap-opening width=0.6}
The iterates $x_{n+1} = \cos x_n$ from $x_0 = 0$. A vertical step goes from $x_n$ to the graph, and a horizontal step goes back to the diagonal, at the point $x_{n+1}$. The steps shrink by a factor of at most $\sin 1 \approx 0.84$, and the spiral closes on the fixed point $p \approx 0.739$.
:::

N1 proved this method on a closed interval. The proof used only the distance and the completeness of the line, so it works in each complete metric space. This is the contraction mapping principle of Banach. The chapter proves it with two bounds on the error, and then applies it in the complete spaces of the earlier chapters.

In a Banach space of operators the principle gives the Neumann series, which inverts $I - T$ when $T$ is small. In $\mathbb{R}^n$ it gives the Jacobi iteration for linear systems. In $C[a, b]$ it solves integral equations, and with them the initial value problem $y' = f(t, y)$, $y(a) = y_0$. A weighted norm makes the integral operator a contraction on the whole interval, so the solution exists wherever $f$ is a Lipschitz function of $y$. The same bounds show that the solution depends continuously on the data.

The last application is to sets. The nonempty compact sets of a complete space form a complete space, with the Hausdorff distance. A finite family of contractions acts on this space as one contraction, and its fixed point is a fractal such as the Cantor set, the Sierpiński triangle or a fern. The chapter ends with fixed points that come from compactness and connectedness, and not from a contraction.

## Goals

After this chapter you can:

- check that a map is a contraction, and find its fixed point by iteration with an a priori or an a posteriori bound on the error;
- invert $I - T$ by the Neumann series, and solve a diagonally dominant linear system by the Jacobi iteration;
- solve Fredholm and Volterra integral equations by iteration;
- prove the Picard-Lindelöf theorem on a whole interval with a weighted norm, and bound the effect of a change of the data;
- compute Hausdorff distances, and find the attractor of an iterated function system;
- draw an attractor with a program, by the chaos game and by iteration of sets.

## Prerequisites

From Chapter 3 you need complete spaces and the geometric steps of a Cauchy sequence (@def:cmpl-complete, @prop:cmpl-geometric-steps, @thm:cmpl-closed-subspace). From Chapters 4 and 5 you need compact sets, total boundedness and Lipschitz maps (@def:cpt-compact, @cor:cpt-closed-totally-bounded, @thm:mcont-compact-image, @def:mcont-lipschitz). From Chapter 7 you need Banach spaces, the space $L(V)$ and integral operators (@def:nsp-banach-space, @thm:nsp-ck-banach, @thm:nsp-absolute-series, @thm:nsp-bounded-continuous, @sec:nsp-operators). From N1 you need fixed points on an interval, the trapezoidal rule, and the initial value problem with Grönwall's inequality (@thm:contraction-fixed-point, @thm:trapezoidal-error, @thm:picard-lindelof, @thm:gronwall).
