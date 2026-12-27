---
title: The lifting criterion
---

A path always lifts, but the identity of $S^1$ has no lift to $\mathbb{R}$, since the lift of $\omega_1$ is not a loop. This section gives a test in terms of fundamental groups.

## The criterion

Recall from G1 that a space is locally path-connected when each neighbourhood of each point holds a path-connected open neighbourhood of the point (@def:tcon-locally-path-connected). A covering space of a locally path-connected space is locally path-connected, since each sheet is homeomorphic to an open subset of the base.

::: theorem thm:covr-lifting-criterion (Lifting criterion)
Let $p \colon (\tilde{X}, \tilde{x}_0) \to (X, x_0)$ be a covering map, and let $f \colon (Y, y_0) \to (X, x_0)$ be a map with $Y$ path-connected and locally path-connected. A lift $\tilde{f} \colon (Y, y_0) \to (\tilde{X}, \tilde{x}_0)$ of $f$ exists if and only if
$$ f_* \pi_1(Y, y_0) \subseteq p_* \pi_1(\tilde{X}, \tilde{x}_0) . $$ {#eq:covr-criterion}
If it exists, it is unique.
:::

::: proof
If $\tilde{f}$ exists, then $f_* = p_* \tilde{f}_*$, by the functor rule @eq:fgrp-functor, and so the image of $f_*$ lies in the image of $p_*$. Uniqueness follows from @prop:covr-unique-lift, since $Y$ is connected.

Now assume @eq:covr-criterion, and write $H = p_* \pi_1(\tilde{X}, \tilde{x}_0)$. *Definition of $\tilde{f}$.* Let $y \in Y$. Take a path $\gamma$ in $Y$ from $y_0$ to $y$, and let $\tilde{f}(y)$ be the end of the lift of $f \circ \gamma$ from $\tilde{x}_0$. We show that $\tilde{f}(y)$ does not depend on $\gamma$. Let $\gamma'$ be a second path from $y_0$ to $y$. The loop $\gamma \cdot \bar{\gamma}'$ at $y_0$ has a class in $\pi_1(Y, y_0)$, so the class of $(f \circ \gamma) \cdot (f \circ \bar{\gamma}')$ lies in $H$. By @prop:covr-injective, the lift of this loop from $\tilde{x}_0$ is a loop. This lift is the lift of $f \circ \gamma$ from $\tilde{x}_0$, which ends at a point $e$, followed by a lift $\lambda$ of $f \circ \bar{\gamma}'$ from $e$, which ends at $\tilde{x}_0$. The reverse path $\bar{\lambda}$ lifts $f \circ \gamma'$ and starts at $\tilde{x}_0$, so it is the lift of $f \circ \gamma'$ from $\tilde{x}_0$, and it ends at $e$. So both paths give the point $e$. If $y = y_0$, the constant path gives $\tilde{f}(y_0) = \tilde{x}_0$, and in all cases $p(\tilde{f}(y)) = f(y)$.

*Continuity.* Let $y \in Y$, let $U$ be an evenly covered neighbourhood of $f(y)$, and let $V$ be the sheet over $U$ that holds $\tilde{f}(y)$. Since $f$ is continuous and $Y$ is locally path-connected, there is a path-connected open neighbourhood $N$ of $y$ with $f(N) \subseteq U$. Let $y' \in N$, take a path $\gamma$ from $y_0$ to $y$ and a path $\eta$ in $N$ from $y$ to $y'$, and use the path $\gamma \cdot \eta$ to compute $\tilde{f}(y')$. The lift of $f \circ (\gamma \cdot \eta)$ is the lift of $f \circ \gamma$, which ends at $\tilde{f}(y)$, followed by the lift of $f \circ \eta$ from $\tilde{f}(y)$. The path $f \circ \eta$ lies in $U$, so its lift from $\tilde{f}(y)$ is $(p|_V)^{-1} \circ f \circ \eta$. So $\tilde{f}(y') = (p|_V)^{-1}(f(y'))$. Thus $\tilde{f} = (p|_V)^{-1} \circ f$ on $N$, and $\tilde{f}$ is continuous at $y$.
:::

::: lean thm:covr-lifting-criterion
:::

The theorem is the **lifting criterion**. Local path-connectedness is used only for the continuity, and @exr:covr-warsaw gives a path-connected space $Y$ with $\pi_1(Y)$ trivial and a map $Y \to S^1$ that has no lift to $\mathbb{R}$.

::: corollary cor:covr-simply-connected-lift (Maps from a simply connected space)
Let $p \colon (\tilde{X}, \tilde{x}_0) \to (X, x_0)$ be a covering map, and let $Y$ be simply connected and locally path-connected. Each map $f \colon (Y, y_0) \to (X, x_0)$ has exactly one lift $\tilde{f}$ with $\tilde{f}(y_0) = \tilde{x}_0$.
:::

::: proof
The group $\pi_1(Y, y_0)$ is trivial, so @eq:covr-criterion holds.
:::

::: lean cor:covr-simply-connected-lift
:::

For example, let $n \ge 2$. Then $S^n$ is simply connected (@prop:fgrp-sphere), so each map $f \colon S^n \to S^1$ lifts to a map $\tilde{f} \colon S^n \to \mathbb{R}$. The line is contractible, so $\tilde{f}$ and $f = p \circ \tilde{f}$ are nullhomotopic.

## Three applications

::: example ex:covr-roots (Roots of maps of the circle)
Let $f \colon S^1 \to S^1$ be a map with $f(1) = 1$ and degree $d$, and let $n \ge 1$. We ask when $f$ has an $n$-th root: a map $g \colon S^1 \to S^1$ with $g(1) = 1$ and $g(z)^n = f(z)$ for all $z$. Such a $g$ is a lift of $f$ through the covering $p_n(z) = z^n$. By @ex:covr-sheets-examples, $(p_n)_* \pi_1(S^1)$ is $n \mathbb{Z}$, and $f_* \pi_1(S^1)$ is $d \mathbb{Z}$. By @thm:covr-lifting-criterion, $g$ exists exactly when $d \mathbb{Z} \subseteq n \mathbb{Z}$, that is when $n$ divides $d$. Then $g$ is unique and has degree $d / n$.
:::

::: example ex:covr-logarithm (A continuous logarithm)
The map $\exp \colon \mathbb{C} \to \mathbb{C} \setminus \{ 0 \}$ is a covering map. Under $\mathbb{C} \setminus \{ 0 \} \cong (0, \infty) \times S^1$ it is the product of the homeomorphism $x \mapsto e^x$ and the covering $y \mapsto e^{i y}$. Let $\Omega \subseteq \mathbb{C} \setminus \{ 0 \}$ be a simply connected open set and let $z_0 \in \Omega$. By @cor:covr-simply-connected-lift, the inclusion of $\Omega$ has a lift $L \colon \Omega \to \mathbb{C}$ with $L(z_0)$ any chosen logarithm of $z_0$. Then $e^{L(z)} = z$ on $\Omega$, so $L$ is a continuous logarithm on $\Omega$.
:::

The third application uses that $\pi_1(\mathbb{R}P^2)$ has order $2$, by @prop:svk-surfaces.

::: proposition prop:covr-rp2-circle (Maps of the projective plane to the circle) {lean="none: the proof needs the fundamental group of the projective plane, which this library has not stated yet"}
Each map $f \colon \mathbb{R}P^2 \to S^1$ is nullhomotopic.
:::

::: proof
The space $\mathbb{R}P^2$ is path-connected, as the image of $S^2$, and locally path-connected, since $S^2 \to \mathbb{R}P^2$ is a local homeomorphism (@ex:covr-sphere-projective). Choose a basepoint $y_0$, and rotate the circle so that $f(y_0) = (1, 0)$. The image $f_* \pi_1(\mathbb{R}P^2, y_0)$ is a subgroup of $\mathbb{Z}$ with at most $2$ elements. The only such subgroup is $0$, since $\mathbb{Z}$ has no element of order $2$. So @eq:covr-criterion holds for the covering $p \colon \mathbb{R} \to S^1$, and $f$ has a lift $\tilde{f} \colon \mathbb{R}P^2 \to \mathbb{R}$. The homotopy $(y, t) \mapsto p((1 - t) \tilde{f}(y))$ runs from $f$ to a constant map.
:::

The loop of @fig:covr-sphere-rp2 is not nullhomotopic. Its lift from the north pole ends at the south pole, so by @prop:covr-injective its class is not in the trivial image of $p_*$.

## Isomorphic covering spaces

Two covering spaces $p_1 \colon \tilde{X}_1 \to X$ and $p_2 \colon \tilde{X}_2 \to X$ are isomorphic when there is a homeomorphism $\varphi \colon \tilde{X}_1 \to \tilde{X}_2$ with $p_2 \circ \varphi = p_1$. The map $z \mapsto z^2$ and the map $S^1 \to \mathbb{R}P^1$ of @ex:covr-sphere-projective are isomorphic, by a homeomorphism $\mathbb{R}P^1 \cong S^1$.

::: proposition prop:covr-isomorphic (When two covering spaces are isomorphic) {lean="none: this library has not stated it yet"}
Let $X$ be path-connected and locally path-connected, and let $p_1 \colon (\tilde{X}_1, \tilde{x}_1) \to (X, x_0)$ and $p_2 \colon (\tilde{X}_2, \tilde{x}_2) \to (X, x_0)$ be covering maps with $\tilde{X}_1$ and $\tilde{X}_2$ path-connected. There is an isomorphism $\varphi$ with $\varphi(\tilde{x}_1) = \tilde{x}_2$ if and only if
$$ p_{1*} \pi_1(\tilde{X}_1, \tilde{x}_1) = p_{2*} \pi_1(\tilde{X}_2, \tilde{x}_2) . $$ {#eq:covr-same-subgroup}
Without the basepoints, $\tilde{X}_1$ and $\tilde{X}_2$ are isomorphic if and only if the two subgroups are conjugate in $\pi_1(X, x_0)$.
:::

::: proof
The spaces $\tilde{X}_1$ and $\tilde{X}_2$ are locally path-connected, as covering spaces of $X$. If $\varphi$ exists, then $p_{1*} = p_{2*} \varphi_*$ and $p_{2*} = p_{1*} (\varphi^{-1})_*$, so the two images are equal. Conversely, assume @eq:covr-same-subgroup. By @thm:covr-lifting-criterion, $p_1$ has a lift $\varphi \colon \tilde{X}_1 \to \tilde{X}_2$ through $p_2$ with $\varphi(\tilde{x}_1) = \tilde{x}_2$, and $p_2$ has a lift $\psi \colon \tilde{X}_2 \to \tilde{X}_1$ through $p_1$ with $\psi(\tilde{x}_2) = \tilde{x}_1$. The map $\psi \circ \varphi$ is a lift of $p_1$ through $p_1$ that fixes $\tilde{x}_1$, and the identity of $\tilde{X}_1$ is another such lift. By @prop:covr-unique-lift, $\psi \circ \varphi$ is the identity. In the same way $\varphi \circ \psi$ is the identity, so $\varphi$ is a homeomorphism.

For the second claim, an isomorphism $\varphi$ sends $\tilde{x}_1$ to some point of the fiber $p_2^{-1}(x_0)$. By @lem:covr-conjugate, the subgroups at the points of this fiber form the conjugacy class of $p_{2*} \pi_1(\tilde{X}_2, \tilde{x}_2)$. So $\tilde{X}_1 \cong \tilde{X}_2$ exactly when the subgroup of $\tilde{X}_1$ is one of these subgroups.
:::

So a path-connected covering space is fixed, up to isomorphism, by a subgroup of $\pi_1(X, x_0)$ up to conjugacy. Section 4.5 shows that every subgroup occurs, under one more mild condition on $X$.

::: check chk:covr-criterion
1. Which maps $f \colon S^1 \to S^1$ with $f(1) = 1$ lift through $z \mapsto z^4$ to a map that sends $1$ to $i$?
2. Let $f \colon S^1 \to S^1 \times S^1$ be $f(z) = (z^2, z^3)$. Does $f$ lift to $\mathbb{R}^2$? Does the map $S^2 \to S^1 \times S^1$ with constant value lift?
3. Explain why the map $z \mapsto z^2$ of the circle and the trivial $2$-sheeted covering $S^1 \times \{ 0, 1 \} \to S^1$ are not isomorphic.
:::
