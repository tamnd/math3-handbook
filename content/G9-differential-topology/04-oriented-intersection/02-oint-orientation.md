---
title: Orienting a preimage
---

A sign theorem is a statement about conventions. We fix them here once, and the table at the end of the section lists them. An orientation of a vector space $V$ is a class of bases, with $\det > 0$ for the change between two bases of the class (@def:stk-orientation). For $V = \{\mathbf{0}\}$ an orientation is a sign, $+1$ or $-1$. We write $-V$ and $-M$ for the opposite orientation.

## Sums with an order

Let $V = A \oplus B$ with $\dim A = a$ and $\dim B = b$. If $A$ and $B$ are oriented, then a positive basis of $A$ followed by a positive basis of $B$ is a positive basis of $V$. If $A$ or $B$ has the dimension $0$, multiply by its sign. So orientations of two of the three spaces fix one for the third. The order matters. To bring $B$ in front of $A$, each of its $b$ vectors moves over $a$ vectors, so
$$ B \oplus A = (-1)^{ab} \, A \oplus B . $$ {#eq:oint-swap}

## The rule

In this section $X$ is an oriented manifold with or without boundary, $N$ is a manifold without boundary, and $Z \subseteq N$ is a submanifold without boundary of codimension $k$. The map $f \colon X \to N$ is smooth, with $f \pitchfork Z$ and $\partial f \pitchfork Z$, and $W = f^{-1}(Z)$. By @thm:trnv-preimage-boundary $W$ is a manifold with $\partial W = W \cap \partial X$, and $T_xW$ is the preimage of $T_{f(x)}Z$ under $df_x$. So $df_x$ gives an injective map
$$ T_xX / T_xW \longrightarrow T_{f(x)}N / T_{f(x)}Z . $$ {#eq:oint-normal-iso}
It is onto by transversality. We call $T_zN / T_zZ$ the normal space of $Z$ at $z$. An orientation of the normal bundle is an orientation of each normal space that varies continuously with $z$.

::: definition def:oint-preimage-orientation (Preimage orientation) {lean="none: Mathlib has no transversality of maps to a submanifold"}
Let the normal bundle of $Z$ be oriented. At $x \in W$ choose a complement $H$ of $T_xW$ in $T_xX$. By @eq:oint-normal-iso, $df_x$ maps $H$ isomorphically onto the normal space of $Z$, and this gives $H$ an orientation. The **preimage orientation** of $W$ is the orientation of $T_xW$ with
$$ T_xX = H \oplus T_xW . $$ {#eq:oint-normal-first}
If $N$ and $Z$ are oriented, then the normal space at $z$ gets the orientation of a complement $\nu$ of $T_zZ$ with $T_zN = \nu \oplus T_zZ$.
:::

In words: the normal space comes first. *The choice of $H$ does not matter.* Let $h_1, \dots, h_k$ be a basis of $H$, and let $H'$ be a second complement. The vectors $h_i' \in H'$ with the same images in the normal space are $h_i' = h_i + w_i$ with $w_i \in T_xW$. So the change from $(h, w)$ to $(h', w)$ has determinant $1$. In the same way the orientation of the normal space does not depend on $\nu$. *It varies continuously.* Near $z \in Z$ there is a submersion $\Phi \colon U \to \mathbb{R}^k$ with $Z \cap U = \Phi^{-1}(\mathbf{0})$, positive on the normal spaces after a reflection; for $k = 0$ the sign is locally constant. Near $x$ we have $W = (\Phi \circ f)^{-1}(\mathbf{0})$, and there are smooth fields $h_i$ with $d(\Phi \circ f)(h_i) = \mathbf{e}_i$. They span a complement $H$ at each point near $x$.

The most important case is $\dim X = k$. Then $W$ consists of points, $H = T_xX$, and the orientation of a point is a sign. Take $\nu = df_x(T_xX)$, which is a complement of $T_zZ$. If $N$ and $Z$ are oriented, the rule becomes: the point $x$ has
$$ \text{the sign } +1 \text{ exactly if } df_x(T_xX) \oplus T_zZ = T_zN \text{ as oriented spaces,} \qquad z = f(x) . $$ {#eq:oint-sign}
So write a positive basis of $df_x(T_xX)$, then a positive basis of $T_zZ$, and take the sign of the determinant. @fig:oint-orientation (a) shows this in the plane.

::: figure fig:oint-orientation {fig=g9-oint-orientation width=0.95}
(a) The normal vector $\mathbf{n}$ and the tangent vector $\mathbf{z}$ of $Z$ form a positive basis $(\mathbf{n}, \mathbf{z})$ of the plane. $X$ crosses in the direction of $\mathbf{n}$ at the point $+1$ and against it at the point $-1$. (b) The preimage $W$ ends on $\partial X$. Its orientation is that of the arrow, since $(H, W)$ is positive. The outward vector $\mathbf{n}$ is tangent to $W$ but points against the arrow, so the end point has the sign $-1$ in $\partial W$. In $\partial X$ it has the sign $+1$, since $(\mathbf{n}, H)$ is positive.
:::

::: example ex:oint-sphere (The sphere)
Let $f \colon \mathbb{R}^{n} \to \mathbb{R}$, $f(\mathbf{x}) = |\mathbf{x}|^2$, and $Z = \{1\}$ with the sign $+1$. Then $W = S^{n-1}$, and $H$ is spanned by $\mathbf{x}$, since $df_{\mathbf{x}}(\mathbf{x}) = 2 > 0$. So a basis $w$ of $T_{\mathbf{x}}S^{n-1}$ is positive exactly if $(\mathbf{x}, w)$ is positive in $\mathbb{R}^n$. The vector $\mathbf{x}$ points out of the ball, so the preimage orientation is the orientation of $S^{n-1}$ as the boundary of the ball. In this chapter spheres always have this orientation.
:::

## The boundary of a preimage

The set $\partial W$ has two orientations. It is the boundary of $W$, and it is the preimage of $Z$ under $\partial f \colon \partial X \to N$. @fig:oint-orientation (b) shows a case where they are different.

::: lemma lem:oint-boundary-sign (The boundary of a preimage) {lean="none: Mathlib has no transversality of maps to a submanifold and no orientation of a manifold with boundary"}
Let the normal bundle of $Z$ be oriented, let $k = \operatorname{codim} Z$, and let $W = f^{-1}(Z)$ as above. Then
$$ \partial \bigl( f^{-1}(Z) \bigr) = (-1)^k \, (\partial f)^{-1}(Z) $$ {#eq:oint-boundary-sign}
as oriented manifolds. On the left is the boundary orientation of the preimage orientation, and on the right the preimage orientation for the boundary orientation of $\partial X$.
:::

::: proof
Let $x \in \partial W$. Since $\partial f \pitchfork Z$, there is a complement $H$ of $T_x\partial W$ in $T_x\partial X$, and $\dim H = k$. We have $T_xW \cap T_x\partial X = T_x \partial W$, since both consist of the vectors in $T_x\partial X$ that $df_x$ maps into $T_{f(x)}Z$. So $H \cap T_xW = \{\mathbf{0}\}$, and by the dimensions $H$ is also a complement of $T_xW$ in $T_xX$. Let $h$ be a positive basis of $H$.

Let $n \in T_xW$ be outward for $W$. It is the velocity of a curve in $W \subseteq X$ that ends at $x$, and it is not tangent to $\partial X$. So $n$ is outward for $X$ too. Let $a$ be a basis of $T_x\partial W$ that is positive for the boundary orientation of $\partial W$. Then $(n, a)$ is positive in $T_xW$, and $(h, n, a)$ is positive in $T_xX$ by @eq:oint-normal-first. Move $n$ over the $k$ vectors of $h$. So $(n, h, a)$ has the sign $(-1)^k$ in $T_xX$, and $(h, a)$ has the sign $(-1)^k$ in $T_x\partial X$. Hence $a$ has the sign $(-1)^k$ for the preimage orientation of $(\partial f)^{-1}(Z)$. If $\partial W$ consists of points, $a$ is empty and its sign takes its place.
:::

The lemma is most useful for curves. A compact oriented manifold $W$ of dimension $1$ consists of circles and arcs (@prop:pou-one-manifolds). An arc is directed, and by the rule for the boundary its end has the sign $+1$ and its start the sign $-1$. So
$$ \sum_{x \in \partial W} \operatorname{sign}(x) = 0 . $$ {#eq:oint-sum-zero}
If $W = f^{-1}(Z)$ is such a curve, then @lem:oint-boundary-sign shows that the signs of $(\partial f)^{-1}(Z)$ also have the sum $0$, since the common factor $(-1)^k$ does not matter.

## The conventions of the volume

| Object | Convention | Place |
| --- | --- | --- |
| sum $A \oplus B$ | a basis of $A$, then one of $B$ | @eq:oint-swap |
| product $X \times Y$ | $X$ first; so $[0, 1] \times X$ has $\partial_t$ first | @eq:oint-swap |
| boundary | the outward vector first; $\partial([0, 1] \times X) = \{1\} \times X - \{0\} \times X$ if $\partial X = \emptyset$ | @def:stk-boundary-orientation |
| preimage | the normal space first | @def:oint-preimage-orientation |
| crossing of $f$ and $Z$ | $df(TX)$ first, then $TZ$ | @eq:oint-sign |
| degree of $f$ | the number of $f$ and a point, so the sum of the signs of $\det df$ | @lem:oint-degree-homology |
| two maps $f$, $g$ | $df(TX)$ first, then $dg(TY)$ | @prop:oint-symmetry |
| dual form $\eta_S$ | $\int_S \omega = \int_M \eta_S \wedge \omega$ | @prop:oint-dual-form |
| total space of a bundle | the fibre first, then the base | @def:oint-euler-number |
| fixed point of $f$ | the sign of $\det(1 - df)$ | @thm:oint-lefschetz-count |
| linking of $K$ and $L$ | the degree of $(x, y) \mapsto (y - x)/\lvert y - x \rvert$ on $K \times L$ | @def:oint-linking-number |

The rule for the boundary is the one of G4. The simplex of G5 has the same rule. The boundary formula @eq:shom-boundary gives the face opposite to the first corner the sign $+1$, and an outward vector followed by the edges of this face is a positive basis. Books differ in the other rows. Bott and Tu [@bott1982] put the fibre last and integrate $\omega \wedge \eta_S$. Section 4.6 says what this changes.

::: check chk:oint-orientation
1. Let $N = \mathbb{R}^3$, let $Z$ be the $z$-axis directed upwards, and let $X$ be the plane $z = 0$ with the basis $(\mathbf{e}_2, \mathbf{e}_1)$. What is the sign of the crossing?
2. Which sign does the end point of $W$ in @fig:oint-orientation (b) get if you reverse the orientation of $X$? In $\partial W$, and in $(\partial f)^{-1}(Z)$?
3. Let $X$ be the closed upper half plane with $(\mathbf{e}_1, \mathbf{e}_2)$. In which direction does $\partial X$ run?
:::
