---
title: Covering maps and lifting
---

This section names the property of the five examples and proves the lifting theorems of Section 2.5 for it.

## Covering maps

::: definition def:covr-covering (Covering map)
Let $p \colon \tilde{X} \to X$ be a map. An open set $U \subseteq X$ is **evenly covered** by $p$ when $p^{-1}(U)$ is a union of disjoint open sets $V_\alpha$ and $p$ maps each $V_\alpha$ homeomorphically onto $U$. The sets $V_\alpha$ are the sheets over $U$. The map $p$ is a **covering map** when each point of $X$ has an evenly covered open neighbourhood. Then $\tilde{X}$, with the map $p$, is a **covering space** of $X$. For $x \in X$ the set $p^{-1}(x)$ is the fiber over $x$.
:::

::: lean def:covr-covering
:::

@fig:covr-evenly-covered shows an evenly covered set. An open subset of an evenly covered set is evenly covered. We do not ask $p$ to be onto, and the fiber over a point may be empty. A covering map is a local homeomorphism: each point $\tilde{x}$ lies in a sheet $V$, and $p$ maps $V$ homeomorphically onto an open set. So $p$ is an open map, and the fibers are discrete subspaces of $\tilde{X}$.

::: figure fig:covr-evenly-covered {fig=g5-covr-evenly-covered width=0.8}
An evenly covered set. The base $X$ is at the bottom, with an open set $U$. Above it, $p^{-1}(U)$ is a union of three disjoint open sets $V_1$, $V_2$ and $V_3$, and the arrows show that $p$ maps each of them onto $U$. The point $x$ of $U$ has one preimage in each sheet.
:::

::: lemma lem:covr-sheets-constant (The number of sheets) {lean="none: this library has not stated it yet"}
Let $p \colon \tilde{X} \to X$ be a covering map. The number of points of the fiber $p^{-1}(x)$ is locally constant in $x$. If $X$ is connected, it is the same for all $x \in X$, and if also $\tilde{X}$ is not empty, then $p$ is onto.
:::

::: proof
Let $U$ be an evenly covered open set. Each sheet over $U$ meets the fiber over a point $x \in U$ in exactly one point, and the sheets are disjoint. So for all $x \in U$ the fiber has as many points as there are sheets over $U$. For each cardinal $\kappa$, the set of the points $x$ whose fiber has $\kappa$ points is thus open. These sets are disjoint and cover $X$. If $X$ is connected, one of them is $X$ (@prop:tcon-clopen). If $\tilde{X}$ is not empty, some fiber is not empty, and then no fiber is empty.
:::

For connected $X$ this number is the number of sheets of $p$, and $p$ is an $n$-sheeted covering when it is $n$. The trivial covering $X \times D \to X$, $(x, d) \mapsto x$, with $D$ a discrete space, has $|D|$ sheets, and $X$ itself is evenly covered. Each homeomorphism is a $1$-sheeted covering map.

The map $p$ of @eq:fgrp-p, restricted to the open interval $(0, 3)$, is a local homeomorphism onto $S^1$ but not a covering map. The fiber over $p(\frac12)$ has the three points $\frac12$, $\frac32$ and $\frac52$, but the fiber over $(1, 0)$ has only the two points $1$ and $2$. This contradicts @lem:covr-sheets-constant.

## Lifting

::: definition def:covr-lift (Lift of a map)
Let $p \colon \tilde{X} \to X$ be a covering map and let $f \colon Y \to X$ be a map. A **lift** of $f$ is a map $\tilde{f} \colon Y \to \tilde{X}$ with $p \circ \tilde{f} = f$.
:::

::: lean def:covr-lift
:::

::: proposition prop:covr-unique-lift (Uniqueness of lifts)
Let $p \colon \tilde{X} \to X$ be a covering map, let $Y$ be a connected space, and let $\tilde{f}_1, \tilde{f}_2 \colon Y \to \tilde{X}$ be two lifts of the same map $f \colon Y \to X$. If $\tilde{f}_1$ and $\tilde{f}_2$ agree at one point, then $\tilde{f}_1 = \tilde{f}_2$.
:::

::: proof
Let $A$ be the set of the points $y \in Y$ with $\tilde{f}_1(y) = \tilde{f}_2(y)$. Let $y \in Y$, let $U$ be an evenly covered neighbourhood of $f(y)$, and let $V_1$ and $V_2$ be the sheets over $U$ that hold $\tilde{f}_1(y)$ and $\tilde{f}_2(y)$. The set $N = \tilde{f}_1^{-1}(V_1) \cap \tilde{f}_2^{-1}(V_2)$ is an open neighbourhood of $y$.

If $y \in A$, then $V_1 = V_2$. For $z \in N$ the points $\tilde{f}_1(z)$ and $\tilde{f}_2(z)$ lie in $V_1$ and have the same image $f(z)$, and $p$ is injective on $V_1$, so they are equal. Thus $N \subseteq A$. If $y \notin A$, then $V_1 \ne V_2$, since $p$ is injective on a sheet and the two points have the same image. The sheets are disjoint, so $\tilde{f}_1(z) \ne \tilde{f}_2(z)$ for all $z \in N$. Thus $N$ does not meet $A$. So $A$ is open and closed. It is not empty, and $Y$ is connected, so $A = Y$.
:::

::: lean prop:covr-unique-lift
:::

The main theorem of this section is the general form of @prop:fgrp-homotopy-lifting, with the same proof.

::: theorem thm:covr-homotopy-lifting (Homotopy lifting)
Let $p \colon \tilde{X} \to X$ be a covering map, let $F \colon Y \times I \to X$ be a map, and let $\tilde{f} \colon Y \to \tilde{X}$ be a lift of $y \mapsto F(y, 0)$. There is exactly one lift $\tilde{F} \colon Y \times I \to \tilde{X}$ of $F$ with $\tilde{F}(y, 0) = \tilde{f}(y)$ for all $y \in Y$.
:::

::: proof
*Lifts near one point.* Fix $y_0 \in Y$. Each point $(y_0, t)$ has an open neighbourhood $N_t \times J_t$, with $J_t$ an open interval of $I$, that $F$ maps into an evenly covered set. The sets $J_t$ cover the compact interval $I$, so finitely many of them cover it, say for $t$ in a finite set $S$. Let $N$ be the intersection of the sets $N_t$ for $t \in S$. By @thm:cpt-lebesgue-number there are points $0 = t_0 < t_1 < \dots < t_m = 1$ such that each $[t_{i-1}, t_i]$ lies in one of the intervals $J_t$, $t \in S$. Then $F$ maps $N \times [t_{i-1}, t_i]$ into an evenly covered set $U_i$.

We define $\tilde{F}$ on $N \times [0, t_i]$ for $i = 0, 1, \dots, m$ in turn, and we make $N$ smaller at each step. For $i = 0$ we put $\tilde{F}(y, 0) = \tilde{f}(y)$. Let $i \ge 1$, and let $\tilde{F}$ be a lift of $F$ on $N \times [0, t_{i-1}]$. Let $V_i$ be the sheet over $U_i$ that holds $\tilde{F}(y_0, t_{i-1})$. The map $y \mapsto \tilde{F}(y, t_{i-1})$ is continuous on $N$, so we may replace $N$ by the smaller open neighbourhood of $y_0$ on which this map takes values in $V_i$. On $N \times [t_{i-1}, t_i]$ we put
$$ \tilde{F}(y, t) = (p|_{V_i})^{-1} (F(y, t)) . $$ {#eq:covr-sheet-inverse}
At $t = t_{i-1}$ both definitions give the one point of $V_i$ over $F(y, t_{i-1})$, so they agree. The two pieces are closed in $N \times [0, t_i]$, so $\tilde{F}$ is continuous there, by @thm:tmap-pasting. After $m$ steps we have an open neighbourhood $N_{y_0}$ of $y_0$ and a lift $\tilde{F}_{y_0}$ of $F$ on $N_{y_0} \times I$ with $\tilde{F}_{y_0}(y, 0) = \tilde{f}(y)$.

*Uniqueness on the segments.* For each $y$, the path $t \mapsto F(y, t)$ in $X$ has at most one lift that starts at $\tilde{f}(y)$, by @prop:covr-unique-lift, since $I$ is connected. So two lifts of $F$ that agree on $Y \times \{0\}$ agree on each segment $\{y\} \times I$. This proves that $\tilde{F}$ is unique.

*Gluing.* By the uniqueness on the segments, the lifts $\tilde{F}_{y_0}$ and $\tilde{F}_{y_1}$ agree on $(N_{y_0} \cap N_{y_1}) \times I$. So they define one function $\tilde{F}$ on $Y \times I$. It is continuous, since it is continuous on each open set $N_{y_0} \times I$, and these sets cover $Y \times I$.
:::

::: lean thm:covr-homotopy-lifting
:::

The theorem says that each covering map has the **homotopy lifting property**. The case in which $Y$ is a point gives the lifting of paths, and the case $Y = I$ gives the lifting of homotopies of paths.

::: corollary cor:covr-path-lifting (Path lifting)
Let $p \colon \tilde{X} \to X$ be a covering map, let $f$ be a path in $X$, and let $\tilde{x} \in p^{-1}(f(0))$. There is exactly one lift $\tilde{f}$ of $f$ with $\tilde{f}(0) = \tilde{x}$.
:::

::: proof
Apply @thm:covr-homotopy-lifting with $Y$ a point and $F(y, t) = f(t)$.
:::

::: lean cor:covr-path-lifting
:::

This is the **path lifting property** of covering maps.

::: corollary cor:covr-path-homotopy (Lifts of homotopic paths)
Let $p \colon \tilde{X} \to X$ be a covering map, and let $f$ and $g$ be paths in $X$ with $f \simeq g$ rel $\partial I$. Let $\tilde{f}$ and $\tilde{g}$ be their lifts from the same point $\tilde{x}$. Then $\tilde{f}(1) = \tilde{g}(1)$, and $\tilde{f} \simeq \tilde{g}$ rel $\partial I$.
:::

::: proof
Let $F \colon I \times I \to X$ be a homotopy rel $\partial I$ from $f$ to $g$, with $F(s, 0) = f(s)$ and $F(s, 1) = g(s)$. By @thm:covr-homotopy-lifting with $Y = I$, it has a lift $\tilde{F}$ with $\tilde{F}(s, 0) = \tilde{f}(s)$. The path $t \mapsto \tilde{F}(0, t)$ lifts the constant path at $f(0)$ and starts at $\tilde{x}$. The constant path at $\tilde{x}$ is such a lift, so by @prop:covr-unique-lift, $\tilde{F}(0, t) = \tilde{x}$ for all $t$. In the same way $\tilde{F}(1, t) = \tilde{f}(1)$ for all $t$. The path $s \mapsto \tilde{F}(s, 1)$ lifts $g$ and starts at $\tilde{x}$, so it is $\tilde{g}$. Thus $\tilde{g}(1) = \tilde{F}(1, 1) = \tilde{f}(1)$, and $\tilde{F}$ is a homotopy rel $\partial I$ from $\tilde{f}$ to $\tilde{g}$.
:::

::: lean cor:covr-path-homotopy
:::

## The action on a fiber

From now on we fix a basepoint $x_0 \in X$ and a point $\tilde{x}_0$ of the fiber $p^{-1}(x_0)$. Let $\tilde{x} \in p^{-1}(x_0)$ and let $f$ be a loop at $x_0$. We put
$$ \tilde{x} \cdot [f] = \tilde{f}(1) , \quad \text{where } \tilde{f} \text{ is the lift of } f \text{ with } \tilde{f}(0) = \tilde{x} . $$ {#eq:covr-fiber-action}
The point $\tilde{f}(1)$ lies over $f(1) = x_0$. It depends only on the class $[f]$, by @cor:covr-path-homotopy. The lift of a product $f \cdot g$ from $\tilde{x}$ is the lift of $f$ from $\tilde{x}$ followed by the lift of $g$ from $\tilde{x} \cdot [f]$. So $\tilde{x} \cdot ([f] [g]) = (\tilde{x} \cdot [f]) \cdot [g]$, and the constant loop acts as the identity. This is a right action of $\pi_1(X, x_0)$ on the fiber, since in $f \cdot g$ the loop $f$ runs first. For the line over the circle, $\tilde{x} \cdot [f] = \tilde{x} + \deg f$.

::: proposition prop:covr-injective (The induced map is injective)
Let $p \colon (\tilde{X}, \tilde{x}_0) \to (X, x_0)$ be a covering map. Then $p_* \colon \pi_1(\tilde{X}, \tilde{x}_0) \to \pi_1(X, x_0)$ is injective. Its image $H$ consists of the classes $[f]$ of the loops $f$ at $x_0$ whose lift from $\tilde{x}_0$ is a loop, so $H$ is the stabilizer of $\tilde{x}_0$ for the action @eq:covr-fiber-action.
:::

::: proof
Let $\tilde{f}$ be a loop at $\tilde{x}_0$ with $p_* [\tilde{f}] = 1$. Then $p \circ \tilde{f}$ is homotopic rel $\partial I$ to the constant loop $c$ at $x_0$. The lift of $p \circ \tilde{f}$ from $\tilde{x}_0$ is $\tilde{f}$, and the lift of $c$ from $\tilde{x}_0$ is the constant loop. By @cor:covr-path-homotopy they are homotopic rel $\partial I$, so $[\tilde{f}] = 1$.

If the lift $\tilde{f}$ of $f$ from $\tilde{x}_0$ is a loop, then $[f] = p_* [\tilde{f}]$ lies in $H$. Conversely, let $[f] = p_* [\tilde{g}]$ for a loop $\tilde{g}$ at $\tilde{x}_0$. The lift of $p \circ \tilde{g}$ from $\tilde{x}_0$ is $\tilde{g}$, a loop. Since $f \simeq p \circ \tilde{g}$ rel $\partial I$, the lift of $f$ from $\tilde{x}_0$ ends at the same point $\tilde{x}_0$, by @cor:covr-path-homotopy.
:::

::: lean prop:covr-injective
:::

::: proposition prop:covr-sheets (The number of sheets) {lean="none: this library has not stated it yet"}
Let $p \colon (\tilde{X}, \tilde{x}_0) \to (X, x_0)$ be a covering map with $\tilde{X}$ and $X$ path-connected, and let $H = p_* \pi_1(\tilde{X}, \tilde{x}_0)$. The map $H [f] \mapsto \tilde{x}_0 \cdot [f]$ is a bijection from the set of the right cosets of $H$ in $\pi_1(X, x_0)$ to the fiber $p^{-1}(x_0)$. So the number of sheets of $p$ is the index $[\pi_1(X, x_0) : H]$.
:::

::: proof
For loops $f$ and $g$ at $x_0$, the rules of a right action give $\tilde{x}_0 \cdot [f] = \tilde{x}_0 \cdot [g]$ exactly when $\tilde{x}_0 \cdot [f] [g]^{-1} = \tilde{x}_0$. By @prop:covr-injective this holds exactly when $[f] [g]^{-1} \in H$, that is when $H [f] = H [g]$. So the map is well defined and injective. Let $\tilde{x} \in p^{-1}(x_0)$. Since $\tilde{X}$ is path-connected, there is a path $\tilde{f}$ from $\tilde{x}_0$ to $\tilde{x}$. Then $f = p \circ \tilde{f}$ is a loop at $x_0$, its lift from $\tilde{x}_0$ is $\tilde{f}$, and so $\tilde{x}_0 \cdot [f] = \tilde{x}$. Thus the map is onto. The map $g H \mapsto H g^{-1}$ is a bijection from the left cosets to the right cosets, so their number is the index of @def:cos-index.
:::

This is the orbit-stabilizer theorem (@thm:act-orbit-stabilizer) for the right action on the fiber, which is transitive.

::: example ex:covr-sheets-examples (Sheets and subgroups)
For the power map $p_n(z) = z^n$ of @ex:covr-power, $p_n \circ \omega_1 = \omega_n$, so $(p_n)_*$ maps the generator $[\omega_1]$ of $\pi_1(S^1) \cong \mathbb{Z}$ to $[\omega_n] = n$ (@thm:fgrp-circle). Thus $H = n \mathbb{Z}$, of index $n$, and $p_n$ has $n$ sheets. For the line over the circle, $\mathbb{R}$ is contractible, so $H = 0$, and the fiber $\mathbb{Z}$ is in bijection with $\pi_1(S^1)$. This bijection is the degree of @def:fgrp-loop-degree.

For the tree over the figure eight, $\Gamma$ is its own maximal tree, so $\pi_1(\Gamma)$ is trivial by @thm:svk-graph-free, and so is $H$. The action sends the vertex $1$ to the vertex $1 \cdot [w] = w$, so @prop:covr-sheets gives the bijection between $F_2$ and the vertices.
:::

The subgroup $H$ depends on the choice of $\tilde{x}_0$ in the fiber, but only up to conjugacy.

::: lemma lem:covr-conjugate (Changing the point of the fiber) {lean="none: this library has not stated it yet"}
Let $p \colon \tilde{X} \to X$ be a covering map, let $\tilde{x}_0, \tilde{x}_1 \in p^{-1}(x_0)$, and let $\tilde{x}_1 = \tilde{x}_0 \cdot [g]$. Then
$$ p_* \pi_1(\tilde{X}, \tilde{x}_1) = [g]^{-1} \, p_* \pi_1(\tilde{X}, \tilde{x}_0) \, [g] . $$ {#eq:covr-conjugate}
If $\tilde{X}$ is path-connected, the subgroups $p_* \pi_1(\tilde{X}, \tilde{x})$ for the points $\tilde{x}$ of the fiber form a full conjugacy class of subgroups of $\pi_1(X, x_0)$.
:::

::: proof
Let $\tilde{g}$ be the lift of $g$ from $\tilde{x}_0$, a path to $\tilde{x}_1$. By @thm:fgrp-basepoint, each loop class at $\tilde{x}_1$ is $\beta_{\tilde{g}} [\tilde{f}] = [\bar{\tilde{g}} \cdot \tilde{f} \cdot \tilde{g}]$ for a loop $\tilde{f}$ at $\tilde{x}_0$. Its image under $p_*$ is $[g]^{-1} \, p_* [\tilde{f}] \, [g]$. This proves @eq:covr-conjugate. If $\tilde{X}$ is path-connected, each $[g]$ occurs: $\tilde{x}_0 \cdot [g]$ is some point of the fiber, and by the proof of @prop:covr-sheets each point of the fiber has this form.
:::

::: check chk:covr-lifting
1. Let $p \colon \tilde{X} \to X$ be a covering map and let $A \subseteq X$ be a subspace. Is the restriction $p^{-1}(A) \to A$ a covering map?
2. For the map $z \mapsto z^3$, compute $1 \cdot [\omega_1]$, $1 \cdot [\omega_2]$ and $1 \cdot [\omega_3]$, with the action @eq:covr-fiber-action.
3. Use @prop:covr-sheets to show that a covering map $p \colon \tilde{X} \to X$ of path-connected spaces with $X$ simply connected has one sheet.
:::
