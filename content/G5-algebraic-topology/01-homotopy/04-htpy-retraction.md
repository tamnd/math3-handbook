---
title: Retractions and deformation retractions
---

In each example of @sec:htpy-equivalence a space shrinks onto a subspace, and the points of the subspace do not move. This section names that situation and uses it on the punctured torus, the comb space and the theta graph.

## Retractions

::: definition def:htpy-retraction (Retraction onto a subspace)
Let $A \subseteq X$. A **retraction onto a subspace** $A$ is a map $r \colon X \to A$ with $r(a) = a$ for all $a \in A$. When there is one, $A$ is a retract of $X$.
:::

::: lean def:htpy-retraction
:::

With the inclusion $i \colon A \to X$ the condition says $r i = \mathrm{id}_A$. Each point of $X$ is a retract of $X$, by the constant map. The sphere $S^{n-1}$ is a retract of $\mathbb{R}^n \setminus \{ 0 \}$, by $x \mapsto x / |x|$. Each closed interval $[a, b]$ is a retract of $\mathbb{R}$, by the map that sends $x < a$ to $a$ and $x > b$ to $b$. The interval $[0, 1)$ is not a retract of $\mathbb{R}$, by the next proposition.

::: proposition prop:htpy-retract-closed (Retracts are closed)
A retract of a Hausdorff space is closed.
:::

::: lean prop:htpy-retract-closed
:::

The proof is @exr:htpy-retract-closed: the retract $A$ is the set of the points $x$ with $r(x) = x$. A harder question is whether $S^1$ is a retract of the disc $D^2$. Chapter 2 shows that it is not, and so the identity of $S^1$ does not extend to $D^2$, and it is not nullhomotopic (@prop:htpy-nullhomotopic-extends).

::: definition def:htpy-deformation-retraction (Deformation retraction)
Let $A \subseteq X$. A **deformation retraction** of $X$ onto $A$ is a homotopy $H \colon X \times I \to X$ with $H_0 = \mathrm{id}_X$, $H_1(X) \subseteq A$, and $H(a, t) = a$ for all $a \in A$ and all $t$. When there is one, $A$ is a deformation retract of $X$.
:::

::: lean def:htpy-deformation-retraction
:::

The points of $A$ stay fixed during the whole homotopy, not only at the end. Some books call this a strong deformation retraction and use the shorter name for a homotopy that fixes $A$ only at $t = 1$.

::: lemma lem:htpy-deformation-equivalence (Deformation retracts have the same homotopy type)
If $H$ is a deformation retraction of $X$ onto $A$, then $r = H_1$ is a retraction onto $A$, and the inclusion $i \colon A \to X$ is a homotopy equivalence with homotopy inverse $r$.
:::

::: proof
$H_1$ maps $X$ into $A$ and fixes each point of $A$, so it is a retraction and $r i = \mathrm{id}_A$. The homotopy $H$ goes from $\mathrm{id}_X$ to $i r$.
:::

::: lean lem:htpy-deformation-equivalence
:::

The proofs of @prop:htpy-punctured-space and @ex:htpy-mobius build deformation retractions: of $\mathbb{R}^n \setminus \{ 0 \}$ onto $S^{n-1}$ and of the Möbius band onto its core circle. For the comb space $P$ of @sec:htpy-equivalence, let $H((x, y), t) = (x, (1 - 2t) y)$ for $t \le \tfrac12$, which pushes each tooth down onto the base, and $H((x, y), t) = ((2 - 2t) x, 0)$ for $t \ge \tfrac12$, which moves the base to $(0, 0)$. Both formulas stay in $P$, agree at $t = \tfrac12$ and fix $(0, 0)$. So by the pasting lemma $H$ is a deformation retraction of $P$ onto $(0, 0)$, and $P$ is contractible.

## The punctured torus

::: example ex:htpy-punctured-torus (The torus and the Klein bottle minus a point)
Take the square $Q = [-1, 1]^2$ with the word $a b a^{-1} b^{-1}$, and remove the point $p$ of the torus that comes from the centre $0$. Let $\| x \| = \max(|x_1|, |x_2|)$, so that the boundary of $Q$ is the set $\| x \| = 1$. The homotopy
$$ J(x, t) = (1 - t) x + t \frac{x}{\| x \|} $$
pushes each point of $Q \setminus \{ 0 \}$ out along its ray onto the boundary, and keeps each boundary point fixed for all $t$ (@fig:htpy-punctured-torus). The word glues only boundary points, so $J$ respects the gluing.

To apply @cor:htpy-quotient-homotopy we need a quotient map onto $T^2 \setminus \{ p \}$. Let $q \colon Q \to T^2$ be the quotient map. The set $U = Q \setminus \{ 0 \} = q^{-1}(T^2 \setminus \{ p \})$ is open in $Q$ and is a union of sets $q^{-1}(y)$. So the restriction of $q$ to $U$ is a quotient map onto $q(U)$: if $V \subseteq q(U)$ and $q^{-1}(V)$ is open in $U$, then $q^{-1}(V)$ is open in $Q$, so $V$ is open. Thus $J$ gives a deformation retraction of $T^2 \setminus \{ p \}$ onto the image of the boundary $\partial Q$.

The set $\partial Q$ is closed in $Q$ and is a union of sets $q^{-1}(y)$, so the same argument with closed sets shows that $q$ restricted to $\partial Q$ is a quotient map onto $q(\partial Q)$. Let the map of $\partial Q$ onto $S^1 \vee S^1$ send both edges $a$ once around the first circle and both edges $b$ once around the second. It glues the same points as $q$, since the word glues the four corners to one point. So it gives a continuous bijection $q(\partial Q) \to S^1 \vee S^1$ (@thm:spq-quotient-universal), from a compact space to a Hausdorff one, and this is a homeomorphism by @thm:tcpt-homeomorphism. So $T^2 \setminus \{ p \} \simeq S^1 \vee S^1$. The square of the Klein bottle, with the word $a b a b^{-1}$, also glues its four corners to one point. So the same proof shows that the Klein bottle minus a point has the homotopy type of $S^1 \vee S^1$.
:::

::: figure fig:htpy-punctured-torus {fig=g5-htpy-punctured-torus width=0.9}
(a) The square of the torus with its centre removed. The hole is enlarged for the drawing. The arrows push each point out along its ray onto the boundary. (b) The boundary with the word $a b a^{-1} b^{-1}$. All four corners are glued to one point, so the two edges $a$ and the two edges $b$ form two circles with one common point, the figure eight $S^1 \vee S^1$.
:::

So the torus minus a point and the Klein bottle minus a point have the same homotopy type, although the two surfaces differ. For the projective plane the square $abab$ has two classes of corners, and the image of the boundary is a single circle (@exr:htpy-projective-minus-point).

## The comb space again

A contractible space has a deformation retraction onto some of its points, but perhaps not onto all of them.

::: proposition prop:htpy-comb-no-retraction (The comb space and the point (0, 1)) {lean="none: this library has not stated it yet"}
The comb space $P$ has no deformation retraction onto the point $(0, 1)$.
:::

::: proof
Suppose that $H$ is one, and let $c = (0, 1)$. Let $U$ be the set of the points of $P$ with second coordinate greater than $\tfrac12$ (@fig:htpy-comb). It is open in $P$ and contains $c$. Since $H(c, t) = c$ for all $t$, the open set $H^{-1}(U)$ of $P \times I$ contains $\{ c \} \times I$. The interval $I$ is compact, so by the tube lemma (@thm:tcpt-tube) there is an open set $W$ of $P$ with $c \in W$ and $H(W \times I) \subseteq U$. The set $W$ holds a point $x_n = (1/n, 1)$ for some $n$, since $x_n \to c$. Then $t \mapsto H(x_n, t)$ is a path in $U$ from $x_n$ to $H_1(x_n) = c$.

But the set $S = \{ 1/n \} \times (\tfrac12, 1]$, the top of the tooth through $x_n$, is open and closed in $U$. It is closed in $U$, as the set of the points of $U$ with first coordinate $1/n$. It is open in $U$, as the set of the points of $U$ with first coordinate strictly between $1/(n + 1)$ and $1/(n - 1)$, where $1/0$ means $2$. The set $S$ holds $x_n$ and not $c$. So no path in $U$ joins $x_n$ to $c$, since the image of a path is connected.
:::

::: figure fig:htpy-comb {fig=g5-htpy-comb width=0.75}
The comb space, with the teeth at $x = 0$ and $x = 1/n$ for $n = 1, \dots, 12$. The shaded band is the open set $U$ of points with $y > 1/2$. Each tooth top at $x = 1/n$ is open and closed in $U$. The points $x_n = (1/n, 1)$ come close to $(0, 1)$, but a homotopy that keeps $(0, 1)$ fixed would have to move them inside $U$ to $(0, 1)$, which no path in $U$ does.
:::

So the comb space is contractible and has a deformation retraction onto $(0, 0)$, but not onto $(0, 1)$. Near $(0, 1)$ the space is not locally path-connected, and this is the cause. For the cell complexes of Part II this cannot happen: @sec:htpy-extension states that they have the homotopy extension property, and then a contractible complex has a deformation retraction onto each of its vertices (@prop:htpy-hep-retract).

## The theta graph

The theta graph $\Theta$ has two vertices $p$ and $q$ and three edges $a$, $b$, $c$ from $p$ to $q$. As a space it is the quotient of three copies of $I$ in which the three points $0$ go to $p$ and the three points $1$ go to $q$.

::: proposition prop:htpy-theta (The theta graph and the figure eight) {lean="none: this library has no graphs as spaces yet"}
The theta graph and the figure eight have the same homotopy type.
:::

The map $\varphi \colon \Theta \to S^1 \vee S^1$ that collapses the edge $c$ to a point is a homotopy equivalence. @sec:htpy-extension proves this, and with it @prop:htpy-theta, by a property of the pair $(\Theta, c)$.

::: check chk:htpy-retraction
1. Is the set $\{ 0, 1 \}$ a retract of $[0, 1]$? Is it a retract of $\mathbb{R} \setminus \{ \tfrac12 \}$?
2. Write a deformation retraction of the cylinder $S^1 \times I$ onto the circle $S^1 \times \{ 0 \}$.
3. Write a deformation retraction of the letter $T = [-1, 1] \times \{ 1 \} \cup \{ 0 \} \times [0, 1]$ onto its stem $\{ 0 \} \times [0, 1]$.
:::
