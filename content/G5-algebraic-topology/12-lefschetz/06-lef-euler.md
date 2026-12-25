---
title: Fixed points and the Euler characteristic
---

For a map homotopic to the identity, the Lefschetz number is the Euler characteristic. So the theorem turns into statements on $\chi$: about maps that move every point, about flows, and about free actions of groups.

## Maps homotopic to the identity

For a retract $X$ of a finite simplicial complex, put $\chi(X) = \sum_k (-1)^k b_k(X)$. By @eq:cell-euler-betti this is the Euler characteristic of @def:cell-euler when $X$ is a finite CW complex.

::: theorem thm:lef-euler (Maps homotopic to the identity) {lean="none: the proof needs the Lefschetz fixed point theorem, which Mathlib does not have"}
Let $X$ be a retract of a finite simplicial complex, and let $f \colon X \to X$ be homotopic to the identity. If $\chi(X) \neq 0$, then $f$ has a fixed point. In particular, if a closed manifold $M$ has a map homotopic to the identity without fixed points, then $\chi(M) = 0$.
:::

::: proof
By parts 1 and 2 of @prop:lef-homotopy-invariance, $L(f) = L(\mathrm{id}) = \chi(X)$. Apply @thm:lef-lefschetz. A closed manifold is compact, so it is a retract of a finite simplicial complex by the fact quoted in Section 12.4.
:::

The torus has $\chi = 0$ and the translations of Section 12.1 move every point. The sphere $S^{2n}$ has $\chi = 2$, so each map homotopic to the identity has a fixed point. A closed orientable surface $M_g$ with $g \ge 2$ has $\chi = 2 - 2g < 0$, so the same holds there. Hopf proved a converse for closed connected smooth manifolds: if $\chi(M) = 0$, there is a tangent field without zeros [@hopf1927]. Moving each point a short way along it gives a map homotopic to the identity without fixed points.

## Flows

A flow on a space $X$ is a map $\varphi \colon X \times \mathbb{R} \to X$, written $\varphi_t(x)$, with $\varphi_0 = \mathrm{id}$ and $\varphi_{s + t} = \varphi_s \circ \varphi_t$. A point $x$ is stationary if $\varphi_t(x) = x$ for all $t$. The solutions of an autonomous differential equation on a compact manifold give a flow, and its stationary points are the zeros of the field.

::: corollary cor:lef-flow (Flows and the Euler characteristic) {lean="none: the proof needs the Lefschetz fixed point theorem, which Mathlib does not have"}
Let $X$ be a retract of a finite simplicial complex with $\chi(X) \neq 0$. Then each flow on $X$ has a stationary point.
:::

::: proof
Each $\varphi_t$ is homotopic to $\varphi_0 = \mathrm{id}$, by $s \mapsto \varphi_{s t}$. By @thm:lef-euler, the set $F_k$ of the fixed points of $\varphi_{1/2^k}$ is not empty. It is closed, as the set where two maps to a Hausdorff space agree. A fixed point of $\varphi_{1/2^{k+1}}$ is fixed by $\varphi_{1/2^k} = \varphi_{1/2^{k+1}} \circ \varphi_{1/2^{k+1}}$, so $F_{k+1} \subseteq F_k$. The space $X$ is compact, so some point $x$ lies in all $F_k$. Then $\varphi_t(x) = x$ for each dyadic $t = m / 2^k$ with $m \in \mathbb{Z}$. The dyadic numbers are dense in $\mathbb{R}$, and $t \mapsto \varphi_t(x)$ is continuous, so $\varphi_t(x) = x$ for all $t$.
:::

So a flow on the torus may have no stationary point, as the flow $\varphi_t(x) = x + t c$ of @fig:lef-flow shows, and a flow on $S^2$ or on $M_2$ cannot. For $S^{2n}$ this is the hairy ball theorem once more, with flows in place of fields. A field $v$ on $S^{2n}$ without zeros would also give $f(x) = (x + v(x)) / |x + v(x)|$, homotopic to the identity by $(x + s v(x)) / |x + s v(x)|$. A fixed point of $f$ would need $v(x)$ parallel to $x$, so $v(x) = 0$. Then $L(f) = \chi(S^{2n}) = 2$ contradicts @thm:lef-lefschetz.

::: figure fig:lef-flow {fig=g5-lef-flow width=0.85}
(a) The flow $\varphi_t(x) = x + t c$ on the torus $\mathbb{R}^2 / \mathbb{Z}^2$, with $c = (1, \sqrt{2})$ drawn on the unit square. Each orbit is a line of slope $\sqrt{2}$, and no point is stationary. (b) The flow of the field $v(x) = (-x_2, x_1, 0)$ on $S^2$, which turns about the vertical axis. The poles are stationary, as @cor:lef-flow demands for $\chi(S^2) = 2$.
:::

## Free actions of finite groups

A group $G$ acts freely on $X$ if $g x \neq x$ for all $x$ and all $g \neq 1$. Then each map $x \mapsto g x$ with $g \neq 1$ has no fixed point. If $G$ is finite and $X$ is Hausdorff, the quotient map $X \to X / G$ is a covering map (@lem:covr-finite-free).

::: proposition prop:lef-free-action (Free actions) {lean="none: the proof needs the Lefschetz fixed point theorem, which Mathlib does not have"}
Let a finite group $G$ act freely on a retract $X$ of a finite simplicial complex.

1. For each $g \neq 1$, the map $x \mapsto g x$ has $L(g) = 0$.
2. Let $X$ be a connected finite CW complex. Suppose that each $g \in G$ maps each cell onto a cell, and that no $g \neq 1$ maps a cell onto itself. Then $X / G$ is a finite CW complex whose cells are the images of the cells of $X$, and $\chi(X) = |G| \, \chi(X / G)$.
3. If $X = S^{2n}$ with $n \ge 1$, then $|G| \le 2$. So a group of order at least $3$ has no free action on $S^{2n}$.
:::

::: proof
Part 1 is @thm:lef-lefschetz. In part 2, $G$ permutes the $n$-cells of $X$, and each orbit has $|G|$ cells, since no $g \neq 1$ fixes a cell. We take as known that the orbits are the cells of a CW structure on $X / G$. So $X / G$ has $c_n / |G|$ cells of dimension $n$, where $c_n$ counts the $n$-cells of $X$, and the formula follows. It agrees with @prop:cell-covering-euler for the covering $X \to X / G$ of $|G|$ sheets. For part 3, each $g$ acts by a homeomorphism of $S^{2n}$, of degree $\pm 1$. By part 1 and @eq:lef-sphere, $0 = L(g) = 1 + \deg g$ for $g \neq 1$, so $\deg g = -1$. The map $g \mapsto \deg g$ from $G$ to $\{ \pm 1 \}$ is a homomorphism by @thm:cell-degree-properties, and its kernel is $\{ 1 \}$. So $|G| \le 2$.
:::

The antipodal map gives a free action of $\mathbb{Z}/2$ on $S^{2n}$, with the quotient $\mathbb{R}P^{2n}$. With the CW structure of two cells in each dimension, swapped by the antipodal map, part 2 reads $2 = 2 \cdot 1$. For odd spheres the bound fails: $\mathbb{Z}/m$ acts freely on $S^3 \subseteq \mathbb{C}^2$ by $(z_1, z_2) \mapsto (\zeta z_1, \zeta z_2)$ with $\zeta = e^{2 \pi i / m}$, with a lens space as the quotient (@eq:covr-lens-action). There each $g$ has degree $1$ and $L(g) = 1 - 1 = 0$.

::: check chk:lef-euler
1. Which closed orientable surfaces have a flow without stationary points?
2. Show that $\mathbb{Z}/2 \times \mathbb{Z}/2$ has no free action on $S^2$.
3. Let $\mathbb{Z}/3$ act freely on a connected finite CW complex $X$, with each element mapping each cell onto a cell. Show that $3$ divides $\chi(X)$.
:::
