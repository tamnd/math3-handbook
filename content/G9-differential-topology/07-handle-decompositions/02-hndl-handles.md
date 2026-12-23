---
title: Handles
---

In this section $W$ is an $n$-manifold with compact boundary, and $0 \leq \lambda \leq n$. We write $x$ for a point of $D^\lambda$ and $y$ for a point of $D^{n-\lambda}$. The brick is glued along a smooth embedding
$$ \varphi \colon S^{\lambda-1} \times D^{n-\lambda} \to \partial W , \qquad A = \varphi(S^{\lambda-1} \times D^{n-\lambda}) , \qquad C = \varphi(S^{\lambda-1} \times S^{n-\lambda-1}) . $$ {#eq:hndl-attaching-map}
As a space, $W \cup_\varphi (D^\lambda \times D^{n-\lambda})$ is the disjoint union of $W$ and the brick, with each point $(x, y)$ for $|x| = 1$ identified with $\varphi(x, y)$.

## Gluing along a side

@prop:tubn-gluing glues along whole components of the boundary. Here $A$ is only a part of $\partial W$, with the edge $C$. At a point of $C$ the smooth boundary of $W$ and the corner of the brick come together, as in @fig:hndl-corner. In a plane section $W$ has the angle $\pi$ there and the brick the angle $\pi/2$. So the sum has the angle $3\pi/2$. We press this angle to $\pi$, in the same way as @prop:tubn-corners opens the angle $\pi/2$ to $\pi$.

::: figure fig:hndl-corner {fig=g9-hndl-corner width=0.95}
A plane section near a point of $C$. (a) The manifold $W$ is the set $s \leq 0$, and the brick is the set $s \geq 0$, $t \leq 0$. They meet along the side $A$, where $s = 0$ and $t \leq 0$. The boundary of the union has a corner of the angle $3\pi/2$. (b) The image under the map $e$, which multiplies the angle $\psi$ by $2/3$. The thin curves are the levels of the height $h_0$ of @eq:hndl-height.
:::

*Coordinates.* On the brick we use $s = 1 - |x|^2$ and $t = |y|^2 - 1$. For $u \in S^{\lambda-1}$ and $w \in S^{n-\lambda-1}$ the point
$$ \bigl( \sqrt{1 - s} \, u, \ \sqrt{1 + t} \, w \bigr) , \qquad 0 \leq s < 1 , \quad -1 < t \leq 0 , $$ {#eq:hndl-brick-coordinates}
has the *corner coordinates* $(u, w, s, t)$. The side $S^{\lambda-1} \times D^{n-\lambda}$ is $s = 0$, and $s \mapsto (\sqrt{1-s}\, u, y)$ is a collar of this side in the brick, also near its edge.

On $W$ choose a collar $\kappa \colon \partial W \times [0, 1) \to W$ (@thm:tubn-collar) and a tube $\tau \colon C \times (-\beta, \beta) \to \partial W$ of the edge that continues the coordinate $t$ of $A$:
$$ \tau\bigl( \varphi(u, w), t \bigr) = \varphi\bigl( u, \sqrt{1 + t} \, w \bigr) \qquad \text{for } t \leq 0 . $$ {#eq:hndl-edge-tube}
Such a $\tau$ exists. Embed the compact manifold $\partial W$ in a space $\mathbb{R}^N$ (@prop:pou-compact-embedding). The embedding $\varphi$ is smooth up to the edge, so it extends to a smooth map of $S^{\lambda-1} \times \{ |y| < 1 + \beta' \}$ into $\mathbb{R}^N$. For small $\beta'$ the smooth retraction of @lem:trnv-retraction brings its values back to $\partial W$. The new map is an embedding for small $\beta'$, since it is one on a compact set and has an invertible derivative there.

*The charts.* The union $Z = W \cup_\varphi (D^\lambda \times D^{n-\lambda})$ gets three kinds of charts.

1. The charts of $W \setminus A$, and those of the brick away from $s = 0$ and from the corners.
2. Along the open side $A \setminus C$ the bicollar as in @eq:tubn-bicollar: $(\varphi(u, y), s) \mapsto \kappa(\varphi(u, y), -s)$ for $s \leq 0$, and the point $(\sqrt{1 - s}\, u, y)$ of the brick for $s \geq 0$.
3. Along the edge $C$ let $L = \{ (s, t) : s \leq 0 \text{ or } t \leq 0 \}$. The map
$$ G(c, s, t) = \kappa(\tau(c, t), -s) \ \text{ for } s \leq 0 , \qquad G(c, s, t) = \bigl( \sqrt{1-s} \, u, \sqrt{1+t} \, w \bigr) \ \text{ for } s \geq 0 , t \leq 0 , $$ {#eq:hndl-edge-chart}
with $c = \varphi(u, w)$, is a homeomorphism from a neighbourhood of $C \times \{(0, 0)\}$ in $C \times L$ onto a neighbourhood of $C$ in $Z$. By @eq:hndl-edge-tube the two formulas agree for $s = 0$. Write $(s, t) = (-\rho \sin \psi, \rho \cos \psi)$ with $0 \leq \psi \leq 3\pi/2$. The chart is $G$ followed backwards, and then
$$ e(s, t) = \bigl( \rho \cos \tfrac{2\psi}{3} , \ \rho \sin \tfrac{2\psi}{3} \bigr) , $$ {#eq:hndl-press}
a homeomorphism from $L$ onto the closed upper half-plane.

::: lemma lem:hndl-side (Gluing along a side) {lean="none: Mathlib has no gluing of manifolds along a boundary"}
1. These charts form a smooth structure on $Z$, and $Z$ is an $n$-manifold with the boundary
$$ \partial Z = \bigl( \partial W \setminus \varphi(S^{\lambda-1} \times \operatorname{int} D^{n-\lambda}) \bigr) \cup \bigl( D^\lambda \times S^{n-\lambda-1} \bigr) . $$ {#eq:hndl-new-boundary}
The two pieces are glued along $C$ as in @prop:tubn-gluing. Outside $C$ both $W$ and the brick are smooth submanifolds of $Z$ with boundary.
2. For two choices of $(\kappa, \tau)$ and a neighbourhood $U$ of $A$ there is a homeomorphism $\Theta \colon Z \to Z$ that is a diffeomorphism from the first structure to the second. It is the identity on the brick and outside $U$, and it maps $W$ to $W$.
3. If $\alpha \colon W \to W'$ is a diffeomorphism, then $W \cup_\varphi (D^\lambda \times D^{n-\lambda}) \cong W' \cup_{\alpha\varphi} (D^\lambda \times D^{n-\lambda})$, by $\alpha$ on $W$ and the identity on the brick, for a suitable choice of $(\kappa, \tau)$ on $W'$.
4. If $\varphi_0$ and $\varphi_1$ are isotopic embeddings, the two results are diffeomorphic, by a map that is the identity on the brick and outside a given neighbourhood of $\partial W$, and that maps $W$ to $W$.
5. Let $W$ and the brick be oriented. Then $Z$ has an orientation that restricts to both exactly if $\varphi$ reverses the orientation, where $S^{\lambda-1} \times D^{n-\lambda}$ is oriented as a part of the boundary of the brick.
:::

::: proof
*Part 1.* Take away $C$. Then $A \setminus C$ is a union of components of the boundary of $W \setminus C$, and the same holds for the open side of the brick. So @prop:tubn-gluing applies to $W \setminus C$ and the brick without its corners: $Z \setminus C$ is Hausdorff and second countable, and the charts 1 and 2 form a smooth structure. At a point where $G$ and a chart of the second kind meet, we have $s$ near $0$ and $t < 0$. There $G$ is the bicollar, written with the coordinates $(u, w, t)$ of $A$. Where $G$ meets $W \setminus A$ or the brick, it is a diffeomorphism onto its image, and $e$ is one outside of $\rho = 0$. So the charts of the third kind fit to the others. Now let $p \in C$ and $q \neq p$. If $q \in C$, the chart $G$ gives disjoint neighbourhoods. If $q \notin C$, take a small compact neighbourhood $L_0$ of $(0, 0)$ in $L$ with $q \notin G(C \times L_0)$. This set is a neighbourhood of $p$. It is compact, and its parts in $W$ and in the brick are closed there. So it is closed in $Z$, and its complement is a neighbourhood of $q$.

The boundary points are the points with $\psi = 0$ and with $\psi = 3\pi/2$, and the points of the two boundaries away from $A$. In the chart at $C$ the boundary is the line with the coordinate $\rho = t$ on the side of $\partial W$, and $-\rho = -s$ on the side of $D^\lambda \times S^{n-\lambda-1}$. This is the bicollar @eq:tubn-bicollar for the collar $\tau$ of $C$ and the collar $s \mapsto (\sqrt{1-s}\, u, w)$.

*Part 2, different collars.* Let $\tau$ stay and let $\kappa$, $\kappa'$ be two collars. Part 2 of @thm:tubn-collar gives diffeomorphisms $\Phi_r$ of $W$ that fix the points of $\partial W$, start at the identity, and satisfy $\Phi_1 \circ \kappa = \kappa'$ near $\partial W$. They are the flow of a time-dependent field. Multiply the field by a function with compact support in $U$ that is $1$ near $A$. The points of $A$ stay fixed, so near $A$ the new flow still satisfies $\Phi_1 \circ \kappa = \kappa'$. Let $\Theta = \Phi_1$ on $W$ and the identity on the brick. In the charts 2 and 3 of both structures $\Theta$ is the identity near $A$, so it is a diffeomorphism.

*Part 2, different tubes.* Let $\kappa$ stay and let $\tau$, $\tau'$ be two tubes. Near $C \times \{0\}$ we can write $\tau'^{-1} \circ \tau = (p, q)$. For $t \leq 0$ this is the identity. So $p(c, 0) = c$ and $\frac{\partial q}{\partial t}(c, 0) = 1$, since this derivative can be computed from the side $t \leq 0$. By @lem:tubn-microscope the maps
$$ f_r(c, t) = \bigl( p(c, rt), \tfrac1r q(c, rt) \bigr) \quad (0 < r \leq 1) , \qquad f_0 = \mathrm{id} $$ {#eq:hndl-edge-microscope}
are smooth in $(c, t, r)$ and embeddings for small $t$, and each of them is the identity for $t \leq 0$. The velocity of $\tau' \circ f_r$ is a field near $C$ in $\partial W$ that vanishes on $A$. Continue it by $0$ on $A$, and multiply it by a function that is $1$ near $C$ and has its support near $C$. Its flow $\Psi_r$ is the identity on $A$, and $\Psi_1 \circ \tau' = \tau$ near $C$. Extend it into $W$: let $\Theta(\kappa(p, s)) = \kappa(\Psi_{\chi(s)}(p), s)$ with a smooth $\chi$ that is $1$ near $s = 0$ and $0$ for $s \geq \delta$, and let $\Theta$ be the identity elsewhere. Near $\partial W$ this $\Theta$ commutes with $\kappa$, and on the brick it is the identity. So it is a diffeomorphism from the structure of $(\kappa, \tau')$ to that of $(\kappa, \tau)$.

*Part 3.* Take $\kappa' = \alpha \circ \kappa \circ (\alpha^{-1} \times \mathrm{id})$ and $\tau' = \alpha \circ \tau \circ (\alpha^{-1} \times \mathrm{id})$. Then the map is the identity in all charts.

*Part 4.* By @thm:tubn-isotopy-extension in the manifold $\partial W$ there is an ambient isotopy $\Phi$ of $\partial W$ with $\Phi_1 \circ \varphi_0 = \varphi_1$. The map $\alpha(\kappa(p, s)) = \kappa(\Phi_{\chi(s)}(p), s)$, continued by the identity, is a diffeomorphism of $W$ with $\alpha \circ \varphi_0 = \varphi_1$. Use part 3 with $W' = W$, and then part 2.

*Part 5.* For $Z \setminus C$ the claim is part 4 of @prop:tubn-gluing. An orientation of $Z \setminus C$ extends over $C$: in a chart at a point of $C$ the edge has codimension $2$, so a small half-ball without the edge is connected. Its orientation is the one of the chart or the opposite one, and both extend.
:::

The lemma holds in the same way for finitely many bricks whose sides $A_1, \dots, A_k$ are disjoint, with different values of $\lambda$. Since part 2 needs only the points near $A_i$, it does not matter whether we glue them one after the other or all at once. If $C$ is empty, for $\lambda = n$, only the charts 1 and 2 are needed.

Two facts about reflections and rotations follow at once. For $P \in \mathrm{O}(\lambda)$ and $Q \in \mathrm{O}(n - \lambda)$ the maps $\varphi$ and $\varphi \circ (P \times Q)$ give diffeomorphic results: use the identity on $W$ and $P \times Q$ on the brick. The functions $s$ and $t$ do not change under $P \times Q$.

## The definition

::: definition def:hndl-handle (Handle, core, cocore) {lean="none: Mathlib has no gluing of manifolds along a boundary"}
Let $W$ be an $n$-manifold with compact boundary, and let $\varphi$ be an *attaching map* as in @eq:hndl-attaching-map. We say that $W \cup_\varphi (D^\lambda \times D^{n-\lambda})$, with the smooth structure of @lem:hndl-side, comes from $W$ by attaching a **handle of index $\lambda$**, or a $\lambda$-handle. In the handle $h = D^\lambda \times D^{n-\lambda}$

- the *core* is $D^\lambda \times 0$ and the *cocore* is $0 \times D^{n-\lambda}$;
- the **attaching sphere** is $\varphi(S^{\lambda-1} \times 0)$, the boundary of the core, in $\partial W$;
- the **belt sphere** is $0 \times S^{n-\lambda-1}$, the boundary of the cocore, in the new boundary.
:::

@fig:hndl-parts shows the parts. Two cases need a separate look. For $\lambda = 0$ the attaching sphere is empty, and $W \cup h$ is the disjoint union of $W$ and a ball. Its belt sphere is the whole sphere $S^{n-1}$. For $\lambda = n$ the core is the whole handle, the belt sphere is empty, and a union of components of $\partial W$ that is a sphere $S^{n-1}$ is closed with a ball.

::: figure fig:hndl-parts {fig=g9-hndl-parts width=0.9}
A 1-handle in dimension $3$ and a 2-handle in dimension $3$, with the core, the cocore, the attaching sphere and the belt sphere. In (a) the attaching sphere consists of two points and the belt sphere is a circle. In (b) it is the other way round.
:::

The homotopy type sees the core only.

::: lemma lem:hndl-core (A handle shrinks to its core) {lean="none: Mathlib has no gluing of manifolds along a boundary"}
Let $D = D^\lambda \times 0$ be the core. Then $W \cup D$ is a deformation retract of $W \cup_\varphi h$. So up to homotopy a $\lambda$-handle attaches one cell of dimension $\lambda$, along the map $\varphi|_{S^{\lambda-1} \times 0}$.
:::

::: proof
The set $D^\lambda \times \{0\} \cup S^{\lambda-1} \times [0, 1]$ is a deformation retract of $D^\lambda \times [0, 1]$: move each point on the ray from $(0, 2)$ through it. Let $r_a(x, b) = (\xi_a(x, b), \eta_a(x, b))$ be this deformation. For $w \in S^{n-\lambda-1}$ and $b \in [0, 1]$ let $R_a(x, bw) = (\xi_a(x, b), \eta_a(x, b) w)$. The points $(x, 0)$ do not move, so $R_a$ is well defined and continuous at $b = 0$. It deforms the handle to the union of the core and the side $S^{\lambda-1} \times D^{n-\lambda}$, and it fixes this union. Continue it by the identity of $W$.
:::

## Handles inside a manifold

Often a handle already lies in a manifold, and we want to see that the manifold is a smaller one with this handle attached. The following lemma does this. It replaces the corner by a vector field that points out of everything.

::: lemma lem:hndl-recognition (Recognizing a handle) {lean="none: Mathlib has no gluing of manifolds along a boundary"}
Let $X$ be an $n$-manifold without boundary, and let $W \subseteq Y$ be closed subsets of $X$ that are $n$-dimensional submanifolds with compact boundary. Let $h$ be an embedding of an open neighbourhood $O$ of $D^\lambda \times D^{n-\lambda}$ in $\mathbb{R}^n$ into $X$ with
$$ h^{-1}(W) = \{ (x, y) \in O : |x| \geq 1 \} , \qquad Z = W \cup h(D^\lambda \times D^{n-\lambda}) \subseteq Y \setminus \partial Y . $$ {#eq:hndl-inside}
Let $K = \overline{Y \setminus Z}$ be compact. Suppose that a smooth field $\eta$ and a smooth function $g$ on a neighbourhood of $K$ satisfy $\eta g > 0$. Suppose also that $\eta$ points out of $W$ along $\partial W \cap K$ and out of $Y$ along $\partial Y$. Along $h(D^\lambda \times S^{n-\lambda-1})$ let it point out of the handle, that is, $|y|$ grows along $\eta$. Then
$$ Y \cong W \cup_\varphi (D^\lambda \times D^{n-\lambda}) , \qquad \varphi = h|_{S^{\lambda-1} \times D^{n-\lambda}} , $$
by a diffeomorphism that is the identity outside a given neighbourhood of $K$. The same holds for finitely many handles with disjoint images, also of different indices. It also holds if $W$ and $Y$ have common boundary components that do not meet $K$ or the handles.
:::

::: proof
The proof has three steps. Away from the edge the abstract structure on $Z$ is the one of $X$. A level of a height function near $\partial Z$ bounds a smooth copy of $Z$ inside $X$. The flow of $\eta$ fills the gap up to $\partial Y$. We write the points of $h(O)$ as points of $O$.

*Step 1.* On a neighbourhood of the side $A$ the functions $s = 1 - |x|^2$ and $t = |y|^2 - 1$ are defined in $X$, and $W$ is the set $s \leq 0$ there. Choose the collar $\kappa$ of $\partial W$ such that $\kappa(h(u, y), s) = h(\sqrt{1 + s}\, u, y)$ for $u \in S^{\lambda-1}$, $|y| < 1 + \beta$ and small $s$. It comes from the flow of a field on $W$ that points inward along $\partial W$ and that is prescribed near $A$. Choose $\tau(h(u, w), t) = h(u, \sqrt{1 + t}\, w)$. Then the bicollar and the map $G$ of @eq:hndl-edge-chart are $h$ in polar coordinates. So on $Z \setminus C$ the structure of @lem:hndl-side is the one of $X$. We write $Z_e$ for $Z$ with the structure of the lemma.

*Step 2.* In the half-plane of @eq:hndl-press the second coordinate is a height. As a function on $L$ it is
$$ h_0(s, t) = \rho \sin \tfrac{2\psi}{3} , \qquad (s, t) = (-\rho \sin\psi, \rho\cos\psi) . $$ {#eq:hndl-height}
It is smooth on $Z_e$ near $C$, it is $0$ on $\partial Z$ and positive inside, and its differential is not $0$ on $Z_e$. For $\rho > 0$ it is also smooth for the structure of $X$, and with $\theta = \psi/3$ a computation in polar coordinates gives
$$ \frac{\partial h_0}{\partial s} = -\sin 2\theta \sin 3\theta - \tfrac23 \cos 2\theta \cos 3\theta = - \tfrac16 \bigl( 5 \cos \theta - \cos 5\theta \bigr) . $$ {#eq:hndl-height-derivative}
Here $0 \leq \theta \leq \pi/2$. Let $\theta' = \pi/2 - \theta$. Then $\cos\theta = \sin\theta'$ and $\cos 5\theta = \sin 5\theta'$. Since $|\sin 5\theta'| \leq 5 \sin\theta'$, with equality only for $\theta' = 0$, the derivative is negative for $\psi < 3\pi/2$ and $0$ for $\psi = 3\pi/2$. The reflection $\psi \mapsto 3\pi/2 - \psi$ exchanges $s$ and $t$ and keeps $h_0$. So $\partial h_0/\partial t$ is negative for $\psi > 0$ and $0$ for $\psi = 0$. The field $\eta$ points out of $W$ and out of the handle, so $\eta s > 0$ and $\eta t > 0$ near $C$. Hence $\eta h_0 < 0$ near $C$, outside of $C$.

At the other points of $\partial Z$ a function that is $0$ on $\partial Z$, positive inside $Z$ and without a critical point has a negative derivative along $\eta$. With a partition of unity we get from these functions and $h_0$ a smooth function $H$ on $Z_e$ near $\partial Z$, equal to $h_0$ near $C$. It is $0$ on $\partial Z$ and positive inside, with $dH \neq 0$ along $\partial Z$, and $\eta H < 0$ along $\partial Z \setminus C$. Since $\partial Z$ is compact, there is a $\delta > 0$ such that on $\{ 0 \leq H \leq \delta \}$ we have $dH \neq 0$ for the structure of $Z_e$, and $\eta H < 0$ outside of $C$. Let $Z_\delta$ be $Z$ without $\{ H < \delta \}$. It does not meet $C$, so it is a submanifold of $X$ with boundary, and $\eta$ points out of it. The set $\{ H \leq \delta \}$ in $Z_e$ is a product $\partial Z \times [0, \delta]$ by @thm:mrse-regular-interval for the function $-H$. Press a slightly larger collar $\partial Z \times [0, 2\delta']$ onto its part $\partial Z \times [\delta, 2\delta']$. This is a diffeomorphism $Z_e \cong Z_\delta$ that is the identity away from $\partial Z$.

*Step 3.* Let $K_\delta = \overline{Y \setminus Z_\delta}$, for $\delta$ so small that $\eta$ and $g$ are defined near it with $\eta g > 0$. It is compact. Follow a flow line of $\eta$ backwards from a point of $K_\delta$. Along it $g$ falls with a speed that has a positive lower bound on $K_\delta$, so the line leaves $K_\delta$ after a finite time. It cannot leave through $\partial Y$, where $\eta$ points out. So it goes into $Z_\delta$ through $\partial Z_\delta$. In the same way each line from $\partial Z_\delta$ reaches $\partial Y$ forwards, after a time $T > 0$ that is smooth, since the line is transverse to $\partial Y$. A line that has entered $K_\delta$ does not come back to $Z_\delta$, since $\eta$ points out of $Z_\delta$. So $(q, r) \mapsto \theta_{rT(q)}(q)$, with the flow $\theta$ of $\eta$, is a diffeomorphism from $\partial Z_\delta \times [0, 1]$ onto $K_\delta$, and it extends to small negative $r$. Pressing $(-\varepsilon, 1]$ onto $(-\varepsilon, 0]$ gives $Y \cong Z_\delta$.
:::

In Step 2 of this proof we can press along flow lines of $\eta$ away from a small neighbourhood of $C$. Then the diffeomorphism moves the points along flow lines of $\eta$, except near $C$. In particular the belt sphere in $\partial Z$ goes along flow lines to a sphere in $\partial Y$.

::: example ex:hndl-ball-pair (A ball and a tube change nothing)
Let $W$ be an $n$-manifold with compact boundary, $n \geq 1$. Attach a 0-handle $B$ to $W$ and then a 1-handle that joins $\partial W$ with $\partial B$. The result is diffeomorphic to $W$.

*Normal form.* Let the 1-handle be attached along $\varphi$, with $\varphi(-1, \cdot) \colon D^{n-1} \to \partial W$ and $\varphi(1, \cdot) \colon D^{n-1} \to \partial B = S^{n-1}$. The first map extends to an embedding of a larger disc, so we can choose coordinates $v \in \mathbb{R}^{n-1}$, $|v| < 5$, on an open part of $\partial W$ with $\varphi(-1, y) = \tfrac12 y$. The second map is, up to an isotopy of $S^{n-1}$ and a reflection of $B$, the map $y \mapsto (\tfrac12 y, -\sqrt{1 - |y|^2/4})$ into the south of the unit sphere, by @thm:tubn-disc. For $n = 1$ the sphere $S^0$ has two points, and a reflection is enough. By @lem:hndl-side these changes do not matter.

*The picture.* Glue an outer collar $\partial W \times [0, 5]$ to $W$ and call the result $Y$. Then $Y \cong W$. In the coordinates $(v, a)$ with $|v| < 5$ and $0 \leq a \leq 5$ let $B$ be the ball of radius $1$ around $(0, 3)$, and let the 1-handle $h$ be the vertical tube $|v| \leq \tfrac12$ from $a = 0$ up to the ball. It lies as in @eq:hndl-inside, with $W \sqcup B$ in the place of $W$. We need the field $\eta$ on the rest of $Y$. Let $m(a) \geq 0$ be smooth with $m = 0$ on $[1, 3]$ and $m > 0$ elsewhere, and let $0 \leq \chi(|v|) \leq 1$ be smooth, $1$ for $|v| \leq 2$ and $0$ for $|v| \geq 4$. Put
$$ \eta = \chi \cdot v \, \frac{\partial}{\partial v} + (\chi m + 1 - \chi) \frac{\partial}{\partial a} , $$
and $\eta = \partial/\partial a$ outside of this chart. The field points up at $a = 0$ and at $a = 5$, and out of the tube. On the unit sphere around $(0, 3)$ its product with the outer normal is $|v|^2 + m(a)(a - 3)$. For $a > 3$ this is positive. For $a \leq 3$ the points of the sphere have $a \geq 2$, so $m = 0$, and outside the tube $|v| > 0$. Let $g = \gamma(|v|) + a$ with $\gamma' > 0$ for $0 < |v| < 4$ and $\gamma$ constant for $|v| \geq 4$, and $g = \gamma(4) + a$ outside of the chart. Then $\eta g > 0$ outside the tube and the ball. So @lem:hndl-recognition gives $Y \cong (W \sqcup B) \cup h$.
:::

## Which data matter

The embedding $\varphi$ has two parts: the attaching sphere, and the way in which the disc $D^{n-\lambda}$ stands on it.

::: definition def:hndl-framing (Framing) {lean="none: Mathlib has no normal bundle of a submanifold"}
Let $S$ be a submanifold of a manifold $N$, with a trivial normal bundle $\nu_S$ of rank $k$. A trivialization $S \times \mathbb{R}^k \cong \nu_S$ is a *frame* of $\nu_S$, and a *framing* of $S$ is a homotopy class of trivializations. A **framing of an attaching sphere** is a framing of $\varphi(S^{\lambda-1} \times 0)$ in $\partial W$. The attaching map $\varphi$ defines one: at the point $\varphi(u, 0)$ the frame is the derivative of $y \mapsto \varphi(u, y)$ at $0$.
:::

::: proposition prop:hndl-isotopy (Sphere and framing decide) {lean="none: Mathlib has no isotopies between smooth embeddings"}
Let $\varphi_0, \varphi_1 \colon S^{\lambda-1} \times D^{n-\lambda} \to \partial W$ be two attaching maps.

1. If they are isotopic, then $W \cup_{\varphi_0} h \cong W \cup_{\varphi_1} h$.
2. If $\varphi_0(u, 0) = \varphi_1(u, 0)$ for all $u$ and both define the same framing, then they are isotopic.
3. Fix a framing of $S = \varphi_0(S^{\lambda-1} \times 0)$ and a trivialization in it. Then the framings of $S$ correspond to the homotopy classes of maps $S^{\lambda-1} \to \mathrm{O}(n - \lambda)$.
:::

::: proof
*Part 1* is part 4 of @lem:hndl-side.

*Part 2.* Put $k = n - \lambda$. For $k = 0$ there is nothing to prove. The maps $\varphi_i$ extend to a slightly larger open disc, and by a radial change of the fibre they give tubes $e_0, e_1 \colon S^{\lambda-1} \times \mathbb{R}^k \to \partial W$ of $S$ with $e_i(u, y) = \varphi_i(u, y)$ for small $|y|$. The normal derivatives of the $e_i$ on $S$ are the two frames. So $A_{e_1}^{-1} \circ A_{e_0}$ is $(u, y) \mapsto (u, M(u)y)$ with a smooth map $M \colon S^{\lambda-1} \to \mathrm{GL}_k(\mathbb{R})$, and the assumption gives a smooth homotopy $M_r$ in $\mathrm{GL}_k(\mathbb{R})$ from $M_0 = M$ to $M_1 = I$.

By a change of the size $\varphi_i$ is isotopic to $(u, y) \mapsto e_i(u, \varepsilon y)$ with a small $\varepsilon > 0$, for $i = 0, 1$. By @thm:tubn-uniqueness $e_0(u, \varepsilon y)$ is isotopic to $e_1(u, \varepsilon M(u) y)$. The maps $e_1(u, \varepsilon M_r(u) y)$ lead from there to $e_1(u, \varepsilon y)$.

*Part 3.* Two trivializations differ by a map $S^{\lambda-1} \to \mathrm{GL}_k(\mathbb{R})$, and homotopic trivializations by homotopic maps. The polar decomposition $M = OP$ and the path from $P$ to $I$ through positive matrices deform $\mathrm{GL}_k(\mathbb{R})$ to $\mathrm{O}(k)$.
:::

So a handle is a framed sphere in the boundary, up to isotopy. For $\lambda = 1$ and $n \geq 2$ the sphere is a pair of points, and at each point there are two frames up to homotopy. Changing both by a reflection of $D^{n-1}$ does not change the result. So there are two ways to join two given places by a 1-handle. If $W$ is oriented, exactly one of them gives a $W \cup h$ with an orientation that extends the one of $W$ (part 5 of @lem:hndl-side).

::: pitfall pit:hndl-framing (The framing is a part of the data)
A drawing of the attaching sphere does not determine the manifold. The unknotted circle in $S^3 = \partial D^4$ is the attaching sphere of infinitely many 2-handles, and by @ex:hndl-framed-unknot the results have different boundaries. A picture of a link needs a number at each component.
:::

## Framings of a knot are integers

For $\lambda = 2$ and $n = 4$ the attaching sphere is a knot $K$ in the 3-manifold $\partial W$. Let $\partial W$ be oriented, and orient $K$. We use only frames $(e_1, e_2)$ of $\nu_K$ for which $(e_1, e_2, \dot K)$ is positive, since a reflection changes the others to such frames. By part 3 the framings then correspond to the elements of $\pi_1(\mathrm{SO}(2)) = \mathbb{Z}$: one counts how often the frame turns around $K$. But which framing is the class $0$? In general there is no answer. In $S^3$ there is one.

*Linking in the sphere.* Let $K$ and $K'$ be disjoint oriented knots in $S^3$. Take away a point $q$ that lies on neither of them. An orientation preserving diffeomorphism from the rest to $\mathbb{R}^3$ defines $\operatorname{lk}(K, K')$ by @def:oint-linking-number.

This number does not depend on the choices. By @prop:oint-linking-bound it counts, with signs, the points in which $K'$ crosses a disc that is mapped to $\mathbb{R}^3$ with the boundary $K$. So an orientation preserving diffeomorphism of $\mathbb{R}^3$ does not change it. The complement of $K \cup K'$ in $S^3$ is connected (@prop:trnv-complement). So by @lem:oint-move-points a diffeomorphism of $S^3$ that is the identity near $K \cup K'$ moves $q$ to any other point of the complement.

*The integer of a framing.* The first vector $e_1$ of a frame gives a *parallel knot* $K' = \varphi(S^1 \times w_0)$ with $w_0 \in S^1$. The framing gets the number
$$ m = \operatorname{lk}(K, K') . $$ {#eq:hndl-framing-number}
If the orientation of $K$ is changed, that of $K'$ changes too, and $m$ stays the same.

::: example ex:hndl-unknot-framings (Framings of the trivial knot)
Let $S^3 = \{ (z_1, z_2) \in \mathbb{C}^2 : |z_1|^2 + |z_2|^2 = 1 \}$, with the orientation as the boundary of the ball, and $K = \{ (z, 0) \}$. For $m \in \mathbb{Z}$ and small $r > 0$ let
$$ \varphi_m(z, y) = \bigl( \sqrt{1 - r^2|y|^2} \, z , \ r y z^m \bigr) , \qquad |z| = 1 , \ y \in \mathbb{C} , |y| \leq 1 . $$ {#eq:hndl-unknot-framing}
The frame of $\varphi_m$ differs from the one of $\varphi_0$ by $m$ full turns. We show that its number @eq:hndl-framing-number is $m$.

*Around a circle.* The parallel knot $K' = \varphi_m(S^1 \times 1)$ is $z \mapsto (\sqrt{1 - r^2} \, z, r z^m)$. Let $r$ grow to $1$. The second coordinate is never $0$, so the curve does not meet $K$ on the way. It ends as $z \mapsto (0, z^m)$, which runs $m$ times around the circle $C$, $z \mapsto (0, z)$. The linking number is a degree, so $\operatorname{lk}(K, K') = m \operatorname{lk}(K, C)$.

*The sign.* The knot $K$ is the boundary of the disc $F = \{ (z_1, b) : b \geq 0 \}$, where $b = \sqrt{1 - |z_1|^2}$, with the coordinate $z_1$ and its usual orientation. The circle $C$ meets $F$ only in $(0, 1)$, with the velocity $\partial/\partial y_2$. There $(\partial/\partial x_1, \partial/\partial y_1)$ is a positive basis of $F$, and $\partial/\partial x_2$ is the outer normal of the ball. The basis $(\partial/\partial x_2, \partial/\partial x_1, \partial/\partial y_1, \partial/\partial y_2)$ of $\mathbb{C}^2$ is positive. So the crossing has the sign $+1$, and $\operatorname{lk}(K, C) = 1$ by @prop:oint-linking-bound. This is the Hopf link of @ex:oint-hopf-link, with the directions that give the number $1$.
:::

Hence for the trivial knot the framings are the integers, and the framing $0$ is the one that a disc bounded by $K$ defines. The same holds for each knot in $S^3$: with one more full turn of the frame the parallel knot $K'$ runs once more around $K$, and this changes $\operatorname{lk}(K, K')$ by $1$. @fig:hndl-framing shows three framings.

::: figure fig:hndl-framing {fig=g9-hndl-framing width=1.0}
A trivial knot $K$ with a parallel knot $K'$ and the band between them, for the framings $0$, $1$ and $2$. The band makes $0$, $1$ and $2$ full turns.
:::

::: check chk:hndl-handles
1. What are the attaching sphere and the belt sphere of a 1-handle, a 2-handle and a 3-handle in dimension $4$?
2. Why does @prop:tubn-gluing not suffice for a handle of index $1$ in dimension $2$?
3. Which angle has the boundary of $W \cup h$ at a point of the edge $C$ before the rounding, seen from inside?
4. In which step of the proof of @lem:hndl-recognition do we use that $\eta$ points out of the handle?
5. A handle of index $2$ in dimension $3$ is attached along a circle on a surface. How many framings does the circle have, and do they give different results?
:::
