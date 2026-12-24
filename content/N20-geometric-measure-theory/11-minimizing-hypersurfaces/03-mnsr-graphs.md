---
title: Graphs
---

We write points of $\mathbb{R}^n$ as $(z, t)$ with $z \in \mathbb{R}^{n-1}$ and $t \in \mathbb{R}$. Let $D \subset \mathbb{R}^{n-1}$ be open and $u \colon D \to \mathbb{R}$ Lipschitz. The set $\{ (z, t) : z \in D, \, t < u(z) \}$ is the region under the graph. By @prop:fper-lipschitz and @prop:arco-surfaces its perimeter in $A \times \mathbb{R}$ is
$$ \int_A \sqrt{1 + |\nabla u|^2} \, dz \qquad \text{for open } A \Subset D , $$ {#eq:mnsr-graph-area}
and its outer normal at $(z, u(z))$ is
$$ \nu = \frac{(-\nabla u, 1)}{\sqrt{1 + |\nabla u|^2}} \qquad \text{for almost every } z \in D . $$ {#eq:mnsr-graph-normal}
A function $u \in C^2(D)$ with least area for its boundary values solves the minimal surface equation of @def:eql-minimal-surface,
$$ \operatorname{div} \frac{\nabla u}{\sqrt{1 + |\nabla u|^2}} = 0 . $$ {#eq:mnsr-equation}
We show two theorems. The first one goes from a minimizer to the equation, and the second one goes back.

## A Lipschitz boundary is smooth

::: theorem thm:mnsr-lipschitz-smooth (Lipschitz implies smooth) {lean="none: Mathlib has no sets of finite perimeter"}
Let $E$ be a minimizer in $U$. Let $D \subset \mathbb{R}^{n-1}$ be an open ball and $J \subset \mathbb{R}$ a bounded open interval with $Z = D \times J \Subset U$. Suppose that $\partial E \cap Z$ is the graph of a Lipschitz function $u \colon D \to J$. Then $u \in C^\infty(D)$, and $u$ solves @eq:mnsr-equation. The set $E \cap Z$ is one of the two sides of the graph in $Z$, up to a null set.
:::

::: proof
*The side.* The parts of $Z$ above and below the graph are connected, and they contain no point of $\partial E$. So each of them lies in $E$ or outside $E$, up to a null set. If both parts were in $E$, or both outside, then $D1_E = 0$ in $Z$, and $\partial E \cap Z$ would be empty. So $E$ is one side. A reflection $t \mapsto -t$ and a complement do not change the claim, so let $E$ be the part below.

*The weak equation.* Let $\varphi \in C_c^\infty(D)$. The function $u$ is continuous with values in $J$, so for small $|s|$ the graph of $u + s\varphi$ over the support of $\varphi$ stays in a compact subset of $Z$. The region under this graph in $Z$, together with $E \setminus Z$, is a competitor. So the function
$$ s \mapsto \int_D \sqrt{1 + |\nabla u + s \nabla\varphi|^2} \, dz $$
has a minimum at $s = 0$. We may differentiate under the integral, since the integrand has a bounded derivative in $s$. This gives
$$ \int_D \frac{\nabla u \cdot \nabla\varphi}{\sqrt{1 + |\nabla u|^2}} \, dz = 0 \qquad \text{for all } \varphi \in C_c^\infty(D) . $$ {#eq:mnsr-weak-equation}

*Smoothness.* The function $G(p) = \sqrt{1 + |p|^2}$ is convex, but the eigenvalues of $D^2G(p)$ tend to $0$ for $|p| \to \infty$. So @thm:edg-smooth does not apply to $G$. Let $M$ be a bound for $|\nabla u|$. In @ex:edg-area there is a function $\tilde G \in C^\infty(\mathbb{R}^{n-1})$ with $\tilde G(p) = G(p)$ for $|p| \le M$, and the eigenvalues of $D^2\tilde G$ lie between two positive constants. Then $\nabla\tilde G(\nabla u) = \nabla G(\nabla u)$ almost everywhere, and $u \in H^1(D)$ is a weak solution of $\operatorname{div} \nabla\tilde G(\nabla u) = 0$. By @thm:edg-smooth $u \in C^\infty(D)$. Now we integrate by parts in @eq:mnsr-weak-equation and get @eq:mnsr-equation at each point.
:::

The proof contains the theorem of De Giorgi, Nash and Moser (@thm:edg-holder) for the derivatives of $u$ and the estimates of Schauder (@thm:esc-higher). A minimizer needs the Lipschitz condition only near the point in question. For $n = 2$ the theorem says that $u$ is affine, because $u'' = 0$ is the equation. So a boundary in the plane consists of straight pieces wherever it is a graph.

## A solution gives a minimizer

::: theorem thm:mnsr-graph-minimizes (Minimal graphs have least perimeter) {lean="none: Mathlib has no sets of finite perimeter"}
Let $G \subset \mathbb{R}^{n-1}$ be open, and let $u \in C^2(G)$ solve the minimal surface equation. Then $E = \{ (z, t) : z \in G, \, t < u(z) \}$ is a minimizer in $G \times \mathbb{R}$.
:::

::: proof
The normal in @eq:mnsr-graph-normal does not contain $t$. So it defines a field on all of $G \times \mathbb{R}$,
$$ X(z, t) = \frac{(-\nabla u(z), 1)}{\sqrt{1 + |\nabla u(z)|^2}} , \qquad |X| = 1 , \qquad \operatorname{div} X = -\operatorname{div} \frac{\nabla u}{\sqrt{1 + |\nabla u|^2}} = 0 . $$ {#eq:mnsr-calibration}
It is of class $C^1$, and $X = \nu_E$ on the graph (@fig:mnsr-calibration). Let $F$ be a competitor in $W$ with $P(F; W) < \infty$, and let $A$ be the closure of $E \Delta F$. Take $\zeta \in C_c^\infty(W)$ with $0 \le \zeta \le 1$ and $\zeta = 1$ in a neighborhood of $A$. On $A$ we have $\operatorname{div}(\zeta X) = \operatorname{div} X = 0$. So $E$ and $F$ give the same integral of $\operatorname{div}(\zeta X)$, and @eq:fper-normal gives
$$ \int \zeta \, d|D1_E| = \int \zeta X \cdot \nu_E \, d|D1_E| = \int \zeta X \cdot \nu_F \, d|D1_F| \le \int \zeta \, d|D1_F| . $$ {#eq:mnsr-calibrated}
Outside $A$ the measures of $E$ and $F$ agree, and $\zeta = 1$ on $A$. So $P(E; A) \le P(F; A)$.
:::

The set $G$ need not be convex, and we ask nothing about the values of $u$ at $\partial G$. The competitor need not be a graph. A field with these three properties is called a *calibration* of the surface: length $1$, divergence $0$, and equal to the normal on the surface. We used this method in @ex:fper-two-arcs, and Chapter 9 has a general form of it.

::: figure fig:mnsr-calibration {fig=n20-mnsr-calibration width=0.9}
The normal field of a graph, moved up and down. The arrows do not depend on the height. For a solution of the minimal surface equation the field has divergence $0$. The dashed line is the boundary of a competitor, and its area is at least the flux of the field through it.
:::

::: example ex:mnsr-scherk (The surface of Scherk)
Let $Q = (-\frac\pi2, \frac\pi2)^2$ and
$$ u(x, y) = \log \frac{\cos x}{\cos y} . $$ {#eq:mnsr-scherk}
Then $u_x = -\tan x$, $u_y = \tan y$, $u_{xy} = 0$, $u_{xx} = -(1 + \tan^2 x)$ and $u_{yy} = 1 + \tan^2 y$. In two variables the equation has the form @eq:eql-lagrange, and
$$ (1 + u_y^2) \, u_{xx} - 2 u_x u_y u_{xy} + (1 + u_x^2) \, u_{yy} = -(1 + \tan^2 y)(1 + \tan^2 x) + (1 + \tan^2 x)(1 + \tan^2 y) = 0 . $$
So the region under the graph is a minimizer in $Q \times \mathbb{R}$. The formula makes sense wherever $\cos x \cos y > 0$. This is the set of the black squares of a chessboard with squares of side $\pi$. In each black square $u$ tends to $-\infty$ at the sides $x = \pm\frac\pi2$ and to $+\infty$ at the sides $y = \pm\frac\pi2$ (@fig:mnsr-scherk). At a corner of the square $u$ has no limit. The normal becomes horizontal at the sides, since $|\nabla u| \to \infty$. No solution of the equation continues $u$ across a side.
:::

::: figure fig:mnsr-scherk {fig=n20-mnsr-scherk width=0.95}
(a) The surface of Scherk over a part of the square $Q$, cut off at the heights $\pm 2.2$. (b) The squares in which $\cos x \cos y > 0$, and the level lines of $u$ in the middle square. On its two diagonals $u = 0$.
:::

What happens for a solution on all of $\mathbb{R}^{n-1}$? By @thm:mnsr-graph-minimizes the region under it is a minimizer in $\mathbb{R}^n$. For $n = 3$ we show in Section 11.7 that it is a half-space, so $u$ is affine. Chapter 12 answers the question in all dimensions.

::: check chk:mnsr-graphs
1. Why does the proof of @thm:mnsr-graph-minimizes fail for the region under a graph if we ask for competitors in $\mathbb{R}^n$ and not in $G \times \mathbb{R}$?
2. Let $E$ be the region under the graph of $|x|$ for $n = 2$. Which step of the proof of @thm:mnsr-lipschitz-smooth shows that $E$ is no minimizer?
3. Find the unit normal of the surface of Scherk at the point over $(0, 0)$ and at the point over $(\frac\pi4, 0)$.
:::
