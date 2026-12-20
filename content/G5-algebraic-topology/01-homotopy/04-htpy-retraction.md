---
title: Retractions and deformation retractions
---

In each example of @sec:htpy-equivalence a space shrinks onto a subspace, and the points of the subspace do not move. This section names that situation and uses it on the punctured torus, the comb space and the theta graph.

## Retractions

::: definition def:htpy-retraction (Retraction onto a subspace)
Let $A \subseteq X$. A **retraction onto a subspace** $A$ is a map $r \colon X \to A$ with $r(a) = a$ for all $a \in A$. When there is one, $A$ is a retract of $X$.
:::

With the inclusion $i \colon A \to X$ the condition says $r i = \mathrm{id}_A$. Each point of $X$ is a retract of $X$, by the constant map. The sphere $S^{n-1}$ is a retract of $\mathbb{R}^n \setminus \{ 0 \}$, by $x \mapsto x / |x|$. Each closed interval $[a, b]$ is a retract of $\mathbb{R}$, by the map that sends $x < a$ to $a$ and $x > b$ to $b$. The interval $[0, 1)$ is not a retract of $\mathbb{R}$, by the next proposition.

::: proposition prop:htpy-retract-closed (Retracts are closed)
A retract of a Hausdorff space is closed.
:::

The proof is @exr:htpy-retract-closed: the retract $A$ is the set of the points $x$ with $r(x) = x$. A harder question is whether $S^1$ is a retract of the disc $D^2$. Chapter 2 shows that it is not, and so the identity of $S^1$ does not extend to $D^2$, and it is not nullhomotopic (@prop:htpy-nullhomotopic-extends).

::: definition def:htpy-deformation-retraction (Deformation retraction)
Let $A \subseteq X$. A **deformation retraction** of $X$ onto $A$ is a homotopy $H \colon X \times I \to X$ with $H_0 = \mathrm{id}_X$, $H_1(X) \subseteq A$, and $H(a, t) = a$ for all $a \in A$ and all $t$. When there is one, $A$ is a deformation retract of $X$.
:::

The points of $A$ stay fixed during the whole homotopy, not only at the end. Some books call this a strong deformation retraction and use the shorter name for a homotopy that fixes $A$ only at $t = 1$.

::: lemma lem:htpy-deformation-equivalence (Deformation retracts have the same homotopy type)
If $H$ is a deformation retraction of $X$ onto $A$, then $r = H_1$ is a retraction onto $A$, and the inclusion $i \colon A \to X$ is a homotopy equivalence with homotopy inverse $r$.
:::

::: proof
$H_1$ maps $X$ into $A$ and fixes each point of $A$, so it is a retraction and $r i = \mathrm{id}_A$. The homotopy $H$ goes from $\mathrm{id}_X$ to $i r$.
:::

The proofs of @prop:htpy-punctured-space and @ex:htpy-mobius build deformation retractions: of $\mathbb{R}^n \setminus \{ 0 \}$ onto $S^{n-1}$ and of the Möbius band onto its core circle. For the comb space $K$, the homotopies $F$ and $G$ at the end of @sec:htpy-equivalence keep the point $(0, 0)$ fixed. So they give a deformation retraction of $K$ onto $(0, 0)$.

## The punctured torus

::: example ex:htpy-punctured-torus (The torus and the Klein bottle minus a point)
Take the square $Q = [-1, 1]^2$ with the word $a b a^{-1} b^{-1}$, and remove the point $p$ of the torus that comes from the centre $0$. Let $\| x \| = \max(|x_1|, |x_2|)$, so that the boundary of $Q$ is the set $\| x \| = 1$. The homotopy
$$ J(x, t) = (1 - t) x + t \frac{x}{\| x \|} $$
pushes each point of $Q \setminus \{ 0 \}$ out along its ray onto the boundary, and keeps each boundary point fixed for all $t$ (@fig:htpy-punctured-torus). The word glues only boundary points, so $J$ respects the gluing.

To apply @cor:htpy-quotient-homotopy we need a quotient map onto $T^2 \setminus \{ p \}$. The map $q \colon Q \to T^2$ is closed, since $Q$ is compact and $T^2$ is Hausdorff (@thm:tcpt-homeomorphism). Its restriction to $U = Q \setminus \{ 0 \} = q^{-1}(T^2 \setminus \{ p \})$ is closed onto $q(U)$: a closed set of $U$ is $U \cap C$ with $C$ closed in $Q$, and $q(U \cap C) = q(U) \cap q(C)$ because $U$ is a union of sets $q^{-1}(y)$. So the restriction is a quotient map (@prop:spq-closed-surjection), and $J$ gives a deformation retraction of $T^2 \setminus \{ p \}$ onto the image of the boundary of $Q$.

In that image the four corners are one point, and the edges $a$ and $b$ become two circles that meet only at that point. So $T^2 \setminus \{ p \} \simeq S^1 \vee S^1$. The square of the Klein bottle, with the word $a b a b^{-1}$, also glues its four corners to one point. So the same proof shows that the Klein bottle minus a point has the homotopy type of $S^1 \vee S^1$.
:::

::: figure fig:htpy-punctured-torus {fig=g5-htpy-punctured-torus width=0.9}
(a) The square of the torus with a hole at the centre. The arrows push each point out along its ray onto the boundary. (b) The boundary with the word $a b a^{-1} b^{-1}$. All four corners are glued to one point, so the two edges $a$ and the two edges $b$ form two circles with one common point, the figure eight $S^1 \vee S^1$.
:::

So the torus minus a point and the Klein bottle minus a point have the same homotopy type, although the two surfaces differ. For the projective plane the square $abab$ has two classes of corners, and the image of the boundary is a single circle (@exr:htpy-projective-minus-point).

## The comb space again

A contractible space has a deformation retraction onto some of its points, but perhaps not onto all of them.

::: proposition prop:htpy-comb-no-retraction (The comb space and the point (0, 1))
The comb space $K$ has no deformation retraction onto the point $(0, 1)$.
:::

::: proof
Suppose that $H$ is one, and let $c = (0, 1)$. Let $U$ be the set of the points of $K$ with second coordinate greater than $\tfrac12$ (@fig:htpy-comb). It is open in $K$ and contains $c$. Since $H(c, t) = c$ for all $t$, the open set $H^{-1}(U)$ of $K \times I$ contains $\{ c \} \times I$. The interval $I$ is compact, so by the tube lemma (@thm:tcpt-tube) there is an open set $W$ of $K$ with $c \in W$ and $H(W \times I) \subseteq U$. The set $W$ holds a point $x_n = (1/n, 1)$ for some $n$, since $x_n \to c$. Then $t \mapsto H(x_n, t)$ is a path in $U$ from $x_n$ to $H_1(x_n) = c$.

But the set $S = \{ 1/n \} \times (\tfrac12, 1]$, the top of the tooth through $x_n$, is open and closed in $U$. It is closed in $U$, as the set of the points of $U$ with first coordinate $1/n$. It is open in $U$, as the set of the points of $U$ with first coordinate strictly between $1/(n + 1)$ and $1/(n - 1)$, where $1/0$ means $2$. The set $S$ holds $x_n$ and not $c$. So no path in $U$ joins $x_n$ to $c$, since the image of a path is connected.
:::

::: figure fig:htpy-comb {fig=g5-htpy-comb width=0.75}
The comb space, with the teeth at $x = 0$ and $x = 1/n$ for $n = 1, \dots, 12$. The shaded band is the open set $U$ of points with $y > 1/2$. Each tooth top in $U$ is open and closed in $U$. The points $x_n = (1/n, 1)$ come close to $(0, 1)$, but a homotopy that keeps $(0, 1)$ fixed would have to move them inside $U$ to $(0, 1)$, which no path in $U$ does.
:::

So the comb space is contractible and has a deformation retraction onto $(0, 0)$, but not onto $(0, 1)$. Near $(0, 1)$ the space is not locally path-connected, and this is the cause. For the cell complexes of Part II this cannot happen: @sec:htpy-extension states that they have the homotopy extension property, and then a contractible complex has a deformation retraction onto each of its points (@prop:htpy-hep-retract).

## The theta graph

The theta graph $\Theta$ has two vertices $p$ and $q$ and three edges $a$, $b$, $c$ from $p$ to $q$. As a space it is the quotient of three copies of $I$ in which the three points $0$ go to $p$ and the three points $1$ go to $q$. We write $a(s)$, $b(s)$, $c(s)$ for the point $s$ of each edge. The figure eight $E = S^1 \vee S^1$ is the quotient of two copies of $I$, with all four end points glued to one point $w$; we write $u(s)$ and $v(s)$ for its points.

::: proposition prop:htpy-theta (The theta graph and the figure eight)
The theta graph and the figure eight have the same homotopy type.
:::

::: proof
Let $\varphi \colon \Theta \to E$ send $a(s)$ to $u(s)$, $b(s)$ to $v(s)$, and each point of $c$ to $w$. It collapses the edge $c$. Let $\psi \colon E \to \Theta$ run along $a$ and back along $c$ on the first loop, and along $b$ and back along $c$ on the second:
$$ \psi(u(s)) = \begin{cases} a(2s) & s \le \tfrac12 , \\ c(2 - 2s) & s \ge \tfrac12 , \end{cases} \qquad \psi(v(s)) = \begin{cases} b(2s) & s \le \tfrac12 , \\ c(2 - 2s) & s \ge \tfrac12 . \end{cases} $$
Both maps agree on the glued points, so they are continuous by @thm:spq-quotient-universal.

First, $\varphi \psi(u(s))$ is $u(2s)$ for $s \le \tfrac12$ and $w$ after, and the same holds for $v$. The homotopy $u(s) \mapsto u(\min(1, 2s/(1 + t)))$, and the same formula on $v$, goes from $\varphi \psi$ at $t = 0$ to $\mathrm{id}_E$ at $t = 1$. It sends the end points $s = 0$ and $s = 1$ to $w$ for each $t$, so it is a homotopy on $E$ by @cor:htpy-quotient-homotopy.

Second, $\psi \varphi$ sends $c$ to $p$ and $a(s)$ to $a(2s)$ or $c(2 - 2s)$. Let $G_t$ shrink the edge $c$ less and less, by $G_t(c(s)) = c(ts)$, and on $a$ put
$$ G_t(a(s)) = \begin{cases} a(2s / (1 + t)) & s \le (1 + t)/2 , \\ c(2 + t - 2s) & s \ge (1 + t)/2 , \end{cases} $$
with the same formula on $b$. At $s = (1 + t)/2$ both lines give $q$, so $G$ is continuous on each edge times $I$ by the pasting lemma. At $s = 0$ the three edges give $p$, and at $s = 1$ they all give $c(t)$, so $G$ is a homotopy on $\Theta$ by @cor:htpy-quotient-homotopy. It goes from $\psi \varphi$ at $t = 0$ to $\mathrm{id}_\Theta$ at $t = 1$.
:::

The map $\varphi$ is the collapse of an edge with distinct ends. @thm:htpy-collapse shows that in a graph such a collapse is always a homotopy equivalence, with no formulas.

::: check chk:htpy-retraction
1. Is the set $\{ 0, 1 \}$ a retract of $[0, 1]$? Is it a retract of $\mathbb{R} \setminus \{ \tfrac12 \}$?
2. Write a deformation retraction of the cylinder $S^1 \times I$ onto the circle $S^1 \times \{ 0 \}$.
3. In the proof of @prop:htpy-theta, what is $G_{1/2}(a(1))$?
:::
