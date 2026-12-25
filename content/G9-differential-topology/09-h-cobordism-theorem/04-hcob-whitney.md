---
title: The trick of Whitney
---

Two curves on a sheet of paper cross in two points, and between the points they bound a small region like the two sides of a lens. You pull one curve over this region, and both crossings are gone. @fig:hcob-disc shows the same situation for two sheets of higher dimension. The region is now a disc of dimension $2$ in a large space, and the sheets have many directions that do not lie in it. When can we still pull one sheet across the disc?

::: figure fig:hcob-disc {fig=g9-hcob-disc width=1.0}
Two sheets that meet in $p$ and $q$. In this picture $M$ is a surface and $N$ is a curve. (a) The arc $C$ in $M$ and the arc $C'$ in $N$ bound the disc $D$. The rest of the disc meets neither sheet. (b) A picture in dimension $3$ hides a problem. The disc can run through a sheet in further points. If both sheets have codimension at least $3$, a small push of the disc removes these points.
:::

## The disc

Let $P$ be a manifold without boundary, and let $M$ and $N$ be transverse submanifolds of dimensions $r$ and $s$ with $r + s = \dim P$. Both are closed subsets of $P$. They meet in isolated points.

::: definition def:hcob-whitney-disc (Whitney disc) {lean="none: Mathlib has no isotopies between smooth embeddings"}
Let $p$ and $q$ be two points of $M \cap N$. Let $C$ be an embedded arc in $M$ and $C'$ one in $N$, both from $p$ to $q$, that contain no other point of $M \cap N$. A **Whitney disc** for $p$ and $q$ is a smooth embedding $g$ of an open neighbourhood $O$ of the lens
$$ L = \{ (a, b) \in \mathbb{R}^2 : a^2 - 1 \leq b \leq 0 \} $$ {#eq:hcob-lens}
in $P$ with the following properties. It sends the lower side $b = a^2 - 1$ of $L$ to $C$ and the upper side $b = 0$ to $C'$. In $O$ let $\gamma$ be the parabola $b = a^2 - 1$ and $\gamma'$ the line $b = 0$. Then $g^{-1}(M) = \gamma$ and $g^{-1}(N) = \gamma'$, and $g$ is transverse to $M$ and to $N$ along these curves.
:::

The two corners of $L$ are $(-1, 0)$ and $(1, 0)$. They go to $p$ and $q$. *Transverse along $\gamma$* means here that $g$ is not tangent to $M$ in the direction across $\gamma$.

::: lemma lem:hcob-disc-exists (When there is a Whitney disc) {lean="none: Mathlib has no transversality of maps to a submanifold"}
Let $r \geq 2$, $s \geq 3$, and let $p$, $q$, $C$ and $C'$ be as in @def:hcob-whitney-disc. Suppose that one of the following conditions holds.

1. $r \geq 3$, and the loop that runs along $C$ and back along $C'$ is contractible in $P$.
2. $P \setminus N$ is simply connected.

Then there is a Whitney disc for $p$ and $q$ with the sides $C$ and $C'$.
:::

::: proof
*Plan.* We build a narrow band along the two arcs. Its inner edge is a loop outside of both sheets. The hypothesis fills this loop with a disc, and general position makes the disc embedded.

*The corners.* Near $p$ the manifolds $M$ and $N$ are the zero sets of smooth maps to $\mathbb{R}^s$ and $\mathbb{R}^r$, and together these maps form a chart, since $M \pitchfork N$. So there are coordinates $(x, y) \in \mathbb{R}^r \times \mathbb{R}^s$ with $M = \{ y = 0 \}$ and $N = \{ x = 0 \}$. After a change of the coordinates $x$ and of the coordinates $y$ the arc $C$ is the half-line of the first axis of $\mathbb{R}^r$, and $C'$ is that of the first axis of $\mathbb{R}^s$. The plane of these two axes, with the coordinates $x_1$ and $y_1$, contains the band near $p$. The same works at $q$. In both corners we fix the map $(a, b) \mapsto (x_1, y_1) = (-b, \, b - a^2 + 1)$, with all other coordinates $0$. Its determinant is $-2a$, so it is a local diffeomorphism to the plane at $(-1, 0)$ and at $(1, 0)$. It maps $\gamma$ to the line $y_1 = 0$, $\gamma'$ to the line $x_1 = 0$, and $L$ into the quadrant $x_1, y_1 \geq 0$. We parametrize $C$ by $\gamma$ and $C'$ by $\gamma'$ such that this is right near the corners.

*The band.* Along $C$ we choose a smooth vector field $X$ that is nowhere tangent to $M$. Near the ends it is the image of $\partial/\partial b$ under the corner map, with the $y_1$-component $1$. Such a field exists, since the normal bundle of $M$ over the arc is trivial and $\mathbb{R}^s \setminus 0$ is connected for $s \geq 2$. In the same way we choose a field along $C'$ that is not tangent to $N$. This needs $r \geq 2$. A smooth map $g_0$ from a neighbourhood of $\partial L$ to $P$ has the given values on $\gamma$ and $\gamma'$, the given derivatives across these curves, and is the corner map near the two corners. To get it, put maps on small pieces together with a partition of unity and the retraction of @lem:trnv-retraction. On $\partial L$ the map $g_0$ is injective and its derivative is injective, so it is an embedding near $\partial L$. At a point of $\gamma$ one of the functions that define $M$ has, after composition with $g_0$, a derivative across $\gamma$ that is not $0$. Its zero set near this point is a curve. It contains $\gamma$ and the set $g_0^{-1}(M)$, so $g_0^{-1}(M) = \gamma$ there. The points of $C'$ away from $p$ and $q$ have a distance from $M$. So $g_0^{-1}(M) = \gamma$ on a small neighbourhood $O_1$ of $\partial L$, and $g_0^{-1}(N) = \gamma'$ there.

*The disc.* Let $L_1 \subset \operatorname{int} L$ be a slightly smaller smooth disc with $L \setminus \operatorname{int} L_1 \subset O_1$, and let $L_0 \subset \operatorname{int} L_1$ be still a little smaller, also with $L \setminus \operatorname{int} L_0 \subset O_1$. The loop $g_0(\partial L_0)$ is homotopic in $P$ to the loop $C \cup C'$, and it does not meet $M \cup N$. Under condition 1 it is contractible in $P$, and under condition 2 in $P \setminus N$. So there is a continuous map $f$ on $O_1 \cup L_1$ that equals $g_0$ outside of $L_0$, in the second case with $f(L_1) \cap N = \emptyset$. Let $L_2$ be a smooth disc in $O_1 \cup L_1$ that contains $L$ in its interior. We apply @prop:trnv-discs to $f$ on $L_2$, in dimension $r + s \geq 5$. Its proof changes the map only where a certain cutoff function is not $0$. This function may be $0$ on any compact set on which $f$ is a smooth injective immersion and that contains a neighbourhood of the boundary. We let it be $0$ on $L_2 \setminus \operatorname{int} L_1$. So we get an embedding $g$ that is $g_0$ on $L_2 \setminus L_1$. On the changed part it misses given submanifolds of codimension at least $3$. Under condition 1 we take $M$ and $N$, with the codimensions $s$ and $r$. Under condition 2 we take $M$ only. There $N$ may have the codimension $2$, but $g$ stays as near to $f$ as we want, so $g(L_1)$ does not meet $N$. Hence $g^{-1}(M) = \gamma$ and $g^{-1}(N) = \gamma'$.
:::

## The signs

The disc by itself is not enough. We must also know in which directions the two sheets leave it. This is the hard part, and here the signs come in. Let $E = g^* TP / TO$ be the normal bundle of $g$ on $O$, of rank $r + s - 2$. Along $\gamma$ the tangent space of $M$ has the image $\xi$ in $E$, of rank $r - 1$. Along $\gamma'$ the tangent space of $N$ has the image $\zeta$ in $E$, of rank $s - 1$. In the corners $E = \xi \oplus \zeta$.

::: lemma lem:hcob-bundle (Bundles over a star-shaped set) {lean="none: Mathlib has no statement that a vector bundle over a contractible base is trivial"}
Let $L \subset \mathbb{R}^i$ be compact and star-shaped about $\mathbf{0}$, and let $E$ be a smooth vector subbundle of $O \times \mathbb{R}^K$ on an open set $O \supset L$. Then $E$ has a smooth frame on a neighbourhood of $L$.
:::

::: proof
Let $\pi_o$ be the orthogonal projection of $\mathbb{R}^K$ onto the fibre $E_o$. It depends smoothly on $o$. Since $L$ is compact, there is an $m$ with $\| \pi_{o'} - \pi_{o''} \| < 1$ for all $o$ near $L$ and all $l < m$, where $o' = \frac{l}{m} o$ and $o'' = \frac{l+1}{m} o$. If $\mathbf{e} \in E_{o'}$ and $\pi_{o''}\mathbf{e} = \mathbf{0}$, then $|\mathbf{e}| = |(\pi_{o'} - \pi_{o''}) \mathbf{e}| < |\mathbf{e}|$ unless $\mathbf{e} = \mathbf{0}$. So $\pi_{o''} \colon E_{o'} \to E_{o''}$ is an isomorphism. The composition $\pi_o \circ \pi_{(m-1)o/m} \circ \dots \circ \pi_{o/m}$ maps a basis of $E_{\mathbf{0}}$ to a basis of $E_o$, smoothly in $o$.
:::

The bundles below are subbundles of a trivial bundle: embed $P$ in $\mathbb{R}^K$, and take orthogonal complements in place of quotients. The lens is star-shaped about $(0, -\frac12)$, since it is convex.

::: lemma lem:hcob-frame (The frame on the disc) {lean="none: Mathlib has no normal bundle of a submanifold"}
Let $g$ be a Whitney disc with $r \geq 2$ and $s \geq 3$. Let $M$, $N$ and $P$ be oriented, and let the intersection numbers at $p$ and $q$ be opposite. Then, after $O$ is made smaller, $E$ has a smooth frame $(\mathbf{v}_1, \dots, \mathbf{v}_{r-1}, \mathbf{w}_1, \dots, \mathbf{w}_{s-1})$ such that

- $\mathbf{v}_1, \dots, \mathbf{v}_{r-1}$ span $\xi$ along $\gamma$, and
- $\mathbf{w}_1, \dots, \mathbf{w}_{s-1}$ span $\zeta$ along $\gamma'$.
:::

::: proof
*Plan.* We define the $\mathbf{v}_i$ on the two sides of the lens. The signs decide whether the two definitions fit in the corner $q$. Then we extend the $\mathbf{v}_i$ to the lens, where only the dimension matters. The $\mathbf{w}_j$ come last and cause no trouble.

*Along the sides.* Choose a frame $\mathbf{v}$ of $\xi$ along $\gamma$ and a frame $\mathbf{w}$ of $\zeta$ along $\gamma'$, constant in the corner charts. Along $\gamma'$ we also need a complement $\xi'$ of $\zeta$ in $E$ that is equal to $\xi$ near the corners. It exists: the projections of $E$ onto $\zeta$ form a convex set at each point, so projections near the corners extend with a partition of unity, and $\xi'$ is the kernel. Continue the frame $\mathbf{v}$ from $p$ along $\gamma'$ as a frame $\mathbf{v}'$ of $\xi'$. At $q$ there are now two frames of $\xi$, namely $\mathbf{v}$ from $\gamma$ and $\mathbf{v}'$ from $\gamma'$.

*The signs.* Let $\dot{C}$ and $\dot{C}'$ be the velocities of the arcs from $p$ to $q$. The bases $(\dot{C}, \mathbf{v})$ of $TM$ along $C$ and $(\dot{C}', \mathbf{w})$ of $TN$ along $C'$ have constant orientations. So with a constant sign $\varepsilon$
$$ I_p = \varepsilon \cdot \operatorname{or}( \dot{C}, \mathbf{v}, \dot{C}', \mathbf{w} )_p , \qquad I_q = \varepsilon \cdot \operatorname{or}( \dot{C}, \mathbf{v}, \dot{C}', \mathbf{w} )_q , $$ {#eq:hcob-corner-signs}
where $\operatorname{or}$ is the sign of a basis of $TP$. We move $\dot{C}'$ to the second place, which gives the same factor in both corners. The orientation of the plane and that of $P$ give one on $E$. In the plane $(\dot{C}, \dot{C}')$ is a positive basis at $(-1, 0)$, with $\dot{C} = (1, -2)$ and $\dot{C}' = (1, 0)$. At $(1, 0)$ it is negative, with $\dot{C} = (1, 2)$ and $\dot{C}' = (1, 0)$. So
$$ I_p = - I_q \quad \Longleftrightarrow \quad \operatorname{or}(\mathbf{v}, \mathbf{w})_p = \operatorname{or}(\mathbf{v}, \mathbf{w})_q . $$ {#eq:hcob-sign-frame}
The frame $(\mathbf{v}', \mathbf{w})$ of $E$ is defined on all of $\gamma'$, so it has the same orientation at both ends. At $p$ it is $(\mathbf{v}, \mathbf{w})$. Hence for opposite signs $\mathbf{v}$ and $\mathbf{v}'$ have the same orientation in $\xi$ at $q$. The group of the $(r-1) \times (r-1)$ matrices with positive determinant is path connected (@lem:tubn-gl). So we can change $\mathbf{v}'$ near $q$ until it is equal to $\mathbf{v}$ there. Now $\mathbf{v}$ is defined on $\partial L$. It extends smoothly to a neighbourhood of $\partial L$, since it is constant in the corner charts.

*The extension of $\mathbf{v}$.* By @lem:hcob-bundle $E$ is trivial over the lens. In a trivialization, $\mathbf{v}$ is a loop of $r - 1$ linearly independent vectors in $\mathbb{R}^m$, $m = r + s - 2$. We claim that a loop of $i$ independent vectors in $\mathbb{R}^m$ extends to the disc $L$ if $m - i \geq 2$. Here $m - (r - 1) = s - 1 \geq 2$. The proof is by induction on $i$. The first vector is a loop in $\mathbb{R}^m \setminus 0$. Since $m \geq 3$, this space is simply connected (@prop:fgrp-sphere), so $\mathbf{v}_1$ extends to $L$ without a zero. The orthogonal complement of $\mathbf{v}_1$ is a trivial bundle of rank $m - 1$ over $L$. On $\partial L$ the projections of $\mathbf{v}_2, \dots, \mathbf{v}_i$ to it are independent, and by induction they extend with $m - 1 - (i - 1) \geq 2$. On $\partial L$ the difference between $\mathbf{v}_j$ and its projection is a function times $\mathbf{v}_1$, and we extend this function to $L$ in any way. Together this extends $\mathbf{v}_1, \dots, \mathbf{v}_i$. We do this for a slightly smaller disc, so that near $\partial L$ the extension is the smooth $\mathbf{v}$ that we have. Then an approximation that changes nothing near $\partial L$ makes it smooth everywhere (@thm:trnv-whitney-approximation).

*The frame $\mathbf{w}$.* Along $\gamma'$ the space $\zeta$ is a complement of the span of $\mathbf{v}$. As before, projections onto the span of $\mathbf{v}$ form a convex set at each point. So there is a complement $\zeta^+$ of this span on all of $L$, and on a smaller $O$, that is equal to $\zeta$ along $\gamma'$. It is a trivial bundle, and we take a frame of it.
:::

If the signs are equal, the two frames at $q$ have opposite orientations, and no choice of the disc repairs this. This must be so, since the sum of the signs does not change under an isotopy.

## The isotopy

::: theorem thm:hcob-whitney-trick (Whitney trick) {lean="none: Mathlib has no isotopies between smooth embeddings"}
Let $P$ be an oriented manifold without boundary, and let $M$ and $N$ be transverse oriented submanifolds of dimensions $r \geq 2$ and $s \geq 3$, closed as subsets, with $r + s = \dim P$. Let $p$ and $q$ be points of $M \cap N$ with opposite intersection numbers. Let $C \subset M$ and $C' \subset N$ be embedded arcs from $p$ to $q$ that contain no other point of $M \cap N$. Suppose that

1. $r \geq 3$ and the loop $C \cup C'$ is contractible in $P$, or
2. $P \setminus N$ is simply connected.

Then there is an ambient isotopy $\Phi$ of $P$ with compact support such that $\Phi_1(M)$ is transverse to $N$ and
$$ \Phi_1(M) \cap N = (M \cap N) \setminus \{ p, q \} . $$ {#eq:hcob-whitney}
It is constant near the other points of $M \cap N$.
:::

To move $M$ with this isotopy is the **Whitney trick**.

::: proof
*Plan.* We fit coordinates to the disc in which both sheets are straight. There the isotopy is the motion of a curve in the plane, damped in the other directions.

*Coordinates around the disc.* Take a Whitney disc $g \colon O \to P$ from @lem:hcob-disc-exists and the frame of @lem:hcob-frame. We want a smooth embedding $\Phi^{\circ}$ of $O \times \{ |x| < \theta \} \times \{ |y| < \theta \}$ into $P$, with $x \in \mathbb{R}^{r-1}$ and $y \in \mathbb{R}^{s-1}$. It shall satisfy $\Phi^\circ(o, 0, 0) = g(o)$ and
$$ (\Phi^\circ)^{-1}(M) = \{ (o, x, 0) : o \in \gamma \} , \qquad (\Phi^\circ)^{-1}(N) = \{ (o, 0, y) : o \in \gamma' \} . $$ {#eq:hcob-straight-sheets}
Let $P \subseteq \mathbb{R}^K$, and let $\rho$, $\rho_M$ and $\rho_N$ be smooth retractions onto $P$, $M$ and $N$ (@lem:trnv-retraction). Lift the frame to vectors in $TP$ along $g$, with $\mathbf{v}_i \in TM$ along $\gamma$ and $\mathbf{w}_j \in TN$ along $\gamma'$. For $o \in \gamma$ let
$$ \mathbf{c}(o, x) = \rho_M\Bigl( g(o) + \sum x_i \mathbf{v}_i \Bigr) - \Bigl( g(o) + \sum x_i \mathbf{v}_i \Bigr) . $$ {#eq:hcob-correction}
This is $\mathbf{0}$ for $x = 0$, and its derivative there is $0$, since the $\mathbf{v}_i$ are tangent to $M$. Extend $\mathbf{c}$ smoothly to all $o \in O$, constant on short segments across $\gamma$, with a cutoff. In the same way $\rho_N$ gives a correction $\mathbf{c}'(o, y)$, starting with $o \in \gamma'$. Put
$$ \Phi^\circ(o, x, y) = \rho\Bigl( g(o) + \sum x_i \mathbf{v}_i(o) + \sum y_j \mathbf{w}_j(o) + \mathbf{c}(o, x) + \mathbf{c}'(o, y) \Bigr) . $$ {#eq:hcob-tube-map}
For $o \in \gamma$ and $y = 0$ the point in the bracket lies in $M$, since $\mathbf{c}'(o, 0) = \mathbf{0}$. For $o \in \gamma'$ and $x = 0$ it lies in $N$. At $(o, 0, 0)$ the derivative of $\Phi^\circ$ is an isomorphism. So after $O$ is made smaller and for small $\theta$ the map is an embedding. The set $(\Phi^\circ)^{-1}(M)$ has the dimension $r$ and contains the set $\{ (o, x, 0) : o \in \gamma \}$ of the same dimension. So near $\gamma$ the two are equal. Away from $\gamma$ the disc has a distance from $M$. So the first equation of @eq:hcob-straight-sheets holds for a small $\theta$ and a smaller $O$, and the second one follows in the same way.

*The motion in the plane.* Let $\kappa$ be a smooth function with compact support in $O$, with $\kappa \geq 0$ and $\kappa > 0$ on $L$. Let $G_t$ be the flow of the field $\kappa \, \partial/\partial b$, see @fig:hcob-model. It moves each point of $\gamma$ upward or not at all. A point with $|a| \leq 1$ starts in $L$. Since $\kappa$ has a positive minimum on $L$, the point crosses the line $b = 0$ before a time $T$ that is the same for all these points. A point of $\gamma$ with $|a| > 1$ has $b > 0$ from the start. So $G_T(\gamma) \cap \gamma' = \emptyset$.

*The motion in $P$.* Let $\chi \colon [0, \infty) \to [0, 1]$ be smooth with $\chi(0) = 1$ and $\chi(a) = 0$ for $a \geq \theta^2/2$. Define
$$ \Phi_t\bigl( \Phi^\circ(o, x, y) \bigr) = \Phi^\circ\bigl( G_{t T \chi(|x|^2 + |y|^2)}(o) , x, y \bigr) , $$ {#eq:hcob-whitney-isotopy}
and let $\Phi_t$ be the identity outside of the image of $\Phi^\circ$. This is an ambient isotopy with compact support. Outside of the image neither $M$ nor $N$ changes. Inside, the points of $\Phi_1(M)$ are the points $\Phi^\circ(G_{T\chi(|x|^2)}(o), x, 0)$ with $o \in \gamma$. Such a point lies in $N$ only if $x = 0$ and $G_T(o) \in \gamma'$, and this does not occur. Before the motion the image of $\Phi^\circ$ contains from $M \cap N$ the points with $x = 0$, $y = 0$ and $o \in \gamma \cap \gamma'$, that is, $p$ and $q$. So @eq:hcob-whitney holds. The image is a small neighbourhood of $D$, so the other points of $M \cap N$ have neighbourhoods that do not move.
:::

::: figure fig:hcob-model {fig=g9-hcob-model width=1.0}
The model in the plane of the disc. (a) The curves $\gamma$ and $\gamma'$ with the lens $L$ between them, and the field $\kappa \, \partial/\partial b$, which is $0$ outside of the dashed curve. (b) The flow has carried $\gamma$ over the line $\gamma'$. In a parallel plane with $x \neq 0$ the curve of $M$ may still cross the line $b = 0$. But there $N$ has no points.
:::

## Counting points

::: corollary cor:hcob-whitney-count (As few points as possible) {lean="none: Mathlib has no intersection numbers of submanifolds"}
In the situation of @thm:hcob-whitney-trick let $M$ and $N$ be compact and connected. Suppose that $P$ is simply connected and $r \geq 3$, or that $P \setminus N$ is simply connected. Then an ambient isotopy of $P$ with compact support moves $M$ to a submanifold that is transverse to $N$ and meets it in exactly $|I(M, N)|$ points.
:::

::: proof
If there are more points than $|I(M, N)|$, then two of them have opposite signs. Since $r, s \geq 2$, the manifolds $M$ and $N$ stay connected when we take away the other points of the finite set $M \cap N$. So there are arcs $C$ and $C'$ as in the theorem, which we choose smooth and embedded. The theorem removes the two points. The conditions do not change, since $N$ stays where it is. After finitely many steps all points have the same sign.
:::

::: example ex:hcob-s2-s3 (Three points in a product of spheres)
Let $P = S^2 \times S^3$, a manifold of dimension $5$. Write a point of $S^2$ with the longitude $\vartheta$ and the angle $\tau \in [0, \pi]$ from the north pole. For $a \geq 0$ let
$$ f_a(\vartheta, \tau) = (\vartheta, m_a(\tau)) , \qquad m_a(\tau) = \tau + a \sin 2\tau , $$ {#eq:hcob-latitude}
a smooth map $S^2 \to S^2$ for $a \leq 1$. Let $x_0$ be the point with $\vartheta = 0$ and $\tau = \frac{\pi}{2}$, and let $N = \{ x_0 \} \times S^3$. The sphere
$$ M_a = \{ (f_a(x), x) : x \in S^2 \} \subset S^2 \times S^3 , $$
where $S^2$ is the equator of $S^3$ in the second factor, is embedded for each $a$, since the second coordinate is injective.

*The points.* A point of $M_a \cap N$ belongs to $\vartheta = 0$ and $m_a(\tau) = \frac{\pi}{2}$. For $a = 1$ this equation has the solutions $\tau = \frac{\pi}{2}$ and $\tau = \frac{\pi}{2} \pm u$ with $\sin 2u = u$, $u \approx 0.948$. The derivative $m_1'(\tau) = 1 + 2\cos 2\tau$ is $-1$ at the middle point and positive at the other two. So the signs are $+$, $-$, $+$, for suitable orientations.

*The disc.* Let $C$ be the part of $M_1$ with $\vartheta = 0$ and $\frac{\pi}{2} \leq \tau \leq \frac{\pi}{2} + u$. It joins the point with the sign $-$ to one with the sign $+$. Let $C' \subset N$ be the arc with the same second coordinates. The points $((0, b), (0, \tau))$ with $\frac{\pi}{2} \leq \tau \leq \frac{\pi}{2} + u$ and $m_1(\tau) \leq b \leq \frac{\pi}{2}$ form a disc $D$ between $C$ and $C'$. The second coordinate shows that $D$ meets $M_1$ only in $C$, and the first one that it meets $N$ only in $C'$. So $D$ is a Whitney disc. The complement of $N$ is $\mathbb{R}^2 \times S^3$ up to diffeomorphism, and it is simply connected. This is condition 2 of @thm:hcob-whitney-trick with $r = 2$ and $s = 3$.

*The isotopy.* Here we also see an isotopy at once: let $a$ go from $1$ to $0$. For $a < \frac12$ the function $m_a$ is increasing, and $M_a$ meets $N$ in one point. At $a = \frac12$ the three points come together.
:::

## Where the trick stops

In dimension $r + s = 4$ with $r = s = 2$ three steps fail. A disc in a manifold of dimension $4$ has double points in general, and a small motion does not remove them. The disc also meets the surfaces $M$ and $N$ in further points. The frame $\mathbf{v}$ is a loop of single vectors in $\mathbb{R}^2$, and it extends to the disc only if it has the winding number $0$. In dimension $5$ or more there is room for all three.

::: pitfall pit:hcob-isotopy-of-one (Which sheet moves?)
The isotopy moves $M$ and keeps $N$. If there are other submanifolds that $M$ must not cross, the theorem says nothing about them. In the next section the attaching sphere of one handle moves over the belt sphere, and it can run into other attaching spheres. The remedy is to move all of them with the same ambient isotopy.
:::

::: check chk:hcob-whitney
1. In which step of the proof of @lem:hcob-disc-exists is the dimension $5$ used, and in which one the codimension $3$ of $M$?
2. Let $r = 2$ and $s = 3$. What are the ranks of $\xi$ and $\zeta$? How many vectors must be extended to the disc?
3. In @fig:hcob-model (b) a curve of a parallel plane still crosses the line. Why is this no intersection of $\Phi_1(M)$ with $N$?
4. Why does the theorem need opposite signs, although the disc exists without this condition?
:::
