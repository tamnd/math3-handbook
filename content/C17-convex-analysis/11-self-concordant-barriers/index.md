---
title: "Self-concordant barriers"
---

The [[logarithmic-barrier|logarithmic barrier]] $-\log x$ measures each step by the distance to the wall at $0$. In this ruler a step of length less than $1$ never leaves $(0, \infty)$, the Hessian changes by a bounded factor along it, and the slope has the size $1$ everywhere. This chapter finds these three facts for each closed [[self-concordant-function|self-concordant]] function and for each barrier. With them Newton's method gets a count of steps that does not depend on the coordinates. The parameter of a barrier then measures how hard a set is for the path-following methods of Chapter 12. The cones of conic programs have barriers whose conjugates are barriers for the dual cones. We show that no barrier of the cube has a parameter less than $n$. The interior of each closed convex set in $\mathbb{R}^n$ with interior points and no line has an $(n + 1)$-barrier, which comes from a Laplace transform. The programs are in `examples/C17/barriers/`. They run damped Newton on polygons, and they check the parameters and third moments of the examples.

::: figure fig:scbr-ruler {fig=c17-scbr-ruler width=0.8}
The intervals of @sec:scbr-opening, $\{ y : \lVert y - x \rVert_x < 1 \} = (0, 2x)$ for $-\log x$ at the points $x = 2^k$. Each one fits in $(0, \infty)$, and each one is the unit ball of the ruler at its centre.
:::

## Goals

After this chapter you can:

- compare Hessians at nearby points with the Dikin ellipsoid, and bound a function from above and below by $\omega$ and $\omega_*$;
- count the damped and the full Newton steps by the decrement;
- build barriers with the sum rule and with affine maps, and find the analytic centre with its two ellipses;
- prove the identities of a logarithmically homogeneous barrier, and find the conjugate barrier of a cone;
- prove lower bounds for the parameter from the corners of a set;
- prove that the logarithm of the Laplace transform of a dual cone is a barrier with parameter $n$.

## Prerequisites

From C4 you need self-concordant functions and their calculus (@def:ipm-self-concordant, @prop:ipm-self-concordant-calculus) and the barriers of the Lorentz and the semidefinite cones (@prop:ipm-socp-barrier). You also need the damped Newton method with its decrement (@def:qnwt-decrement, @thm:qnwt-damped). From Chapter 8 you need proper cones (@def:cprg-proper-cone), and from Chapter 1 polars and the bipolar theorem (@def:csep-polar, @thm:csep-bipolar). From Chapter 2 you need conjugates (@def:lcvf-conjugate). From N6 you need the theorems of monotone convergence, Fatou, Tonelli and of the change of variables, with integrals that depend on a parameter (@thm:mct-parameter-derivative). From N3 you need the inverse function theorem (@thm:bder-inverse-function).

In this chapter $Q \subseteq \mathbb{R}^n$ is a nonempty open convex set and $\langle \cdot , \cdot \rangle$ is the standard inner product. For a function $\phi$ on $Q$ we write $\phi'(x)$ for the gradient, $\phi''(x)$ for the Hessian and $D^3 \phi(x)$ for the third derivative. For symmetric matrices, $A \preceq B$ means that $B - A$ is positive semidefinite.
