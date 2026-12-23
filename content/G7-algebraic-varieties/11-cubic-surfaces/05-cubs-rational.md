---
title: Two skew lines
---

## Five common transversals

Let $l$ and $m$ be two skew lines on a smooth cubic surface $S$. They exist by @cor:cubs-skew. A line that meets both is called a *transversal* of $l$ and $m$.

::: proposition prop:cubs-transversals (Lines that meet two skew lines) {lean="none: the Lean files state the configuration of the 27 lines, but the lines of a smooth cubic surface that meet two skew lines need the five planes theorem, which is not there"}
Exactly five lines of $S$ meet both $l$ and $m$. No two of these five lines meet each other.
:::

::: proof
Let $H_1, \dots, H_5$ be the tritangent planes through $l$, with the lines $l_i, l_i'$ of @thm:cubs-five-planes. The line $m$ does not lie in $H_i$, since it does not meet $l$. So it meets $H_i$ in one point $p$, and $p$ lies on $l_i$ or $l_i'$. If $p$ is on both, then $m$, $l_i$, $l_i'$ are three lines of $S$ through $p$. They lie in one plane by @prop:cubs-three-lines, and this plane is $H_i$. This is a contradiction. So $m$ meets exactly one line of each pair. All lines of $S$ that meet $l$ are in these pairs, so there are five common transversals. Lines of different pairs do not meet.
:::

## A map to a quadric

Take a point $p$ of $S$ that is not on $l$ or $m$. Exactly one line through $p$ meets both $l$ and $m$. If this line does not lie in $S$, it meets $S$ in a point of $l$, in a point of $m$ and in $p$. So a point of $S$ gives a point of $l$ and a point of $m$. Conversely two points, one on $l$ and one on $m$, define a line, and if this line does not lie in $S$, its third point on $S$ is $p$ (@fig:cubs-skew). A pair of points of two lines is a point of $\mathbb{P}^1 \times \mathbb{P}^1$. We now write this with equations.

::: figure fig:cubs-skew {fig=g7-cubs-skew width=0.78}
Two skew lines $l$ and $m$ of a smooth cubic surface with their five transversals $n_1, \dots, n_5$ on the surface. The dashed line joins a point of $l$ to a point of $m$, and $p$ is its third point on the surface.
:::

We choose the coordinates such that $l$ is $z = w = 0$ and $m$ is $x = y = 0$. Since $F$ is $0$ on both lines, each term of $F$ contains one of $x, y$ and one of $z, w$. So
$$ F = P + R , $$ {#eq:cubs-pr}
where $P$ has degree $2$ in $x, y$ and degree $1$ in $z, w$, and $R$ has degree $1$ in $x, y$ and degree $2$ in $z, w$. We write
$$ P = zP_1(x, y) + wP_2(x, y) , \qquad R = xR_1(z, w) + yR_2(z, w) . $$ {#eq:cubs-pr-parts}
At a point $[x : y : 0 : 0]$ of $l$ the derivatives of $F$ are $0, 0, P_1, P_2$. Since $F$ is smooth, $P_1$ and $P_2$ have no common zero in $\mathbb{P}^1$. In the same way $R_1$ and $R_2$ have no common zero.

For a point $q = ([x : y], [z : w])$ of $\mathbb{P}^1 \times \mathbb{P}^1$, the points of the line that belongs to $q$ are $[\sigma x : \sigma y : \tau z : \tau w]$, and
$$ F(\sigma x, \sigma y, \tau z, \tau w) = \sigma\tau \, \big( \sigma P(x, y, z, w) + \tau R(x, y, z, w) \big) . $$ {#eq:cubs-third-point}
The zeros $\tau = 0$ and $\sigma = 0$ are the points on $l$ and $m$. The third zero is $[\sigma : \tau] = [R : -P]$.

::: theorem thm:cubs-rational (Smooth cubic surfaces are rational) {lean="none: Mathlib has no morphisms of a cubic surface to P^1 x P^1 and no birational equivalence of varieties, so this theorem has no statement there"}
Let $S$ be a smooth cubic surface with two skew lines $l$, $m$ in the coordinates above.

1. There is a morphism $\varphi : S \to \mathbb{P}^1 \times \mathbb{P}^1$ with $\varphi([x : y : z : w]) = ([x : y], [z : w])$ outside $l$ and $m$.
2. $\varphi$ is a birational equivalence with the inverse
$$ \psi : \mathbb{P}^1 \times \mathbb{P}^1 \dashrightarrow S , \qquad ([x : y], [z : w]) \mapsto [xR : yR : -zP : -wP] . $$ {#eq:cubs-psi}
3. $S$ is a rational variety.
:::

::: proof
*Part 1.* The map $[x : y : z : w] \mapsto [z : w]$ is a morphism on $S \setminus l$. We need another formula near $l$. Each term of $R$ contains $z$ or $w$ twice, so $R = zU + wV$ with forms $U$, $V$ of degree $2$ whose terms contain $z$ or $w$. On $S$ we have
$$ 0 = P + R = z(P_1 + U) + w(P_2 + V) . $$
So $[z : w] = [-(P_2 + V) : P_1 + U]$ at all points of $S$ where both sides are defined. On $l$ we have $U = V = 0$, and $P_1$, $P_2$ are not both $0$. So the right side is defined at each point of $l$, and the two formulas together define a morphism $S \to \mathbb{P}^1$. By symmetry $[x : y]$ extends to a morphism as well.

*Part 2.* The components of $\psi$ have degree $2$ in $x, y$ and degree $2$ in $z, w$. By @eq:cubs-third-point the values lie in $S$. None of $P$ and $R$ is $0$, because $P_1, P_2$ have no common zero, and the same is true for $R_1, R_2$. So $\psi$ is a rational map, defined where $P$ and $R$ are not both $0$. Where $P$ and $R$ are both different from $0$, we have $\varphi(\psi(q)) = q$. Now let $p = [x : y : z : w] \in S$ be a point outside $l$ and $m$ with $R(p) \ne 0$. Then $P(p) = -R(p)$, so
$$ \psi(\varphi(p)) = [xR : yR : -zP : -wP] = [xR : yR : zR : wR] = p . $$
Such points exist. $S$ is irreducible and lies in no plane, and $R$ is not $0$ on $S$, because $R$ is not a multiple of $F = P + R$. So the open sets that we use are dense, and $\varphi$ and $\psi$ are inverse to each other as rational maps.

*Part 3.* $\mathbb{P}^1 \times \mathbb{P}^1$ contains the open set $\mathbb{A}^1 \times \mathbb{A}^1 = \mathbb{A}^2$ (@prop:mrat-product). So it is birational to $\mathbb{P}^2$, and $S$ is too.
:::

At the points of $l$ the map has a geometric meaning too. For $p = [x : y : 0 : 0] \in l$ the tangent plane has the equation $zP_1(x, y) + wP_2(x, y) = 0$. It contains $l$, and it meets $m$ in the point $[z : w] = [-P_2 : P_1]$. So the second component of $\varphi$ sends $p$ to the point $\mathbb{T}_pS \cap m$.

::: example ex:cubs-fermat-map (The Fermat surface)
Let $\operatorname{char} k \ne 3$, and let $\zeta \ne 1$ be a cube root of $1$, so that $1 + \zeta + \zeta^2 = 0$. For the Fermat surface we take $m$ as $x + y = z + w = 0$ and $l$ as $x + \zeta y = z + \zeta w = 0$. The forms $u_1 = x + y$, $u_2 = z + w$, $v_1 = x + \zeta y$, $v_2 = z + \zeta w$ are coordinates. We have $x + \zeta^2y = -\zeta(u_1 + \zeta v_1)$, and similarly for $z$ and $w$. So
$$ x^3 + y^3 + z^3 + w^3 = -\zeta u_1v_1(u_1 + \zeta v_1) - \zeta u_2v_2(u_2 + \zeta v_2) = -\zeta(P + R) $$
with $P = u_1^2v_1 + u_2^2v_2$ and $R = \zeta(u_1v_1^2 + u_2v_2^2)$. By @eq:cubs-psi the point of the surface for the pair $([u_1 : u_2], [v_1 : v_2])$ has the new coordinates $u_1R$, $u_2R$, $-v_1P$, $-v_2P$. This gives all points outside the $27$ lines by polynomials. The transversals belong to the five common zeros of $P$ and $R$: the pairs with $u_1 = v_2 = 0$ and with $u_2 = v_1 = 0$, and the three pairs with $[u_1 : u_2] = [v_1 : v_2]$ and $u_1^3 = -u_2^3$.
:::

::: check chk:cubs-rational
1. Which curves of $S$ does $\varphi$ send to a point?
2. Let $q \in \mathbb{P}^1 \times \mathbb{P}^1$ with $P(q) = 0$ and $R(q) \ne 0$. What is $\psi(q)$?
3. How many lines of $S$ meet neither $l$ nor $m$?
:::
