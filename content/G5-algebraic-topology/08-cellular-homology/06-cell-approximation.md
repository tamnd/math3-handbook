---
title: Cellular approximation
---

A map between CW complexes may cut across the cells in any way. A space-filling curve maps the interval $[0, 1]$, a complex of dimension $1$, onto a square, which is a $2$-cell. Maps that respect the skeleta are easier to handle, and each map is homotopic to one of them.

::: definition def:cell-cellular-map (Cellular map)
Let $X$ and $Y$ be CW complexes. A map $f \colon X \to Y$ is a **cellular map** if $f(X^n) \subseteq Y^n$ for each $n \ge 0$.
:::

::: lean def:cell-cellular-map
:::

The inclusion $\mathbb{R}P^k \to \mathbb{R}P^n$ is cellular, and so is the pinch map $M_g \to M_h$ of @sec:cell-computations. A constant map with its value at a vertex is cellular. The rotation of $S^1$ by an angle that is not $0$ is not cellular for the structure with one vertex, since it moves the vertex into the open $1$-cell.

A cellular map $f$ sends each pair $(X^n, X^{n-1})$ into $(Y^n, Y^{n-1})$. So it induces homomorphisms $f_n \colon C^{\mathrm{CW}}_n(X) \to C^{\mathrm{CW}}_n(Y)$. They commute with the cellular boundaries, since $\partial_n$ and $j_{n-1}$ are natural for maps of pairs. So $(f_n)$ is a chain map, and it induces maps $H^{\mathrm{CW}}_n(X) \to H^{\mathrm{CW}}_n(Y)$. Each isomorphism in the proof of @thm:cell-cellular-singular comes from a map of pairs or from a boundary map. So these maps correspond to $f_* \colon H_n(X) \to H_n(Y)$.

For instance, let $f \colon S^n \to S^n$ be cellular for the structure with one vertex $v$ and one $n$-cell. Then $f_n \colon \mathbb{Z} \to \mathbb{Z}$ is multiplication by $\deg f$. If $f(x) = v$ for all $x$ near the boundary of the cell, then $f_n$ can be read off with local degrees inside the open cell.

::: theorem thm:cell-approximation (Cellular approximation) {lean="none: the proof is long and is left to a later pass"}
Let $f \colon X \to Y$ be a map of CW complexes. Then $f$ is homotopic to a cellular map. If $f$ is already cellular on a subcomplex $A$ of $X$, the homotopy can be chosen to be constant on $A$.
:::

We call this the **cellular approximation theorem**, and we do not prove it here [@hatcher2002, Theorem 4.8]. The proof goes up the skeleta of $X$. Suppose that $f$ is cellular on $X^{n-1}$, and let $e$ be an $n$-cell of $X$. The image of its closed cell is compact, so it meets finitely many cells of $Y$ (@thm:cw-compact-finite). Take one of the largest dimension $k$, and suppose $k > n$. A ball of dimension $n$ cannot fill a cell of dimension $k$ in a controlled way. After a homotopy of $f$ on the cell, rel the boundary sphere, some point $y$ of $e^k$ is not in the image. The proof of this step uses simplicial approximation, the subject of Chapter 12. Then the radial deformation of $e^k \setminus y$ onto its boundary pushes the image out of $e^k$. After finitely many steps, $f$ maps the closed cell into $Y^n$. The homotopy extension property of CW pairs (@thm:cw-hep) extends each homotopy to all of $X$.

::: corollary cor:cell-spheres-homotopy (Maps of a sphere into a larger sphere) {lean="none: the proof needs cellular approximation, which this library has not stated yet"}
Let $0 \le k < n$. Each map $f \colon S^k \to S^n$ is homotopic to a constant map.
:::

::: proof
Give $S^k$ and $S^n$ the structures with one vertex and one cell of top dimension. By @thm:cell-approximation, $f$ is homotopic to a cellular map $g$. Then $g(S^k) = g(X^k)$ lies in the $k$-skeleton of $S^n$, which is the vertex. So $g$ is constant.
:::

This rests on @thm:cell-approximation, which we have only stated. Section 12.3 proves @cor:cell-spheres-homotopy directly, by simplicial approximation. For $k \ge 1$ a direct proof would be easy if $f$ missed a point, since $S^n$ minus a point is contractible. The difficulty is that $f$ may be onto, as for the space-filling curves. In terms of degrees, the corollary says nothing new for $k < n$, since $H_k(S^n) = 0$ anyway. For $k = 1$ it says that $S^n$ is simply connected for $n \ge 2$, which Chapter 2 proved in @prop:fgrp-sphere.

Cellular approximation also gives back @thm:cw-two-skeleton. Let $X$ be a connected CW complex with a vertex $x_0$. A loop at $x_0$ is a map $S^1 \to X$ that is cellular on the vertex of $S^1$. So it is homotopic rel the vertex to a loop in $X^1$, and $\pi_1(X^2, x_0) \to \pi_1(X, x_0)$ is onto. For injectivity, let $\gamma_0$ and $\gamma_1$ be loops in $X^2$ that are homotopic in $X$. The same step, applied inside the complex $X^2$, deforms each $\gamma_i$ in $X^2$, rel the vertex, to a loop in $X^1$. So we may take $\gamma_0$ and $\gamma_1$ in $X^1$. Give the square four vertices, four edges and one $2$-cell. A homotopy from $\gamma_0$ to $\gamma_1$ in $X$ is then a map of the square that is cellular on its boundary. By the second part of @thm:cell-approximation, it is homotopic rel the boundary to a cellular map, whose image lies in $X^2$. So $\gamma_0$ and $\gamma_1$ are homotopic in $X^2$, and the map on $\pi_1$ is injective. In the same way, a map $S^k \to X$ is homotopic to a map into $X^k$. A map $S^k \to X^k$ that sends a base point to a vertex and is nullhomotopic in $X$ is nullhomotopic in $X^{k+1}$.

::: check chk:cell-approximation
1. Give $S^1$ the structure with one vertex. For which angles $\theta$ is the rotation by $\theta$ cellular? For which integers $k$ is $z \mapsto z^k$ cellular?
2. Let $f \colon \mathbb{R}P^2 \to \mathbb{R}P^2$ be cellular. Show that the chain map $f_1$ on $C^{\mathrm{CW}}_1 = \mathbb{Z}$ determines $f_*$ on $H_1$.
3. Use @thm:cell-approximation to show that each map $S^1 \to S^2$ is homotopic to a constant map.
:::
