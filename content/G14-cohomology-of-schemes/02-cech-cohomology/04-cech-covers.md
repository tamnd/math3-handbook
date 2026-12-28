---
title: Affine covers compute cohomology
---

## The comparison theorem

::: theorem thm:cech-compare (Čech cohomology of an affine cover) {lean="none: Mathlib does not have the comparison of Čech cohomology with sheaf cohomology"}
Let $X$ be a scheme and $\mathfrak{U} = (U_i)_{i \in I}$ an open cover for which all intersections $U_{i_0 \dots i_p}$ are affine. Let $\mathcal{F}$ be a quasi-coherent sheaf on $X$. Then the comparison map
$$ \kappa^i : \check{H}^i(\mathfrak{U}, \mathcal{F}) \to H^i(X, \mathcal{F}) $$ {#eq:cech-compare}
is an isomorphism for all $i \geq 0$. If $X$ is separated, the hypothesis holds for every cover by affine open sets.
:::

::: proof
For $i = 0$ this is part 1 of @prop:cech-map. Let $i \geq 1$. By @thm:cech-affine $H^q(U_{i_0 \dots i_p}, \mathcal{F}) = 0$ for all $q > 0$. So the hypothesis of @lem:cech-low holds, and the last term of @eq:cech-low is $0$. Hence $\kappa^i$ is an isomorphism. In a separated scheme the intersection of two affine open sets is affine (@prop:vlc-affine-intersection), so all finite intersections are.
:::

For such a cover $\check{C}^\bullet(\mathfrak{U}, \mathcal{F})$ is the **Čech complex of an affine cover**. Its terms are modules of sections over affine schemes, so we can compute with it. By @prop:cech-map the isomorphism is natural and linear, and it fits with refinements and restrictions. It also fits with the connecting maps of all exact sequences of quasi-coherent sheaves, since sections over affine schemes are exact (@cor:qcoh-sections-exact).

::: corollary cor:cech-bound (A bound by the number of pieces) {lean="none: the statement uses the comparison of Čech cohomology with sheaf cohomology, which Mathlib does not have"}
Let a scheme $X$ have a cover by $r \geq 1$ open sets such that all intersections of these sets are affine. Then $H^i(X, \mathcal{F}) = 0$ for all $i \geq r$ and all quasi-coherent sheaves $\mathcal{F}$ on $X$.
:::

::: proof
The ordered complex has no increasing sequences $i_0 < \dots < i_p$ with $p \geq r$.
:::

@thm:shfc-vanishing gives a bound by the dimension, for all sheaves on a Noetherian space. Here the bound is for quasi-coherent sheaves, and it can be much better. The space $\mathbb{A}^3_k \setminus \{0\}$ has dimension $3$, and three affine sets cover it. So $H^i = 0$ for $i \geq 3$.

## Four computations

::: example ex:cech-line (The line $\mathbb{P}^1$)
Let $A$ be a ring. The two standard affine sets of $\mathbb{P}^1_A$ meet in an affine set. So the count of @sec:cech-opening is now a theorem over every ring: $H^0(\mathbb{P}^1_A, \mathcal{O}(m))$ is free of rank $m + 1$ for $m \geq 0$ and is $0$ for $m < 0$. The module $H^1(\mathbb{P}^1_A, \mathcal{O}(m))$ is free of rank $-m - 1$ for $m \leq -2$ and is $0$ for $m \geq -1$. All groups $H^i$ with $i \geq 2$ are $0$.
:::

::: example ex:cech-punctured (Punctured affine spaces)
For $X = \mathbb{A}^2_k \setminus \{0\}$ the group $H^1(X, \mathcal{O}_X)$ has the basis $x^{-a}y^{-b}$ with $a, b \geq 1$. For $X = \mathbb{A}^3_k \setminus \{0\}$ we computed in @ex:cech-three-pieces that $H^1(X, \mathcal{O}_X) = 0$ and $H^2(X, \mathcal{O}_X) \neq 0$. So two sets that are affine with an affine intersection do not cover $\mathbb{A}^3_k \setminus \{0\}$.
:::

::: example ex:cech-plane-curve (Plane curves)
Let $F \in k[x, y, z]$ be homogeneous of degree $d \geq 1$, such that $x^d$ has the coefficient $1$ in $F$. Let $C = V_+(F) \subseteq \mathbb{P}^2_k$. The point $[1 : 0 : 0]$ is not on $C$, so $C = U_1 \cup U_2$ with $U_1 = C \cap \{z \neq 0\}$ and $U_2 = C \cap \{y \neq 0\}$. We use the coordinates of $z = 1$. The functions on $U_1$ are $k[x, y]/(F(x, y, 1))$. Since $F$ is monic in $x$, division with remainder gives the basis $x^jy^m$ with $0 \leq j < d$ and $m \geq 0$. The functions on $U_2$ have the basis $(x/y)^j(1/y)^n$ with $0 \leq j < d$ and $n \geq 0$. On $U_1 \cap U_2$ the basis is $x^jy^m$ with $0 \leq j < d$ and $m \in \mathbb{Z}$. So

| functions on | basis $x^jy^m$, $0 \leq j < d$, with |
| --- | --- |
| $U_1$ | $m \geq 0$ |
| $U_2$ | $m \leq -j$ |
| both | $m = j = 0$ |
| neither | $-j < m < 0$ |

Hence $H^0(C, \mathcal{O}_C) = k$, and $H^1(C, \mathcal{O}_C)$ has the dimension $\sum_{j=1}^{d-1} (j - 1) = (d-1)(d-2)/2$. The field $k$ is any field, and $C$ can have singular points or multiple components. For $d = 1, 2, 3, 4, 5$ the dimensions are $0, 0, 1, 3, 6$.

For the cubic $y^2z = x^3 + xz^2$ the basis has one element, $x^2y^{-1}$. On $U_1 \cap U_2$ we have
$$ \frac{y}{x} = \frac{y^2}{xy} = \frac{x^2 + 1}{y} = \frac{x^2}{y} + \frac{1}{y} , $$ {#eq:cech-cubic}
and $1/y$ is a function on $U_2$. So the class of $y/x$ generates $H^1(C, \mathcal{O}_C)$ too.
:::

## An induction over open sets

For a scheme that is not separated a finite affine cover can have intersections that are not affine. We still reach all quasi-compact open sets from the affine ones, if we add one affine piece at a time.

::: lemma lem:cech-induction (Induction over quasi-compact open sets) {lean="none: Mathlib has the principle as AlgebraicGeometry.compact_open_induction_on in a different form, and the statement is left to a later pass"}
Let $X$ be a quasi-separated scheme, and let $P(U)$ be a statement about quasi-compact open sets $U \subseteq X$. Suppose that

1. $P(U)$ is true for all affine open sets $U$, and
2. if $P(U)$, $P(V)$ and $P(U \cap V)$ are true, then $P(U \cup V)$ is true.

Then $P(U)$ is true for all quasi-compact open sets $U$ of $X$.
:::

::: proof
Since $X$ is quasi-separated, $U \cap V$ is quasi-compact if $U$ and $V$ are. First let $W$ lie in an affine open set $\operatorname{Spec} A$. Then $W = D(f_1) \cup \dots \cup D(f_n)$, and we use induction on $n$. For $n \leq 1$ the set $W$ is affine. For $n > 1$ take $U = D(f_1) \cup \dots \cup D(f_{n-1})$ and $V = D(f_n)$. The set $U \cap V$ is the union of the $n - 1$ sets $D(f_if_n)$, so $P(U)$ and $P(U \cap V)$ hold by induction.

Now let $W = W_1 \cup \dots \cup W_n$ with $W_i$ affine, and use induction on $n$ again. Take $U = W_1 \cup \dots \cup W_{n-1}$ and $V = W_n$. Then $P(U)$ holds by induction, and $P(U \cap V)$ holds by the first case, since $U \cap V$ lies in the affine set $W_n$.
:::

::: proposition prop:cech-localize (Localization and filtered colimits) {lean="none: the statement uses the cohomology of quasi-coherent sheaves as modules, which this library has not stated yet"}
Let $X$ be a quasi-compact and quasi-separated scheme and $i \geq 0$.

1. Let $\mathcal{F}$ be quasi-coherent, $f \in \Gamma(X, \mathcal{O}_X)$, and let $X_f$ be the open set where $f$ is invertible. The restriction $H^i(X, \mathcal{F}) \to H^i(X_f, \mathcal{F})$ induces an isomorphism $H^i(X, \mathcal{F})_f \cong H^i(X_f, \mathcal{F})$.
2. For a filtered system $(\mathcal{F}_j)$ of quasi-coherent sheaves $\operatorname{colim} H^i(X, \mathcal{F}_j) \to H^i(X, \operatorname{colim} \mathcal{F}_j)$ is an isomorphism.
:::

::: proof
*Part 1.* Let $P(U)$ be the statement that $H^i(U, \mathcal{F})_f \to H^i(U \cap X_f, \mathcal{F})$ is an isomorphism for all $i \geq 0$. If $U$ is affine, then so is $U \cap X_f$. For $i = 0$ the statement is part 3 of @thm:qcoh-affine, and for $i > 0$ both sides are $0$. Now assume $P(U)$, $P(V)$ and $P(U \cap V)$. The Mayer-Vietoris sequence of $U$ and $V$ (@thm:drvf-mayer-vietoris) is linear over $\Gamma(X, \mathcal{O}_X)$, since the Godement resolution is. It stays exact after localization at $f$. We map it to the Mayer-Vietoris sequence of $U \cap X_f$ and $V \cap X_f$. Two of three neighbouring maps are isomorphisms, so $P(U \cup V)$ holds by the five lemma (@thm:chcx-five). @lem:cech-induction gives $P(X)$.

*Part 2.* The argument is the same. On an affine open set the functor $M \mapsto \widetilde{M}$ commutes with colimits, since it is a left adjoint (@prop:qcoh-tilde-functor). Also filtered colimits are exact, and the higher groups are $0$.
:::

For the punctured plane $X$ and $f = x$ part 1 says that $H^1(X, \mathcal{O}_X)_x = H^1(D(x), \mathcal{O}) = 0$. We see it in the basis: each $x^{-a}y^{-b}$ is killed by a power of $x$.

## Schemes with a doubled origin

::: example ex:cech-doubled (Two schemes that are not separated)
The two schemes of @ex:schm-two-origins are in @fig:cech-doubled.

1. *The line.* The two affine lines meet in an affine set, so @thm:cech-compare holds for this cover, though $X$ is not separated. By @eq:shfc-two-origins $H^0(X, \mathcal{O}_X) = k[t]$, and $H^1(X, \mathcal{O}_X) = k[t, t^{-1}]/k[t]$ has the basis $t^{-1}, t^{-2}, \dots$. By @cor:cech-bound all other groups are $0$.
2. *The plane.* Let $U_1$ and $U_2$ be the two planes, and $W = U_1 \cap U_2 = \mathbb{A}^2_k \setminus \{0\}$. The higher cohomology of $U_1$ and $U_2$ is $0$. The map $k[x, y] \times k[x, y] \to \Gamma(W, \mathcal{O}) = k[x, y]$ is onto. So the Mayer-Vietoris sequence gives
$$ H^1(X, \mathcal{O}_X) = 0 , \qquad H^2(X, \mathcal{O}_X) \cong H^1(W, \mathcal{O}_W) \neq 0 . $$ {#eq:cech-doubled-plane}
The Čech complex of the cover by the two affine sets $U_1, U_2$ has no term in degree $2$. So $\kappa^2$ is not onto here, and $H^2 \neq 0$ although two affine sets cover $X$. @thm:cech-compare and @cor:cech-bound need the hypothesis on the intersections.
:::

::: figure fig:cech-doubled {fig=g14-cech-doubled width=0.95}
Two copies of the line, and two copies of the plane, are glued outside the origin. The overlap of the two lines is the affine set $t \neq 0$. The overlap of the two planes is the punctured plane, which is not affine.
:::

::: check chk:cech-covers

1. A separated scheme $X$ is covered by four affine open sets, and $H^3(X, \mathcal{F}) \neq 0$ for a quasi-coherent sheaf $\mathcal{F}$. Can three affine open sets cover $X$?
2. Let $C$ be a plane curve of degree $4$ as in @ex:cech-plane-curve. Write the three monomials $x^jy^m$ that give a basis of $H^1(C, \mathcal{O}_C)$.
3. Which step of the proof of @thm:cech-compare fails for the plane with a doubled origin, and in which degree?
:::
