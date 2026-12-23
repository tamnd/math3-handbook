---
title: Framed manifolds
---

In Chapter 4 a map $M \to S^n$ on an oriented $n$-manifold became a finite set of points with signs. The sign says how the map turns a small ball around the point. For a map to a sphere of smaller dimension the preimage of a point is a submanifold, and the sign becomes a frame. In this section $M$ is a closed manifold of dimension $m$, and $k \geq 1$.

## Frames and maps to a sphere

::: definition def:cobd-framed (Framed submanifold and framed cobordism) {lean="none: Mathlib has no normal bundle of a submanifold"}
A **framed submanifold** of codimension $k$ of $M$ is a pair $(S, v)$. Here $S \subseteq M$ is a closed submanifold of dimension $m - k$, possibly empty, and $v = (v_1, \dots, v_k)$ are smooth fields of vectors $v_i(x) \in T_xM$ along $S$ whose classes form a basis of $T_xM / T_xS$ at each $x \in S$.

A **framed cobordism** from $(S_0, v)$ to $(S_1, v')$ is a pair $(W, w)$. Here $W \subseteq [0, 1] \times M$ is a compact submanifold of codimension $k$ and $w = (w_1, \dots, w_k)$ is a frame as above, now for $T([0, 1] \times M)/TW$. For some $\varepsilon > 0$ the pair is $([0, \varepsilon] \times S_0, v)$ for $t \leq \varepsilon$ and $([1 - \varepsilon, 1] \times S_1, v')$ for $t \geq 1 - \varepsilon$. The boundary of $W$ is $W \cap (\{0, 1\} \times M)$.
:::

If $S$ has a framed cobordism to $S'$ and $S'$ has one to $S''$, put them on top of each other and make the interval shorter. The products at the ends fit. The reflection $t \mapsto 1 - t$ gives a cobordism from $S'$ to $S$. So framed cobordism is an equivalence relation. Only the classes of the $v_i(x)$ modulo $T_xS$ matter. To see it, let $u_i(x) \in T_xS$. From $v$ to $v + u$ there is the framed cobordism $[0, 1] \times S$ with the frame $v + \eta(t) u$, where $\eta$ is smooth, $0$ near $0$ and $1$ near $1$. A homotopy of frames is a framed cobordism in the same way, after we have made it smooth and constant near its ends.

*From maps to frames.* We use the sphere $S^k \subset \mathbb{R}^{k+1}$ with the point $p = (1, 0, \dots, 0)$. The basis $b = (\mathbf{e}_2, \dots, \mathbf{e}_{k+1})$ of $T_pS^k$ is positive, since the outward vector $\mathbf{e}_1$ comes first. Let $f \colon M \to S^k$ be smooth, let $y$ be a regular value, and let $b'$ be a positive basis of $T_yS^k$. Then $S = f^{-1}(y)$ gets the frame $v$ with $df(v_i) = b_i'$. If $M$ is oriented, then $S$ has the preimage orientation of Chapter 4: a positive basis of $T_xM$ is $v_1, \dots, v_k$ first and then a positive basis of $T_xS$. A framed submanifold of an oriented manifold is oriented by this rule.

*From frames to maps.* Let $s \colon [0, \infty) \to [0, 1]$ be smooth with $s(r) = r$ near $0$, $s' > 0$ on $[0, 1)$ and $s = 1$ on $[1, \infty)$. The map
$$ c \colon \mathbb{R}^k \to S^k , \qquad c(\mathbf{x}) = \Bigl( \cos(\pi s(|\mathbf{x}|)) , \ \sin(\pi s(|\mathbf{x}|)) \, \frac{\mathbf{x}}{|\mathbf{x}|} \Bigr) $$ {#eq:cobd-collapse}
is like the one of @eq:oint-collapse, now with its centre at $p$. It maps the open unit ball diffeomorphically onto $S^k \setminus \{-p\}$, and it sends all other points to $-p$. Also $c(\mathbf{0}) = p$, and $dc_{\mathbf{0}}$ maps the standard basis to $\pi b$. Now let $(S, v)$ be a framed submanifold. By @thm:tubn-tubular and the frame there is a diffeomorphism $e$ from $S \times \mathbb{R}^k$ onto a neighbourhood of $S$ with $e(x, \mathbf{0}) = x$ and $\partial e / \partial u_i = v_i$ modulo $TS$ at $(x, \mathbf{0})$. Let
$$ f_{S, v}(e(x, \mathbf{u})) = c(\mathbf{u}) , \qquad f_{S, v} = -p \ \text{ outside the tube} . $$ {#eq:cobd-collapse-map}
This map is smooth, since the set $e(S \times \{ |\mathbf{u}| \leq 1 \})$ is compact. It collapses the complement of a tube to one point. We have $f_{S,v}^{-1}(p) = S$, and the frame is $v$ up to the factor $\pi$. @fig:cobd-framed shows the case of points in a surface.

::: figure fig:cobd-framed {fig=g9-cobd-framed width=0.95}
Three framed points in a surface and the map $f$ to $S^2$. Each disc covers the sphere once, with its centre on $p$ and its boundary on $-p$. The shaded rest goes to $-p$. The frames at $x_1$ and $x_2$ are positive, the frame at $x_3$ is negative, and the degree is $1$.
:::

::: theorem thm:cobd-pontryagin (Pontryagin's theorem) {lean="none: Mathlib has no regular values of maps between manifolds and no framed submanifolds"}
Let $M$ be a closed manifold and $k \geq 1$. For a continuous map $M \to S^k$ choose a smooth map $f$ in its homotopy class, a regular value $y$ of $f$ and a positive basis of $T_yS^k$. The class of $f^{-1}(y)$ with its frame does not depend on the choices, and this gives a bijection between

- the homotopy classes of maps $M \to S^k$, and
- the framed cobordism classes of framed submanifolds of codimension $k$ of $M$.
:::

The manifold $M$ needs no orientation. The heart of the proof is the next lemma. It says that a map is determined, up to homotopy, by what it does to first order at one fibre.

::: lemma lem:cobd-same-frame (One framed fibre determines the map) {lean="none: Mathlib has no regular values of maps between manifolds"}
Let $f, g \colon M \to S^k$ be smooth with the regular value $p$ and the same fibre $S = f^{-1}(p) = g^{-1}(p)$. If $df_x = dg_x$ for all $x \in S$, then $f$ and $g$ are homotopic.
:::

::: proof
*Near $S$.* Let $\zeta \colon S^k \setminus \{-p\} \to \mathbb{R}^k$ be the stereographic projection from $-p$, so that $\zeta(p) = \mathbf{0}$. Choose a tube $e \colon S \times \mathbb{R}^k \to M$ for the frame that $f$ and $\zeta$ define, so that the derivative of $\mathbf{u} \mapsto \zeta(f(e(x, \mathbf{u})))$ at $\mathbf{0}$ is the identity. If the number $\varepsilon > 0$ is small, $f(e(x, \mathbf{u})) \neq -p$ for $|\mathbf{u}| \leq \varepsilon$, since $S$ is compact. For these $\mathbf{u}$ and $0 < t \leq 1$ let
$$ F_t(x, \mathbf{u}) = \tfrac{1}{t} \, \zeta\bigl( f(e(x, t\mathbf{u})) \bigr) , \qquad F_0(x, \mathbf{u}) = \mathbf{u} . $$ {#eq:cobd-blow-up}
The map $F$ is smooth in $(t, x, \mathbf{u})$, since $\zeta(f(e(x, \mathbf{u}))) = A(x, \mathbf{u}) \mathbf{u}$ with a smooth matrix $A$ and $A(x, \mathbf{0}) = I$. For $\mathbf{u} \neq \mathbf{0}$ and all $t$ it is not $\mathbf{0}$, since $f^{-1}(p) = S$. Let $\eta \colon [0, \varepsilon] \to [0, 1]$ be continuous, $0$ on $[0, \varepsilon/2]$ and $1$ at $\varepsilon$. Change $f$ in the tube $|\mathbf{u}| \leq \varepsilon$ to $\zeta^{-1}(F_{\eta(|\mathbf{u}|)}(x, \mathbf{u}))$. The maps with $(1 - s) + s\eta$ in the place of $\eta$, $0 \leq s \leq 1$, are a homotopy from $f$ to the new map $f'$. It is constant outside the tube, and $f'^{-1}(p) = S$. For $|\mathbf{u}| \leq \varepsilon/2$ we have $f'(e(x, \mathbf{u})) = \zeta^{-1}(\mathbf{u})$. Do the same with $g$, with the same tube and a common $\varepsilon$. This is possible since $dg = df$ on $S$. Now $f' = g'$ on the tube of radius $\varepsilon/2$.

*Away from $S$.* On the rest $M_0$ of $M$ both maps miss $p$. The set $S^k \setminus \{p\}$ is diffeomorphic to $\mathbb{R}^k$. In $\mathbb{R}^k$ the segments between the values of $f'$ and $g'$ give a homotopy, and it is constant on $\partial M_0$, where the maps agree. So $f' \simeq g'$.
:::

::: proof (Proof of the theorem)
*Step 1. The class is well defined.* Let $f$ and $g$ be smooth and homotopic, both with the regular value $y$, and take the same basis at $y$. By @cor:trnv-smooth-homotopy there is a smooth homotopy $F \colon [0, 1] \times M \to S^k$, and we may take it constant in $t$ near $t = 0$ and near $t = 1$. There $F$ is transverse to $y$. By @thm:trnv-extension we change $F$ away from the ends so that $F$ and $\partial F$ are transverse to $y$ everywhere. By @thm:trnv-preimage-boundary $W = F^{-1}(y)$ is a compact submanifold with $\partial W = W \cap (\{0,1\} \times M)$. With the frame that $F$ maps to the basis it is a framed cobordism.

Two positive bases at $y$ are connected by a path of bases. Along $[0, 1] \times f^{-1}(y)$ this path gives a homotopy of frames. Finally let $y'$ be another regular value. There is a smooth path $R_t$ in $SO(k+1)$ from the identity to a rotation with $R_1(y) = y'$. The maps $f$ and $R_1 \circ f$ are homotopic, and $(R_1 \circ f)^{-1}(y') = f^{-1}(y)$, with the same frame for the basis $dR_1(b')$. So $f$ gives at $y'$ the class that $R_1 \circ f$ gives there, and this is the one of $f$ at $y$.

*Step 2. Onto.* The class of $(S, v)$ comes from the map $f_{S,v}$.

*Step 3. One to one.* Let $f$ and $g$ be smooth maps whose framed fibres are cobordant. By a rotation as in Step 1 we may take both fibres at $p$ with the basis $b$. Call them $(S_0, v)$ and $(S_1, v')$, and let $(W, w)$ be a framed cobordism. Add the products $(-\infty, 0] \times S_0$ and $[1, \infty) \times S_1$ to $W$. The result $W^+$ is a framed submanifold of $\mathbb{R} \times M$ without boundary. It is not compact, but it is a closed subset. We see $\mathbb{R} \times M$ in some $\mathbb{R} \times \mathbb{R}^K$. Let $e_0 \colon \nu_{W^+} \to \mathbb{R} \times M$ be a tube with the two properties of @thm:tubn-tubular, let $\bar{w}_i(x)$ be the part of $w_i(x)$ normal to $W^+$, and let
$$ e \colon W^+ \times \mathbb{R}^k \to \mathbb{R} \times M , \qquad e(x, \mathbf{u}) = e_0 \Bigl( x , \ \pi \sum_{i=1}^{k} u_i \bar{w}_i(x) \Bigr) . $$
Outside a compact set $W^+$ is a product, and there the fields $\bar{w}_i$ do not depend on $t$. So their lengths are bounded, and $e$ maps $\{ |\mathbf{u}| \leq 1 \}$ onto a closed subset of a closed tube. By property 2 this image is closed in $\mathbb{R} \times M$. Hence @eq:cobd-collapse-map gives a smooth map $G \colon \mathbb{R} \times M \to S^k$ with $G^{-1}(p) = W^+$. By property 1 the derivative of $e$ with respect to $u_i$ at $(x, \mathbf{0})$ is $\pi \bar{w}_i(x)$, and $dc_{\mathbf{0}}$ maps the standard basis to $\pi b$. So $dG(w_i) = dG(\bar{w}_i) = b_i$.

The restrictions $G_0$ and $G_1$ to $\{0\} \times M$ and $\{1\} \times M$ are homotopic. The vectors $w_i = v_i$ at $t = 0$ are tangent to $\{0\} \times M$. So $G_0$ has the regular value $p$ with the framed fibre $(S_0, v)$, the same as $f$. Since $df$ and $dG_0$ are $0$ on $TS_0$, they are equal at the points of $S_0$. By @lem:cobd-same-frame $f \simeq G_0$, and in the same way $g \simeq G_1$. So $f \simeq g$.
:::

For $k > m$ both sets have one element. For $k = m$ the framed submanifolds are finite sets of points with a sign, if $M$ is connected and oriented. By @thm:oint-hopf-degree the class is the sum of the signs, that is, the degree. If $M$ is connected and has no orientation, a point can travel along a loop that turns its frame around. Then only the number of points modulo $2$ is left. @exr:cobd-points proves both from the theorem of this section, for $m \geq 2$.

::: pitfall pit:cobd-frame (The frame is a part of the data)
The empty set and a circle in $S^3$ can be framed cobordant or not. This depends on the frame of the circle, and a picture of the circle does not show it. Also, a compact $W$ with $\partial W = S$ is not enough for $[S, v] = 0$. The manifold $W$ must lie in $[0, 1] \times M$, and the frame must extend over it.
:::

## The Hopf invariant is a linking number

Let $n \geq 2$ and let $f \colon S^{2n-1} \to S^n$. The fibres of two regular values are disjoint framed submanifolds of dimension $n - 1$ in a sphere of dimension $2(n-1) + 1$. This is the dimension in which two manifolds are linked. G5 has another number for $f$: in the space $C_f = S^n \cup_f D^{2n}$ the generator $a \in H^n(C_f)$ has the square $a \smile a = H(f) \, b$ (@def:cup-hopf-invariant). The two numbers are equal.

*Linking in a sphere.* Let $K, L \subset S^{2n-1}$ be disjoint closed oriented submanifolds of dimension $n - 1$. Choose a point $z$ outside of both and a diffeomorphism $S^{2n-1} \setminus \{z\} \to \mathbb{R}^{2n-1}$ that preserves the orientation, a stereographic projection from $z$, with a reflection if necessary. Let $\operatorname{lk}(K, L)$ be the linking number of the images (@def:oint-linking-number). Another point $z'$ gives the same number. Indeed, $K \cup L$ has codimension $n \geq 2$, so by @prop:trnv-complement a path in its complement leads from $z$ to $z'$. Rotations carry the projections along this path, and the degree in the definition does not change. For the same reason $\operatorname{lk}(K, L)$ does not change if $K$ and $L$ move and stay disjoint.

*The generator $b$.* The sign of $b$ is a choice. We orient $D^{2n}$ as a subset of $\mathbb{R}^{2n}$, and $S^{2n-1}$ as its boundary. We take the generator $b \in H^{2n}(C_f) \cong \mathbb{Z}$ that is $1$ on the cell $D^{2n}$ with this orientation.

::: proposition prop:cobd-hopf-linking (The Hopf invariant counts links) {lean="none: Mathlib has no Hopf invariant and no linking number"}
Let $n \geq 2$, let $f \colon S^{2n-1} \to S^n$ be smooth, and let $y \neq y'$ be regular values. With the preimage orientations and the generator $b$ above,
$$ H(f) = \operatorname{lk}\bigl( f^{-1}(y), f^{-1}(y') \bigr) . $$ {#eq:cobd-hopf-linking}
:::

So this linking number is a homotopy invariant. For the proof let $\omega$ and $\omega'$ be $n$-forms on $S^n$ with integral $1$. Since $H^n(S^{2n-1}) = 0$, there is an $(n-1)$-form $\alpha$ on $S^{2n-1}$ with $d\alpha = f^*\omega$. Let
$$ J(\omega, \omega') = \int_{S^{2n-1}} \alpha \wedge f^*\omega' . $$ {#eq:cobd-hopf-integral}
Another choice of $\alpha$ differs by a closed form, which is exact since $H^{n-1}(S^{2n-1}) = 0$. By Stokes's theorem the integral does not change.

::: proof (Step 1. The integral is $H(f)$)
*A manifold instead of $C_f$.* We need forms, and $C_f$ is no manifold. For a large $N$ let $S^{2n-1} \subset S^{N-1}$ be the standard sphere, and embed $S^{2n-1}$ into $S^n \times S^{N-1}$ by $x \mapsto (f(x), x)$. The normal bundle of the image is $f^*TS^n$ plus a trivial bundle of rank $N - 2n \geq 1$. The bundle $TS^n$ plus a trivial line bundle is trivial, so the normal bundle is trivial. Hence we can attach a handle of index $2n$ to $S^n \times D^N$ along this sphere. By @lem:hndl-core the result $X$ is homotopy equivalent to $S^n \times D^N$ with the core attached. Shrink $D^N$ to its centre: this gives a homotopy equivalence $C_f \simeq X$ that is $i(y) = (y, \mathbf{0})$ on $S^n$. On $D^{2n}$ it is a map $\Psi$ with $\Psi|_{S^{2n-1}} = i \circ f$. By @thm:trnv-whitney-approximation we take $\Psi$ smooth, without a change near the boundary, where it is $(f(x/|x|), r(|x|) \, x)$ with a function $r$ that is $0$ near $1$.

*The square.* Let $A$ be a closed $n$-form on the interior of $X$ whose class corresponds to $a$. Its restriction $\omega = i^*A$ has integral $1$, and $\beta = \Psi^*A$ is a closed form on $D^{2n}$ with $\beta = f^*\omega$ on the boundary. De Rham's theorem (@thm:drc-de-rham) turns $a \smile a$ into $A \wedge A$. The generator of $H_{2n}(C_f)$ on which $b$ is $1$ is the class of a cycle that consists of the cell $D^{2n}$ and of a $2n$-chain in $S^n$. A form of degree $2n$ is $0$ on $S^n$. So $H(f) = \int_{D^{2n}} \beta \wedge \beta$. Since $D^{2n}$ is contractible, $\beta = d\hat\alpha$. Then $\beta \wedge \beta = d(\hat\alpha \wedge \beta)$, and Stokes's theorem gives $H(f) = J(\omega, \omega)$.

*Other forms.* Let $\omega_1 = \omega + d\xi$. Then $\alpha + f^*\xi$ belongs to $\omega_1$, and $\int f^*\xi \wedge f^*\omega' = \int f^*(\xi \wedge \omega') = 0$, since the degree $2n - 1$ is greater than $n$. So $J$ does not depend on the first form. By Stokes's theorem $J(\omega, \omega') = (-1)^n \int f^*\omega \wedge \alpha'$ with $d\alpha' = f^*\omega'$, and this is $J(\omega', \omega)$ up to a sign that depends on $n$ only. So $J$ does not depend on the second form either, and $J(\omega, \omega') = H(f)$ for all $\omega$, $\omega'$ with integral $1$.
:::

::: proof (Step 2. The integral is a linking number)
Let $K = f^{-1}(y)$ and $K' = f^{-1}(y')$. If one of them is empty, a form that is $0$ outside a small disc around its point has the pullback $0$, and both sides are $0$. Let both be nonempty. Choose disjoint small discs $B$ and $B'$ around $y$ and $y'$ and forms $\omega$ and $\omega'$ that are $0$ outside of $B$ and $B'$. If $B'$ is small, $f^{-1}(B')$ is a tube of $K'$ on which $f$ is the projection to $B'$ (@thm:tubn-ehresmann). So $f^*\omega'$ is a dual form of $K'$, in the sense of Section 4.6. On this tube $d\alpha = f^*\omega = 0$. By @prop:oint-dual-form for the tube, and with $\alpha \wedge f^*\omega' = (-1)^{n(n-1)} f^*\omega' \wedge \alpha = f^*\omega' \wedge \alpha$,
$$ J(\omega, \omega') = \int_{K'} \alpha . $$ {#eq:cobd-period}

*Two homomorphisms.* Let $E = S^{2n-1} \setminus f^{-1}(\operatorname{int} B)$, with $f^{-1}(B)$ a closed tube of $K$. On $E$ the form $\alpha$ is closed, so $z \mapsto \int_z \alpha$ is a homomorphism $H_{n-1}(E) \to \mathbb{R}$. The linking number with $K$ is another one. To see this, take away a point, which does not change $H_{n-1}(E)$, and let $\mu$ be a form of integral $1$ on $S^{2n-2}$. The linking number is the degree of a map $\psi \colon K \times L \to S^{2n-2}$ (@def:oint-linking-number), so it is $\int_{K \times L} \psi^*\mu$ by @lem:oint-degree-homology on each component of $K \times L$. If we integrate over $K$ first, there remains a closed $(n-1)$-form on the complement of $K$, which does not depend on $L$. So $\operatorname{lk}(K, L)$ is the integral of this form over $L$.

*Enough to test on small spheres.* The group $H_{n-1}(E)$ is generated by the boundaries $\partial D_j$ of normal discs, one for each component of $K$. To see it, look at the exact sequence of $(S^{2n-1}, E)$. Since $H_{n-1}(S^{2n-1}) = 0$, the map $H_n(S^{2n-1}, E) \to H_{n-1}(E)$ is onto. By excision (@thm:exc-excision) the first group is $H_n(K \times (D^n, S^{n-1})) \cong H_0(K)$, with the classes of the normal discs as a basis.

*The test.* Let $D_j$ be a normal disc of $K$, with the orientation for which $f \colon D_j \to B$ preserves the orientation. Then $\int_{\partial D_j} \alpha = \int_{D_j} f^*\omega = 1$. The disc $D_j$ meets $K$ in one point $x$, and $T_xD_j$ first and then $T_xK$ is the orientation of the sphere, by the preimage rule. So @prop:oint-linking-bound gives $\operatorname{lk}(\partial D_j, K) = (-1)^n$. By @eq:oint-linking-swap $\operatorname{lk}(K, \partial D_j) = (-1)^{n \cdot n} (-1)^n = 1$. The two homomorphisms agree on generators, so they are equal. For $K'$ this says $\int_{K'} \alpha = \operatorname{lk}(K, K')$.
:::

For odd $n$ both sides are $0$. The square of $a$ is its own negative, and $\operatorname{lk}(K', K) = -\operatorname{lk}(K, K')$, while a rotation of $S^n$ exchanges $y$ and $y'$.

::: example ex:cobd-hopf (The Hopf map)
Let $h \colon S^3 \to S^2 = \mathbb{C}P^1$, $h(z_1, z_2) = [z_1 : z_2]$, the map of @eq:cup-hopf-map. The fibres are the circles $\{ e^{i\theta} (z_1, z_2) \}$. Let $\nu$ be the outward vector at a point $x \in S^3$. The complex line of $x$ has the positive basis $(\nu, i\nu)$. The derivative $dh$ maps the complement of this line in $\mathbb{C}^2$ to $T\mathbb{C}P^1$, and it preserves the complex orientation. So the order normal space first, then fibre, gives the direction $i\nu$ on the fibre: it runs with increasing $\theta$.

Take $K = \{ z_2 = 0 \}$ and $K' = \{ z_1 = 0 \}$. Let $z_1 = x_1 + ix_2$ and $z_2 = x_3 + ix_4$. The projection $(x_1, x_2, x_3)/(1 - x_4)$ from the point $\mathbf{e}_4$ preserves the orientation. It sends $K$ to the unit circle of the plane, counterclockwise. $K'$ goes to the third axis, directed upwards, and the point $\mathbf{e}_4$ lies on $K'$. Move $K'$ to a fibre close to it. The image is a large circle that goes upwards through the unit disc once. So $\operatorname{lk}(K, K') = 1$. This is the link of @ex:oint-hopf-link with one circle in the other direction, and @fig:cobd-hopf shows it. Hence $H(h) = 1$, in agreement with @thm:cup-hopf-map: the cell is a part of $\mathbb{C}P^2$ with its complex orientation, and there $a \smile a$ is the positive generator.
:::

::: figure fig:cobd-hopf {fig=g9-cobd-hopf width=0.8}
Two fibres of the Hopf map after a stereographic projection. The fibre $K$ is the unit circle and bounds the flat disc $D$. The fibre $K'$ goes through $D$ once, upwards. So the linking number is $1$.
:::

## Maps from a sphere to the sphere one dimension lower

We now find all homotopy classes of maps $S^{n+1} \to S^n$ for $n \geq 2$. By @thm:cobd-pontryagin they are the classes of framed links: disjoint unions of circles in $S^{n+1}$ with a frame of $n$ vectors. G10 defines the group $\pi_m(S^k)$ and shows that for $k \geq 2$ its elements are the homotopy classes of maps $S^m \to S^k$. The sum of two framed links in this group is their union, after we have moved them into two disjoint balls. We use the notation $\pi_{n+1}(S^n)$ for the set of classes with this sum.

*Turns of a frame.* Let $K$ be a circle with a positive frame $v$, so that $(v, \text{tangent vector})$ is positive. A loop $g \colon K \to SO(n)$ gives a new frame $v \cdot g$. The class of $v \cdot g$ up to homotopy depends on the class of $g$ in $\pi_1(SO(n))$. We need this group.

::: lemma lem:cobd-rotations (Loops of rotations) {lean="none: Mathlib has no fundamental group of the rotation groups"}
$\pi_1(SO(2)) = \mathbb{Z}$, and $\pi_1(SO(n)) = \mathbb{Z}/2$ for $n \geq 3$. The inclusion $SO(n) \to SO(n+1)$ is onto on $\pi_1$ for $n \geq 2$, and an isomorphism for $n \geq 3$. So one full turn in a plane generates each of these groups.
:::

::: proof
$SO(2)$ is a circle. By @prop:covr-so3 $\pi_1(SO(3)) = \mathbb{Z}/2$, and the class that is not trivial is the full turn about an axis. Hence $\pi_1(SO(2)) \to \pi_1(SO(3))$ is onto.

Let $n \geq 3$, and let $q \colon SO(n+1) \to S^n$ send $A$ to $A\mathbf{e}_{n+1}$. This is a submersion, and $q^{-1}(\mathbf{e}_{n+1}) = SO(n)$. Over $S^n \setminus \{-\mathbf{e}_{n+1}\}$ there is a smooth section $\sigma$: let $\sigma(y)$ be the rotation in the plane of $\mathbf{e}_{n+1}$ and $y$ that takes $\mathbf{e}_{n+1}$ to $y$, and $\sigma(\mathbf{e}_{n+1}) = I$. So $(y, B) \mapsto \sigma(y)B$ is a diffeomorphism from $(S^n \setminus \{-\mathbf{e}_{n+1}\}) \times SO(n)$ onto $SO(n+1) \setminus Z$ with $Z = q^{-1}(-\mathbf{e}_{n+1})$. The first factor is contractible, so $SO(n) \to SO(n+1) \setminus Z$ is an isomorphism on $\pi_1$. The codimension of $Z$ is $n \geq 3$. By @prop:trnv-complement $SO(n+1) \setminus Z \to SO(n+1)$ is an isomorphism on $\pi_1$ too.
:::

*Frames extend from all circles but one.* Let $P \subset [0, 1] \times S^{n+1}$ be a compact oriented surface from the link $K$ to the link $K'$, a product near the ends. Suppose that each component of $P$ meets $K'$. Then *each positive frame of $K$ extends to a frame of $P$*. Since $P$ is oriented, positive frames of its normal bundle make sense. If a component of $P$ does not meet $K$, take a small disc out of it, with any frame there. By @prop:hndl-one-zero-handle the rest comes from a collar of $K$, and of the circles of these small discs, by handles of index $1$. A disc has a normal frame. Over a handle $D^1 \times D^1$ the frame is given at the two ends, and it extends since $SO(n)$ is connected. So framed cobordisms are easy to build. We use the *trivial circle* $U$, a round circle in $S^{n+1}$.

::: lemma lem:cobd-one-circle (One circle is enough) {lean="none: Mathlib has no framed submanifolds"}
Let $n \geq 2$. Each framed link in $S^{n+1}$ is framed cobordant to the trivial circle $U$ with some positive frame.
:::

::: proof
From the empty link to $U$ there is the cobordism that is one disc in $[0, 1] \times S^{n+1}$. So let $K \neq \emptyset$. By the remark on frames we need an oriented surface $P$ from $K$ to $U$ such that each component meets $U$.

Let $n \geq 3$. Let $P$ be a sphere without open discs, with one boundary circle for each component of $K$ and one for $U$. Since $S^{n+1}$ is simply connected, the inclusions of the circles extend to a map $P \to S^{n+1}$. Together with a function to $[0, 1]$, with values in $(0, 1)$ away from $\partial P$, this is a map to $[0, 1] \times S^{n+1}$. We make it an embedded product near the ends. Let $P_0$ be $P$ without two thin collars. The map sends $P_0$ to $(0, 1) \times S^{n+1}$, a manifold without boundary of dimension $n + 2 \geq 5$. By @prop:trnv-discs, with its second part for the two collars, a small change of the map on $P_0$, away from $\partial P_0$, makes it an embedding that does not meet the collars.

Let $n = 2$. First we join two components $K_1$ and $K_2$ by a band. Take an embedded arc in $S^3$ from $K_1$ to $K_2$ that does not meet $K$ again, and a narrow band along it. At its ends the band lies along $K_1$ and $K_2$, against the direction of the one and against the direction of the other. We can turn the band around the arc so that this is true at both ends. Add the band to $[0, \tfrac12] \times K$ at the level $\tfrac12$. The new upper boundary is a link with one component less. After finitely many bands $K$ is a knot. By @lem:hndl-seifert the knot bounds a compact oriented surface in $S^3$. Let $F$ be the component of the surface with this boundary, and take a small disc out of $F$. Its boundary is a small circle, which we can move to $U$. Let $t$ be a function on the rest of $F$ that rises from $0$ on $K$ to $1$ on the small circle, without critical points near both. The points $(t(x), x)$ form the surface $P$, after a change near the ends that makes it a product there.
:::

Fix a positive frame $u_0$ of $U$ that extends over a disc in $[0, 1] \times S^{n+1}$ with the boundary $\{0\} \times U$. So $(U, u_0)$ belongs to the constant map. By the lemma each framed link is framed cobordant to $(U, u_0 \cdot g)$ for a loop $g$, and the class depends only on $[g] \in \pi_1(SO(n))$. @fig:cobd-twist shows the first two frames.

::: figure fig:cobd-twist {fig=g9-cobd-twist width=0.95}
Two frames of a trivial circle in space. We draw only the first vector $v_1$ and the parallel curve $U^+$ of its ends. (a) The curve $U^+$ is not linked with $U$, and the circle belongs to the constant map. (b) The frame makes one turn, $\operatorname{lk}(U, U^+) = 1$, and the circle belongs to the Hopf map.
:::

::: theorem thm:cobd-hopf-classes (Maps from the sphere of the next dimension) {lean="none: Mathlib has no higher homotopy groups of spheres"}
1. $\pi_3(S^2) \cong \mathbb{Z}$ by the Hopf invariant. The class of a framed link $K$ is the linking number $\operatorname{lk}(K, K^+)$, where $K^+$ is $K$ pushed a little along $v_1$. The Hopf map is a generator.
2. $\pi_{n+1}(S^n) \cong \mathbb{Z}/2$ for $n \geq 3$. The class that is not zero is the circle $U$ whose frame makes one turn.
:::

::: proof (Part 1)
Let $f \colon S^3 \to S^2$ be smooth, $K = f^{-1}(y)$ with its frame $v$. For $y'$ near $y$ in the direction of $b_1'$ the fibre $f^{-1}(y')$ is $K^+$, up to a small motion in the complement of $K$, since $f$ is the projection of a tube $K \times D^2$ near $K$. So $H(f) = \operatorname{lk}(K, K^+)$ by @prop:cobd-hopf-linking. This number depends only on the homotopy class of $f$, so only on the framed cobordism class of $K$.

By @lem:cobd-one-circle it is enough to find the number of $(U, u_0 \cdot g_d)$, where $g_d$ makes $d$ turns. For $d = 0$ it is $0$, since the constant map has $H = 0$. If $v_1$ makes $d$ more turns, the parallel curve $U^+$ goes $d$ more times around $U$ in the small torus around $U$. Its class in $H_1(S^3 \setminus U)$ changes by $d$ times the small circle around $U$. In the proof of @prop:cobd-hopf-linking we saw that $\operatorname{lk}(U, \cdot)$ is a homomorphism with the value $\pm 1$ on this circle. So the number is $\pm d$, and with the right count of turns it is $d$. Hence $H$ is one to one, and it takes each integer. For two links in disjoint balls the numbers add up, since curves in disjoint balls have the linking number $0$. The Hopf map has $H = 1$.
:::

For $n \geq 3$ the lemma leaves at most two classes. To see that they are different we need an invariant. Let $K$ be a framed link in $S^{n+1}$. Take a point $\infty$ of the sphere that is not on $K$, and see $K$ in $\mathbb{R}^{n+1} = S^{n+1} \setminus \{\infty\}$. At each point of a component $K_j$ the frame $v$ and the tangent vector are together a positive basis of $\mathbb{R}^{n+1}$. By the method of Gram and Schmidt it becomes a matrix in $SO(n+1)$. Let $\delta_j \in \pi_1(SO(n+1)) = \mathbb{Z}/2$ be the class of this loop, and
$$ \delta(K, v) = \sum_j (\delta_j + 1) \in \mathbb{Z}/2 . $$ {#eq:cobd-delta}
The complement of $K$ is connected by @prop:trnv-complement, so the choice of the point $\infty$ plays no role. Why the $1$ for each circle? The tangent vector of a circle in a plane makes one turn itself, and this turn has nothing to do with the frame.

::: proof (Part 2)
*The number $\delta$ is an invariant.* Let $(P, w)$ be a framed cobordism from $(K, v)$ to $(K', v')$. The dimension of $P$ is $2 < n + 1$, so by @cor:msrd-dense, for the interior of $P$ and for $\partial P$, there is a point of $S^{n+1}$ that is not in the image of $P$. We take it as the point $\infty$. So $P \subset [0, 1] \times \mathbb{R}^{n+1}$. Closed components of $P$ play no role. Orient the rest by the frame. Let $r$ be the number of boundary circles. The surface $P$ with nonempty boundary has a positive basis $(a_1, a_2)$ of $TP$, a frame of the tangent bundle: it is a disc with 1-handles, and $SO(2)$ is connected. The basis $(w, a_1, a_2)$ gives a map $P \to SO(n+2)$. On the oriented boundary $\partial P$ the classes of its loops add up to $0$. Indeed, $\pi_1(SO(n+2))$ is abelian, so it is $H_1(SO(n+2))$, and $[\partial P]$ is $0$ in $H_1(P)$.

On a boundary circle compare $(a_1, a_2)$ with $(o, \tau)$, the outward vector and the tangent vector. Let $\rho_j$ be the number of turns of $(o, \tau)$ against $(a_1, a_2)$. The basis $(w, o, \tau)$ differs from $(w, a_1, a_2)$ by $\rho_j$ turns in a plane. At the ends $o = \pm \partial_t$ is constant. So the loop of $(w, o, \tau)$ in $SO(n+2)$ is the image of the loop of $(v, \tau)$ in $SO(n+1)$, up to a constant change of the basis. By @lem:cobd-rotations it has the class $\delta_j$, and the sign of the direction of $\tau$ plays no role in $\mathbb{Z}/2$. Hence $\sum_j \delta_j = \sum_j \rho_j$ modulo $2$.

*The turns.* Glue a disc to each boundary circle of $P$. This gives a closed oriented surface $\hat P$. The field $o$ on $\partial P$ extends to a field on $\hat P$ with isolated zeros: into each disc by the field $-\mathbf{x}$, and into $P$ with the help of $(a_1, a_2)$ and @thm:trnv-extension. In each disc the index is $1$. In $P$ the sum of the indices is the degree of $o$ on $\partial P$, written in the basis $(a_1, a_2)$, by @thm:oint-boundary. This is $\sum_j \rho_j$. By @thm:oint-poincare-hopf $r + \sum_j \rho_j = \chi(\hat P)$, and this is even for a closed oriented surface. So $\sum_j (\delta_j + 1) = 0$. The circles of $K$ and $K'$ together give $\delta(K, v) + \delta(K', v') = 0$ in $\mathbb{Z}/2$.

*The two classes.* The constant map has $\delta = 0$, so $\delta(U, u_0) = 0$. If the frame makes one more turn, then $\delta_j$ changes by the generator, by @lem:cobd-rotations. So $\delta(U, u_0 \cdot g_1) = 1$. For links in disjoint balls $\delta$ is additive.
:::

::: example ex:cobd-two-turns (Two turns can be undone)
In $S^4$ take the circle $U$ with a frame of three vectors that makes two turns. By the theorem it bounds: there is a framed surface in $[0, 1] \times S^4$ whose boundary is this circle. In $S^3$ this is false, since the number of turns is $\operatorname{lk}(U, U^+) = 2$ there. The third normal vector gives room to undo the two turns. The Project of this chapter tests this with a belt.
:::

The next group is harder. A map $S^{n+2} \to S^n$ is a framed surface, and for $n \geq 4$ @exr:cobd-arf finds the invariant that decides whether it bounds.

::: check chk:cobd-framed
1. Which framed submanifold of $S^3$ of codimension $2$ belongs to the constant map? Name one that is empty and one that is not.
2. The map $f \colon S^3 \to S^2$ has a fibre with two components $K_1$, $K_2$ and $\operatorname{lk}(K_1, K_2) = 1$. The frame gives $\operatorname{lk}(K_i, K_i^+) = -1$ for both. Is $f$ homotopic to a constant map?
3. A round circle in the plane $\mathbb{R}^2 \subset \mathbb{R}^4$ has the frame $(\mathbf{x}, \mathbf{e}_3, \mathbf{e}_4)$. Find its $\delta_1$ and its $\delta$. Which disc explains the second number?
:::
