---
title: Collars and gluing
---

Two pieces of cloth can be sewn together along their edges. Two manifolds can be glued along their boundaries, and the seam disappears. For this we need a strip along the boundary that looks like a product.

## Collars

Let $X$ be a manifold with boundary $\partial X$, compact or not. A **collar of the boundary** is a diffeomorphism $\kappa$ from $\partial X \times [0, 1)$ onto an open neighbourhood of $\partial X$ in $X$ with $\kappa(y, 0) = y$ for all $y \in \partial X$. For fixed $y$ the curves $s \mapsto \kappa(y, s)$ start at the boundary and go inward, as in @fig:tubn-collar.

::: figure fig:tubn-collar {fig=g9-tubn-collar width=0.35}
A collar of a surface with two boundary circles. The curves $s \mapsto \kappa(y, s)$ are the flow lines of a vector field that points inward along the boundary. The closed curves are the images of $\partial X \times \{s\}$ for two values of $s$.
:::

::: theorem thm:tubn-collar (Collar theorem) {lean="none: Mathlib has no collar of the boundary of a manifold"}
Let $X$ be a manifold with boundary.

1. The boundary has a collar. Its image can be chosen in a given open neighbourhood of $\partial X$.
2. Let $\partial X$ be compact, let $\kappa_0$ and $\kappa_1$ be collars, and let $U$ be an open neighbourhood of $\partial X$. There are a $\delta > 0$ and a smooth map $\Phi \colon X \times \mathbb{R} \to X$ with $\Phi_0 = \mathrm{id}$ and with $\Phi_1 \circ \kappa_0 = \kappa_1$ on $\partial X \times [0, \delta]$. Each $\Phi_t$ is a diffeomorphism of $X$ that fixes the points of $\partial X$ and the points outside a compact subset of $U$.
:::

::: proof
*Part 1.* We need two maps near $\partial X$: a projection to $\partial X$ and a height above $\partial X$.

*The projection.* The manifold $\partial X$ has no boundary, so by @thm:msrd-whitney it is a closed submanifold of some $\mathbb{R}^K$. The inclusion of $\partial X$ in $\mathbb{R}^K$ extends to a smooth map $J \colon X \to \mathbb{R}^K$. In a chart to a half-space extend it constant in the last coordinate, and add the local extensions with a partition of unity. @sec:trnv-approximation explains why $X$ has one, with its boundary. With the retraction $\rho$ of @lem:trnv-retraction let $r = \rho \circ J$. This map is defined and smooth on an open neighbourhood $O$ of $\partial X$, it goes to $\partial X$, and it is the identity on $\partial X$.

*The height.* Let $(U_i, \varphi_i)$ be charts that cover $X$, and let $(\psi_i)$ be a subordinate partition of unity. Let $b_i$ be the last coordinate of $\varphi_i$ if $U_i$ meets $\partial X$, and $b_i = 1$ if not. Then
$$ b = \sum_i \psi_i b_i \colon X \to [0, \infty) $$ {#eq:tubn-height}
is smooth, and $b = 0$ exactly on $\partial X$. If $v$ is a vector at a point of $\partial X$ that points inward, then $db(v) = \sum \psi_i \, db_i(v) > 0$.

*A local diffeomorphism.* Let $G = (r, b) \colon O \to \partial X \times [0, \infty)$. At $y \in \partial X$ the differential of $G$ is the identity on $T_y\partial X$, and it sends an inward vector to a vector with a positive last component. So it is an isomorphism. In charts $G$ extends to a smooth map between open sets of $\mathbb{R}^n$. Near $y$ the extended $b$ is zero on the boundary of the half-space only, positive on one side and negative on the other. So by the inverse function theorem $y$ has an open neighbourhood $W_y \subseteq O$ in $X$ that $G$ maps diffeomorphically onto an open subset of $\partial X \times [0, \infty)$.

*Injective near the boundary.* Choose compact sets $C_1, C_2, \dots$ that cover $\partial X$, such that each point has a neighbourhood that meets finitely many of them. Choose them so small that each $C_j$ lies in one of the sets $W_y$, and call this set $W_j$. Let
$$ O' = \{ x \in O : x \in W_j \text{ for all } j \text{ with } r(x) \in C_j \} . $$ {#eq:tubn-injective-near}
The complement of $O'$ in $O$ is the union of the closed sets $r^{-1}(C_j) \setminus W_j$, and near each point there are only finitely many of them. So $O'$ is open, and it contains $\partial X$. If $G(x) = G(x')$ with $x, x' \in O'$, then $y = r(x) = r(x')$ lies in some $C_j$, so both points lie in $W_j$, where $G$ is injective. Hence $x = x'$, and $G$ is a diffeomorphism from $O'$ onto an open set.

*The collar.* By @lem:trnv-small-function on $\partial X$ there is a smooth $\varepsilon \colon \partial X \to (0, \infty)$ such that $G(O')$ contains all $(y, s)$ with $0 \leq s < \varepsilon(y)$. Let $\kappa(y, s) = (G|_{O'})^{-1}(y, \varepsilon(y) s)$ for $0 \leq s < 1$. If a neighbourhood of $\partial X$ is given, replace $O$ by its intersection with it.

*Part 2.* We use the microscope in the direction of $s$. For small $s$ let $\kappa_1^{-1}(\kappa_0(y, s)) = (p(y, s), q(y, s))$. Then $p(y, 0) = y$ and $q(y, 0) = 0$, and $a(y) = \frac{\partial q}{\partial s}(y, 0)$ is positive. As in @lem:tubn-microscope the maps
$$ f_t(y, s) = \bigl( p(y, ts) , \ \tfrac1t \, q(y, ts) \bigr) \quad (0 < t \leq 1) , \qquad f_0(y, s) = (y, a(y)s) $$ {#eq:tubn-collar-microscope}
are smooth in $(y, s, t)$, also at $t = 0$. They are diffeomorphisms from $\partial X \times [0, \delta_1)$ onto open sets for some $\delta_1 > 0$. The maps $(y, s) \mapsto (y, ((1 - t) + t \, a(y)) s)$ lead from the identity to $f_0$. Make $\delta_1$ so small that all heights on both paths are less than $1$, so that $\kappa_1$ is defined there. We go along these paths from $f_1$ to the identity, with the step function $h$ in each part. This gives maps $g_t$, $t \in \mathbb{R}$, smooth in all variables, with $g_t = f_1$ for $t \leq 0$ and $g_t(y, s) = (y, s)$ for $t \geq 1$. All $g_t$ fix the points $(y, 0)$.

The velocity of the points $\kappa_1(g_t(y, s))$ is a smooth field $V_t$. It is defined on an open neighbourhood of the compact set $\partial X \times [0, 1]$ in $X \times \mathbb{R}$, since the map $(y, s, t) \mapsto (\kappa_1(g_t(y, s)), t)$ is a diffeomorphism onto an open set. It is zero on $\partial X$. Multiply $V_t$ by a smooth function with compact support in this neighbourhood, and inside $U \times \mathbb{R}$, that is $1$ near $\partial X \times [0, 1]$. By @lem:tubn-time-flow the new field has a flow $\Phi$. A curve that starts at a point $\kappa_0(y, s) = \kappa_1(g_0(y, s))$ with small $s$ stays for $0 \leq t \leq 1$ in the region where the factor is $1$, by the compactness of $\partial X$. There it is $t \mapsto \kappa_1(g_t(y, s))$. So $\Phi_1(\kappa_0(y, s)) = \kappa_1(y, s)$ for small $s$.
:::

The proof shows two pictures of one thing. The function $b$ of @eq:tubn-height is a height, and its level sets near $0$ are the copies of $\partial X$ in the collar. @exr:tubn-collar-field builds a collar in the second way, from a field that points inward.

A first use: the inclusion of $X \setminus \partial X$ in $X$ is a homotopy equivalence, since one can push $X$ into its inside along the collar.

## Gluing two manifolds

Let $X_1$ and $X_2$ be $n$-manifolds with boundary, and let $B_1 \subseteq \partial X_1$ and $B_2 \subseteq \partial X_2$ be unions of components. Let $\varphi \colon B_1 \to B_2$ be a diffeomorphism. On the disjoint union of $X_1$ and $X_2$ identify each $y \in B_1$ with $\varphi(y) \in B_2$. The quotient space is
$$ X = X_1 \cup_\varphi X_2 , $$ {#eq:tubn-glued}
the result of **gluing along the boundary** by $\varphi$. The image of $B_1$ and $B_2$ is the *seam* $B$.

::: proposition prop:tubn-gluing (Gluing along a boundary) {lean="none: Mathlib has no collar of the boundary of a manifold"}
Let $\kappa_1$ and $\kappa_2$ be collars of $\partial X_1$ and $\partial X_2$.

1. The space $X$ is Hausdorff and second countable, and $X_1$ and $X_2$ are closed subspaces.
2. There is exactly one smooth structure on $X$ for which $X_1 \setminus B_1$ and $X_2 \setminus B_2$ are open submanifolds and
$$ \kappa(y, s) = \kappa_1(y, -s) \text{ for } s \leq 0 , \qquad \kappa(y, s) = \kappa_2(\varphi(y), s) \text{ for } s \geq 0 $$ {#eq:tubn-bicollar}
is a diffeomorphism from $B_1 \times (-1, 1)$ onto an open subset. The boundary of $X$ is $(\partial X_1 \setminus B_1) \sqcup (\partial X_2 \setminus B_2)$, and $X_1$ and $X_2$ are smooth submanifolds with boundary.
3. Let $B_1$ be compact, and let $U$ be a neighbourhood of the seam. For two choices of the collars there is a homeomorphism $\Theta \colon X \to X$ that is a diffeomorphism from the first smooth structure to the second. It maps $X_1$ to $X_1$ and $X_2$ to $X_2$, and it is the identity on the seam and outside $U$. If $X$ has an orientation, $\Theta$ preserves it.
4. Let $X_1$ and $X_2$ be oriented. Then $X$ has an orientation that restricts to the given ones exactly if $\varphi$ reverses the boundary orientations.
:::

::: proof
*Part 1.* A subset of $X$ is open if its intersections with $X_1$ and $X_2$ are open. The map $\kappa$ of @eq:tubn-bicollar is a bijection onto a neighbourhood of $B$, and it is a homeomorphism onto this open set, since its restrictions to $s \leq 0$ and $s \geq 0$ are. So $X$ is locally Euclidean along $B$. Two points outside of $B$ have disjoint neighbourhoods. For a point $\kappa(y, 0)$ and a point $x \notin B$ take a set $\kappa(N \times (-\varepsilon, \varepsilon))$ whose closure is small enough to miss $x$. Two points of the seam are separated by sets $\kappa(N \times (-1, 1))$. The set $X_1$ is closed, since its complement $X_2 \setminus B_2$ is open, and in the same way $X_2$ is closed. Countable bases of the three open sets $X_1 \setminus B_1$, $X_2 \setminus B_2$ and $\kappa(B_1 \times (-1, 1))$ give one of $X$.

*Part 2.* These three open sets cover $X$, and each of them has a smooth structure. The intersection of the third with the first is $\kappa(B_1 \times (-1, 0))$, and there both structures agree, since $\kappa_1$ is a diffeomorphism. The same holds for the second. So together they give one smooth structure, and there is no other choice. In it $X_1$ is, near the seam, the part $s \leq 0$ of a product.

*Part 3.* Let $\kappa_i'$ be the second choice. By @thm:tubn-collar there are diffeomorphisms $\Theta_i$ of $X_i$ with $\Theta_i \circ \kappa_i = \kappa_i'$ near $B_i$. They fix the points of $\partial X_i$ and the points outside $U$. For this apply the theorem to the open submanifold of $X_i$ without the other boundary components, whose boundary is the compact $B_i$. Then $\Theta_1$ and $\Theta_2$ fit together to a homeomorphism $\Theta$. Near the seam it sends $\kappa(y, s)$ to $\kappa'(y, s)$, so it is a diffeomorphism there. Each $\Theta_i$ is the end of a flow that starts at the identity, so it preserves orientations.

*Part 4.* Let $u$ be the direction of growing $s$ at a point $y$ of the seam, and let $w = (w_1, \dots, w_{n-1})$ be a basis of $T_yB_1$. In $X_1$ the direction $u$ points outward, so by @def:stk-boundary-orientation $(u, w)$ is positive in $X_1$ exactly if $w$ is positive in $\partial X_1$. In $X_2$ the outward direction is $-u$. So $(u, w)$ is positive in $X_2$ exactly if $d\varphi(w)$ is negative in $\partial X_2$. The two orientations agree across the seam exactly if $\varphi$ sends positive bases to negative bases. For $n = 1$ the same holds with signs of points in the place of bases.
:::

The same construction and the same proof work if $B_1$ and $B_2$ are disjoint unions of components of the boundary of one manifold.

The smooth structure itself depends on the collars, and only its class up to diffeomorphisms does not. For example, glue two half-cylinders $S^1 \times [0, \infty)$ by the identity of the circle, and use the collar $\kappa_2(y, s) = (y + s, s)$ on one side, with the angle $y$. A straight line, on which $y$ is constant, is then not a smooth curve at the seam. The map $\Theta$ straightens the picture.

If we cut a manifold into two pieces, gluing gives it back.

::: corollary cor:tubn-cut (Cutting and gluing back) {lean="none: Mathlib has no gluing of manifolds along a boundary"}
Let $M$ be an $n$-manifold without boundary that is the union of two closed subsets $X_1$ and $X_2$. Let both be $n$-dimensional submanifolds with the same boundary $B = X_1 \cap X_2$, and let $B$ be compact. Then $M$ is diffeomorphic to $X_1 \cup_{\mathrm{id}} X_2$, by a map that sends each piece to itself and is the identity outside a given neighbourhood of $B$. If $M$ is oriented, the map preserves the orientation, where $X_1$ and $X_2$ have the orientations from $M$.
:::

::: proof
At each point of $B$ the vectors that point into $X_2$ form a convex set. So a partition of unity gives a vector field along $B$ that points into $X_2$ everywhere, and it trivializes the normal bundle of $B$. By @thm:tubn-tubular there is a tube $e \colon B \times (-1, 1) \to M$ whose curves $s \mapsto e(y, s)$ enter $X_2$ at $s = 0$. They do not meet $B$ again, so $e(y, s)$ lies in $X_2$ exactly for $s \geq 0$, and in $X_1$ exactly for $s \leq 0$. Hence $\kappa_1(y, s) = e(y, -s)$ and $\kappa_2(y, s) = e(y, s)$ are collars. For these collars $\kappa = e$ in @eq:tubn-bicollar, and the identity is a diffeomorphism from $M$ to $X_1 \cup_{\mathrm{id}} X_2$. For other collars add the map $\Theta$ of @prop:tubn-gluing. The identity and $\Theta$ preserve the orientation.
:::

If $M$ has a boundary that does not meet $B$, the same proof works in $M \setminus \partial M$.

## Different gluing maps

::: proposition prop:tubn-isotopic-gluing (Isotopic gluing maps) {lean="none: Mathlib has no collar of the boundary of a manifold"}
Let $X_1$, $X_2$, $B_1$ and $B_2$ be as above, with $B_1$ compact, and let $\varphi_0, \varphi_1 \colon B_1 \to B_2$ be diffeomorphisms.

1. If $\varphi_0$ and $\varphi_1$ are isotopic through diffeomorphisms, there is a diffeomorphism from $X_1 \cup_{\varphi_0} X_2$ to $X_1 \cup_{\varphi_1} X_2$ that is the identity on $X_1$ and outside a given neighbourhood of $B_2$ in $X_2$.
2. Let $X_1'$, $X_2'$, $B_1'$ and $B_2'$ be a second set of such data, and let $\varphi \colon B_1 \to B_2$ and $\varphi' \colon B_1' \to B_2'$ be diffeomorphisms. Let $\alpha \colon X_1 \to X_1'$ and $\beta \colon X_2 \to X_2'$ be diffeomorphisms with $\alpha(B_1) = B_1'$ and $\beta(B_2) = B_2'$. If $\varphi' \circ \alpha = \beta \circ \varphi$ on $B_1$, then $X_1 \cup_\varphi X_2$ and $X_1' \cup_{\varphi'} X_2'$ are diffeomorphic. If both of these manifolds are oriented and $\alpha$ and $\beta$ preserve the orientations, so does the diffeomorphism.
:::

::: proof
*Part 1.* Let $\varphi_t$ be the isotopy, constant in $t$ for $t \leq 0$ and for $t \geq 1$. Then $\psi_t = \varphi_t \circ \varphi_0^{-1}$ is an isotopy of $B_2$ from the identity to $\varphi_1 \circ \varphi_0^{-1}$. Let $0 < \delta < 1$. Define $\Psi \colon X_2 \to X_2$ on the collar by
$$ \Psi(\kappa_2(y, s)) = \kappa_2\bigl( \psi_{2 - 3s/\delta}(y), \ s \bigr) \qquad \text{for } y \in B_2 , $$ {#eq:tubn-collar-twist}
and as the identity elsewhere. It is $\varphi_1 \circ \varphi_0^{-1}$ on each copy of $B_2$ with $s \leq \delta/3$, and the identity for $s \geq 2\delta/3$. So $\Psi$ is a diffeomorphism of $X_2$. The identity of $X_1$ and $\Psi$ fit together: a point $y \in B_1$ is identified with $\varphi_0(y)$ on the left, and $\Psi(\varphi_0(y)) = \varphi_1(y)$ is identified with $y$ on the right. Near the seam this map sends $\kappa_2(\varphi_0(y), s)$ to $\kappa_2(\varphi_1(y), s)$. So it respects the maps @eq:tubn-bicollar and is smooth.

*Part 2.* If $y \in B_1$ is identified with $\varphi(y)$, then $\alpha(y)$ is identified with $\varphi'(\alpha(y)) = \beta(\varphi(y))$. So $\alpha$ and $\beta$ fit together to a homeomorphism. It is a diffeomorphism if $X_1' \cup_{\varphi'} X_2'$ has the smooth structure of the collars $\alpha \circ \kappa_1 \circ (\alpha^{-1} \times \mathrm{id})$ and $\beta \circ \kappa_2 \circ (\beta^{-1} \times \mathrm{id})$ of $B_1'$ and $B_2'$. By part 3 of @prop:tubn-gluing this structure is diffeomorphic to any other one, by a map that preserves the orientation.
:::

::: example ex:tubn-solid-tori (Two solid tori)
Let $V = D^2 \times S^1$, with points $(z, w) \in \mathbb{C}^2$, $|z| \leq 1$, $|w| = 1$. Its boundary is the torus with the angles $\alpha$ of $z$ and $\beta$ of $w$. The curve $\beta = 0$, a *meridian*, bounds a disc in $V$. An integer matrix $A$ with determinant $\pm 1$ gives a diffeomorphism of the torus,
$$ \varphi_A(\alpha, \beta) = (a\alpha + b\beta, \ c\alpha + d\beta) , \qquad A = \begin{pmatrix} a & b \\ c & d \end{pmatrix} . $$ {#eq:tubn-torus-matrix}
Glue two copies $V_1$ and $V_2$ of $V$ by $\varphi_A \colon \partial V_1 \to \partial V_2$ to a closed 3-manifold $M_A$. The meridian of $V_1$ goes to a curve with the angles $(a\alpha, c\alpha)$.

*Only $a$ modulo $c$ and $|c|$ matter, up to the sign of $a$.* The maps $(z, w) \mapsto (zw^m, w)$, $(\bar{z}, w)$ and $(z, \bar{w})$ are diffeomorphisms of $V$. On the boundary they are the matrices $\begin{pmatrix} 1 & m \\ 0 & 1 \end{pmatrix}$, $\begin{pmatrix} -1 & 0 \\ 0 & 1 \end{pmatrix}$ and $\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$. By part 2 of @prop:tubn-isotopic-gluing we may multiply $A$ by them on both sides. From the right they change the second column to any other column that completes $(a, c)$ to determinant $\pm 1$, and the sign of the first column. From the left they change $a$ to $a + mc$ and the signs of $a$ and $c$. So we may take $c \geq 0$.

*$c = 0$.* Then $a = \pm 1$, and we may take $A = I$. Two copies of $D^2 \times S^1$ glued by the identity give $S^2 \times S^1$, since two discs glued by the identity of the circle give $S^2$.

*$c = 1$.* We may take $a = 0$ and $\varphi_A(\alpha, \beta) = (\beta, \alpha)$. The sphere $S^3$ of the pairs with $|z_1|^2 + |z_2|^2 = 1$ is the union of the solid tori $|z_1| \leq |z_2|$ and $|z_2| \leq |z_1|$. The first has the coordinates $z = z_1/|z_2|$ and $w = z_2/|z_2|$, the second $z = z_2/|z_1|$ and $w = z_1/|z_1|$. On the common torus the change of coordinates exchanges the two angles. So $M_A \cong S^3$ by @cor:tubn-cut and part 2 of @prop:tubn-isotopic-gluing.

*$c = m \geq 2$.* Let $\zeta = e^{2\pi i/m}$, let $r$ be prime to $m$, and let $rs \equiv 1$ modulo $m$. The lens space $L(m, r)$ is the quotient of $S^3$ by the maps $(z_1, z_2) \mapsto (\zeta^k z_1, \zeta^{kr} z_2)$ (@prop:covr-lens). They respect the two solid tori. In the first one the map $(z, w) \mapsto (zw^{-s}, w^m)$ takes the same value exactly at the points of one orbit, so it gives a diffeomorphism from the quotient of the solid torus to $V$. In the second one the group acts by $(z, w) \mapsto (\zeta^{kr}z, \zeta^k w)$, and we use $(z, w) \mapsto (zw^{-r}, w^m)$. With the angles $\theta_1$ and $\theta_2$ of $z_1$ and $z_2$ the new coordinates are $(\alpha, \beta) = (\theta_1 - s\theta_2, m\theta_2)$ and $(\alpha', \beta') = (\theta_2 - r\theta_1, m\theta_1)$. So
$$ \begin{pmatrix} \alpha' \\ \beta' \end{pmatrix} = \begin{pmatrix} -r & (1 - rs)/m \\ m & s \end{pmatrix} \begin{pmatrix} \alpha \\ \beta \end{pmatrix} . $$ {#eq:tubn-lens-matrix}
Hence, for the same reason, $M_A \cong L(m, r)$ for each $A$ with $c = \pm m$ and $a \equiv \pm r$ modulo $m$.

The fundamental group confirms this. By the theorem of Seifert and van Kampen, $\pi_1(M_A)$ is the group $\mathbb{Z}$ of $V_2$ with one relation, from the disc of $V_1$ that is glued along a curve of the class $c$. So it is $\mathbb{Z}/c$: trivial, $\mathbb{Z}$, or $\mathbb{Z}/m$. For example, $A = \begin{pmatrix} 1 & 0 \\ 2 & 1 \end{pmatrix}$ gives $L(2, 1) = \mathbb{R}P^3$.
:::

The determinant has the following meaning. If both copies of $V$ have the same orientation, a matrix with determinant $-1$ reverses the boundary orientation, and part 4 of @prop:tubn-gluing gives an orientation of $M_A$. If the determinant is $1$, as for the last matrix, give one of the two copies the opposite orientation.

## The double

::: definition def:tubn-double (Double) {lean="none: Mathlib has no gluing of manifolds along a boundary"}
The **double of a manifold** $X$ with boundary is $D(X) = X \cup_{\mathrm{id}} X$, two copies of $X$ glued by the identity of $\partial X$.
:::

The double of $X$ is a manifold without boundary, and it is compact if $X$ is compact. The exchange of the two copies is a diffeomorphism of $D(X)$ whose fixed points form the seam, if both copies use the same collar. An orientation of $X$ and the opposite one on the second copy give an orientation of $D(X)$. For example, $D(D^n) = S^n$, and the double of the annulus $S^1 \times [0, 1]$ is the torus. The double of the Möbius band is the Klein bottle (@exr:tubn-double-mobius). The double embeds each manifold with boundary in a manifold without boundary of the same dimension.

::: check chk:tubn-gluing
1. Find a collar of the closed ball $D^n$, and a height function $b$ as in @eq:tubn-height.
2. Glue the two ends of $[0, 1] \times S^1$ to each other by $(1, w) \mapsto (0, w)$, and by $(1, w) \mapsto (0, \bar{w})$. Which surfaces do you get? Which gluing map respects the orientation rule?
3. Which manifold is $M_A$ in @ex:tubn-solid-tori for $A = \begin{pmatrix} 7 & 3 \\ 2 & 1 \end{pmatrix}$?
4. Where does the proof of part 3 of @prop:tubn-gluing use that $B_1$ is compact?
:::
