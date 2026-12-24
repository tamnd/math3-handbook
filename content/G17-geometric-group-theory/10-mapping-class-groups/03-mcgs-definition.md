---
title: The mapping class group
---

::: definition def:mcgs-group (Mapping class group)
The **mapping class group** $\operatorname{Mod}(S)$ is the group of isotopy classes of homeomorphisms $f \colon S \to S$ that keep the orientation, fix each point of $\partial S$ and send $P$ to $P$. The isotopies run through maps of this kind. $\operatorname{PMod}(S)$ is the subgroup of the classes that fix each marked point.
:::

So a map may exchange marked points, but it may not move a boundary point. We write $f$ also for the class of $f$. An isotopy from $f$ to $f'$ moves $f(a)$ to $f'(a)$, so the group acts on the isotopy classes of curves, and $i(f(a), f(b)) = i(a, b)$.

::: lemma lem:mcgs-alexander (Alexander's trick) {lean="none: not in Mathlib"}
Let $D$ be the unit disc in the plane, without marked points or with the marked point $0$. Then $\operatorname{Mod}(D) = 1$.
:::

::: proof
Let $f$ fix the boundary, and in the second case also $0$. For $0 \leq s < 1$ put
$$ f_s(x) = (1 - s)\, f\!\left( \frac{x}{1 - s} \right) \ \text{ if } |x| \leq 1 - s, \qquad f_s(x) = x \ \text{ if } |x| \geq 1 - s, $$
and $f_1 = \mathrm{id}$. Each $f_s$ is a homeomorphism that fixes the boundary, and $f_s(0) = 0$ in the second case. The family is continuous at $s = 1$, since $|f_s(x) - x| \leq 2(1 - s)$.
:::

The trick of Alexander [@alexander1923] shrinks all motion into a small disc. With two marked points it fails. On other surfaces the lemma lets us recognize a class by its images of arcs.

::: lemma lem:mcgs-arcs (Arcs decide) {lean="none: not in Mathlib"}
Let $e_1, \dots, e_k$ be embedded arcs in $S \setminus P$ with their ends in $\partial S$. They may have ends in common, but nothing else. Suppose that they cut $S$ into discs with at most one marked point each. Let $f$ be a homeomorphism as in @def:mcgs-group. If each $f(e_j)$ is homotopic to $e_j$ in $S \setminus P$ with fixed ends, then $f$ is isotopic to the identity.
:::

::: proof
By @thm:mcgs-homotopy-isotopy we can change $f$ by an isotopy so that $f(e_1) = e_1$. A map of an interval that fixes the ends is isotopic to the identity, so we can also reach that $f$ fixes each point of $e_1$. Cut $S$ along $e_1$. We show that $f(e_j)$ and $e_j$, for $j \geq 2$, are also homotopic in the cut surface. In the universal cover of $S \setminus P$ take the lifts of $e_j$ and $f(e_j)$ with the same first point. They have the same last point, and they do not cross the lifts of $e_1$. So they lie in one piece of the universal cover cut along these lifts. This piece is simply connected, and it covers a piece of the cut surface. Now we repeat the argument with $e_2$, and so on. At the end $f$ fixes all the arcs, and @lem:mcgs-alexander applies to each of the discs.
:::

::: proposition prop:mcgs-annulus (The annulus) {lean="none: not in Mathlib"}
$\operatorname{Mod}(A)$ is infinite cyclic, and the twist $T$ of @eq:mcgs-model-twist generates it.
:::

::: proof
Let $f$ fix $\partial A$. It has one lift $F$ to the strip $\mathbb{R} \times [0, 1]$ with $F(x, 0) = (x, 0)$. On the upper line $F(x, 1) = (x + n, 1)$ with an integer $n = n(f)$, which does not change under isotopies. We have $n(fg) = n(f) + n(g)$ and $n(T) = 1$. Let $n(f) = 0$, and let $e = \{ 0 \} \times [0, 1]$. The lift $F(e)$ has the same ends as $e$. In the strip we can move each point of $F(e)$ along a straight segment to $e$, so $f(e)$ and $e$ are homotopic with fixed ends. The arc $e$ cuts $A$ into a disc. By @lem:mcgs-arcs, $f$ is isotopic to the identity. So $n$ is an isomorphism to $\mathbb{Z}$.
:::

The straight segments give only a homotopy. The step to an isotopy, which is part 1 of @thm:mcgs-homotopy-isotopy, is hidden in @lem:mcgs-arcs.

::: theorem thm:mcgs-torus (The torus) {lean="none: not in Mathlib"}
The action on $H_1(\mathbb{T}) = \mathbb{Z}^2$ gives isomorphisms from $\operatorname{Mod}(\mathbb{T})$ and from $\operatorname{Mod}(\mathbb{T}, 0)$ to $\mathrm{SL}(2, \mathbb{Z})$. Here $(\mathbb{T}, 0)$ is the torus with the marked point $0$.
:::

::: proof
A homeomorphism that keeps the orientation keeps algebraic intersection numbers. By @eq:mcgs-algebraic these are determinants up to sign, so the matrix $f_*$ has determinant $1$. Conversely $M \in \mathrm{SL}(2, \mathbb{Z})$ is a linear map of $\mathbb{R}^2$ with $M\mathbb{Z}^2 = \mathbb{Z}^2$. It gives a homeomorphism of $\mathbb{T}$ that fixes $0$ and acts as $M$ on $H_1$. So both maps are onto.

*Injective without marked point.* Let $f_* = 1$. By @prop:mcgs-torus-curves the curve $f(a)$ is isotopic to $a$, and the directions agree. So we can assume that $f$ fixes each point of $a$. It keeps the orientation, so it does not exchange the sides of $a$, and it gives a homeomorphism of the annulus $\mathbb{T}$ cut along $a$ that fixes the boundary. By @prop:mcgs-annulus it is isotopic to a power $T^n$. The curve $b$ crosses the annulus once, so $f_*(b) = b \pm na$. Hence $n = 0$.

*Injective with the marked point.* Let $f(0) = 0$ and $f_* = 1$. By the first case there is an isotopy $f_t$ of $\mathbb{T}$ from $f$ to $\mathrm{id}$, which may move $0$. Then $g_t(x) = f_t(x) - f_t(0)$ is an isotopy from $f$ to $\mathrm{id}$ with $g_t(0) = 0$.
:::

We used only homotopies of curves here. In general, two homeomorphisms of a closed surface $S_g$ that are homotopic are isotopic, also by a theorem of Baer and Epstein [@epstein1966]. For the disc and the annulus without fixed boundary this fails, because a reflection can be homotopic to the identity.

## Change of coordinates

All curves of the same kind look alike. So it is often enough to check a statement for one curve.

::: proposition prop:mcgs-change (Change of coordinates) {lean="none: not in Mathlib"}
1. For any two oriented nonseparating curves $c, c'$ of $S$ there is $f \in \operatorname{PMod}(S)$ with $f(c) = c'$, also with directions.
2. Let $a, b$ cross once, and let $a', b'$ cross once. Then some $f \in \operatorname{PMod}(S)$ has $f(a) = a'$ and $f(b) = b'$.
3. Let $c, c'$ be separating curves such that the pieces of $S$ cut along $c$ and along $c'$ have the same genera and contain the same boundary circles and marked points. Then some $f \in \operatorname{PMod}(S)$ has $f(c) = c'$.
:::

::: proof
*A tool.* Let $X$ and $Y$ be compact connected oriented surfaces of the same genus. Then each homeomorphism $\partial X \to \partial Y$ that fits the orientations, together with a bijection of the marked points, extends to a homeomorphism $X \to Y$ that keeps the orientation. To see this, close all circles with discs. By @thm:cw-classification the closed surfaces are homeomorphic, and since $S_g$ has a reflection we can keep the orientation. Move the image discs and points to the given ones. In a collar of each circle correct the map on the circle, since two homeomorphisms of a circle that keep its direction are isotopic.

1. Let $S$ have genus $g$ and $r$ boundary circles. Cut along $c$. The cut surface is connected with $r + 2$ circles, and its Euler characteristic is still $2 - 2g - r$. So its genus is $g - 1$, and the same holds for $c'$. Use the tool with a map of the new circles that fits the gluing and sends the left side of $c$ to the left side of $c'$.
2. A thin neighbourhood of $a \cup b$ is a torus with one hole. Its Euler characteristic is $-1$, so the rest of $S$ has genus $g - 1$ and one new circle. If we cut $S$ along $a \cup b$, the new circle is a square with the sides $a, b, a^{-1}, b^{-1}$. Give $a$ and $b$ directions with $b \cdot a = 1$, and the same for $a', b'$. Now use the tool with the map of the two squares that fits the sides.
3. Use the tool for both pieces.
:::

::: lemma lem:mcgs-partner (Curves that cross a given curve) {lean="none: not in Mathlib"}
1. For an essential curve $a$ there is a curve $b$ with $i(a, b) = 1$ if $a$ does not separate, and with $i(a, b) = 2$ if $a$ separates.
2. Let $a$ and $b$ be disjoint essential curves that are not isotopic. Then there is a curve $c$ with $i(a, c) \geq 1$ and $i(b, c) = 0$.
:::

::: proof
1. If $a$ does not separate, a curve $b$ that crosses $a$ once exists, and $a \cdot b = \pm 1$ shows that no isotopy removes the crossing. Let $a$ separate, and let $X$ be one of the pieces. It has positive genus, or it has at least two boundary circles or marked points besides $a$, because $a$ is essential. In both cases there is an arc in $X$ with its ends on $a$ that does not cut off a disc without marked points. Two such arcs, one on each side of $a$, make a curve $b$ with two crossings and without a bigon.
2. Cut $S$ along $b$, and let $X$ be the piece that contains $a$. In $X$ the curve $a$ is not trivial, and it is not peripheral, since it is neither peripheral in $S$ nor isotopic to $b$. By part 1 there is $c$ in $X$ that is tight with $a$ and crosses it. As we saw after @lem:mcgs-tight-family, $a$ and $c$ are tight in $S$ too.
:::

::: check chk:mcgs-definition
1. Where does the proof of @lem:mcgs-alexander use that $f$ fixes the boundary?
2. Why is $-1 \in \mathrm{SL}(2, \mathbb{Z})$ not the class of the identity, although $-1$ maps each curve of the torus to an isotopic one?
3. How many kinds of separating curves has $S_4$, up to homeomorphisms?
:::
