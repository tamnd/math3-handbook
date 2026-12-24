---
title: "Bochner's method: harmonic forms and Killing fields"
---

In this chapter $R(X, Y)Z = \nabla_X \nabla_Y Z - \nabla_Y \nabla_X Z - \nabla_{[X, Y]} Z$, so the unit sphere has curvature $+1$. On the flat torus the form $dx$ is closed, and it has the length $1$ at each point. On a surface of genus $2$ each $1$-form has a zero, in every metric (@fig:boch-opening).

::: figure fig:boch-opening {fig=g8-boch-opening width=1.0}
Level lines of harmonic $1$-forms $\omega$: $\omega(v) = 0$ for each tangent vector $v$ of a line. (a) The form $2 \, dx + dy$ on the flat torus. Opposite sides of the square are glued. (b) A surface of genus $2$ in $\mathbb{R}^3$, seen from above. The lower half is the mirror image. Near the cross point the lines form a saddle: there $\omega = 0$. The second zero is below it.
:::

Harmonic forms are the shortest closed forms of their classes. The method of Bochner computes the second derivative of their length. The answer contains the Ricci curvature. If $\operatorname{Ric} \ge 0$ on a compact manifold, then each harmonic $1$-form has constant length, and there are at most $n$ independent ones. So curvature bounds the first Betti number, which belongs to topology. The same method treats Killing fields for $\operatorname{Ric} \le 0$, and it gives a lower bound for the first eigenvalue of the Laplace operator.

## Goals

After this chapter you can:

- compute $\delta\omega$ and $\Delta_H\omega$, and decide whether a form is harmonic;
- prove that a class of closed forms has at most one harmonic form, and that it is the shortest one;
- derive the formula of Weitzenböck and the formula of Bochner;
- bound $b_1$ for $\operatorname{Ric} \ge 0$, and use the bound to exclude such metrics;
- show that the isometry group of a compact manifold with $\operatorname{Ric} < 0$ is finite;
- prove the estimate of Lichnerowicz and the case of equality;
- compute first eigenvalues and harmonic forms with a program.

## Prerequisites

Chapter 2: the divergence (@prop:lcc-divergence), the [[riemannian-hessian|Hessian]] and the Killing equation (@prop:lcc-killing). Chapter 4: [[ricci-curvature|Ricci curvature]] and the [[curvature-operator|curvature operator]]. Chapter 5: [[jacobi-field|Jacobi fields]]. Chapter 6: the isometry group (@prop:hori-isometry-compact). Chapter 10: the theorem of Killing and Hopf (@thm:scc-killing-hopf). G4: the [[exterior-derivative-on-manifold|exterior derivative]] and the [[de-rham-cohomology|cohomology of de Rham]]. A2: the [[hodge-star|Hodge star]].
