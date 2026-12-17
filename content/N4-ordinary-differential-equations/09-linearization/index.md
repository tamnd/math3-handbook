---
title: "Equilibria and linearization"
---

A pendulum with friction has two kinds of rest points: hanging straight down, and balanced straight up. Near the first, every motion swings with less and less amplitude and comes to rest. Near the second, almost every motion falls away, and only a thin set of motions climbs exactly to the top. @fig:lzn-opening shows both in the phase plane, next to the linear systems of Chapter 2 that the derivative of the field gives at each rest point. Near each rest point the two pictures agree. This chapter makes that agreement precise and finds where it breaks down.

::: figure fig:lzn-opening {fig=n4-lzn-opening width=1.0}
The damped pendulum $x_1' = x_2$, $x_2' = -\sin x_1 - x_2/2$. Left: orbits in the window $|x_1| \le 4.4$, $|x_2| \le 2.6$. The equilibria $(0, 0)$ and $(\pm 2\pi, 0)$ attract the orbits near them. Through the saddles $(\pm\pi, 0)$ (open circles) run the curves of points that tend to the saddle (accent) and of points that come from it (dashed accent). Middle: the linear system at $(0, 0)$, a stable focus. Right: the linear system at $(\pi, 0)$, a saddle with its two eigenvector lines.
:::

The linear systems of Chapter 2 are solved by the exponential $e^{tA}$, and their phase portraits come in a few types. A nonlinear system $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ can rarely be solved, but at an equilibrium $\mathbf{p}$ the Jacobian matrix $A = D\mathbf{f}(\mathbf{p})$ gives a linear system, the linearization. The derivative of the flow at $\mathbf{p}$ is $e^{tA}$. If all eigenvalues of $A$ have negative real part, then $\mathbf{p}$ attracts every nearby solution at an exponential rate. We prove this with a norm adapted to $A$. If no eigenvalue lies on the imaginary axis, the equilibrium is hyperbolic. The theorem of Hartman and Grobman then says that near $\mathbf{p}$ the flow is the linear flow seen through a continuous change of coordinates. The stable manifold theorem says that the points that tend to a saddle form a smooth curve or surface, tangent to the stable eigenvectors. We prove it for a planar saddle with a contraction, and a program computes it. When an eigenvalue lies on the imaginary axis, the linearization does not decide: a linear center can become a spiral in either direction. Where an equilibrium loses its hyperbolicity as a parameter moves, the portrait can change. Two such changes are the saddle-node and the Hopf bifurcation, at which a periodic orbit is born.

## Goals

After this chapter you can:

- find the equilibria of a planar system, compute the Jacobian matrix at each, and classify the linearization;
- show that the derivative of the flow at an equilibrium is $e^{tA}$;
- prove that an equilibrium whose eigenvalues all have negative real part attracts nearby solutions exponentially, with an adapted inner product;
- state the theorem of Hartman and Grobman, prove it in dimension one, and say what a topological conjugacy keeps and what it loses;
- state the stable manifold theorem, prove it for a planar saddle by a contraction on functions, and compute stable and unstable manifolds numerically;
- give examples where the linearization does not decide the behaviour;
- recognize a saddle-node and a Hopf bifurcation in a family of planar systems.

## Prerequisites

From Chapter 1 you need equilibria and the derivative test (@def:foe-equilibrium, @prop:foe-sign-test) and bifurcations (@def:foe-bifurcation, @prop:foe-saddle-node). From Chapter 2 you need the solution $e^{tA}$ of a linear system (@thm:lsys-exp-solution) and the classification of planar systems (@thm:lsys-classification). From Chapter 3 you need the flow (@def:exu-flow) and that a solution that stays in a compact set exists for all time (@thm:exu-blowup). From Chapter 4 you need the variational equation (@def:dep-variational) and the derivative of the flow (@thm:dep-differentiable). From N2 you need the Jacobian matrix (@def:jacobian-matrix, @thm:jacobian-represents-derivative), and from N3 Banach's fixed point theorem (@thm:cmap-banach). From A2 you need Schur's theorem (@thm:spec-schur) and the norm near the spectral radius (@lem:man-norm-near-rho).
