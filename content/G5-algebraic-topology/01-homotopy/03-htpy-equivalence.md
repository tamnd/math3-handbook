---
title: Homotopy equivalence
---

A homeomorphism has an inverse. A homotopy equivalence has an inverse up to homotopy, and this is the sense in which a solid ring is like a circle.

## Homotopy equivalences

::: definition def:htpy-equivalence (Homotopy equivalence)
A map $f \colon X \to Y$ is a **homotopy equivalence** when there is a map $g \colon Y \to X$ with $g f \simeq \mathrm{id}_X$ and $f g \simeq \mathrm{id}_Y$. Then $g$ is a homotopy inverse of $f$. Two spaces have the same **homotopy type**, or are homotopy equivalent, when there is a homotopy equivalence from one to the other. We write $X \simeq Y$.
:::

A homeomorphism is a homotopy equivalence, with its inverse as homotopy inverse. The relation $X \simeq Y$ is an equivalence relation on spaces. It is reflexive and symmetric by the definition. For transitivity, let $f \colon X \to Y$ and $f' \colon Y \to Z$ have homotopy inverses $g$ and $g'$. Then by @prop:htpy-composition
$$ (g g')(f' f) = g (g' f') f \simeq g \, \mathrm{id}_Y \, f = g f \simeq \mathrm{id}_X , $$
and in the same way $(f' f)(g g') \simeq \mathrm{id}_Z$.

If $X \simeq X'$ and $Y \simeq Y'$, then composition with the homotopy equivalences gives a bijection from $[X, Y]$ to $[X', Y']$, by @prop:htpy-composition. So each invariant built from homotopy classes of maps is an invariant of homotopy type. The fundamental group of Chapter 2 is built in this way.

::: definition def:htpy-contractible (Contractible space)
A space $X$ is a **contractible space** when it has the homotopy type of a point.
:::

Let $X \simeq \{ * \}$ by maps $f \colon X \to \{ * \}$ and $g \colon \{ * \} \to X$, and let $x_0 = g(*)$. Then $f g = \mathrm{id}$, and $g f$ is the constant map $x_0$. So $X$ is contractible exactly when $X$ is not empty and its identity map is nullhomotopic (@exr:htpy-contractible-id). By @prop:htpy-convex a convex set in $\mathbb{R}^n$ that is not empty is contractible, and so is a set that is star-shaped about one of its points, by the homotopy $H(x, t) = (1 - t) x + t c$. In particular $\mathbb{R}^n$ and the disc $D^n$ are contractible. Each map into a contractible space is nullhomotopic, and any two maps into a contractible space are homotopic (@exr:htpy-into-contractible).

## The punctured space

::: proposition prop:htpy-punctured-space (The punctured space)
For $n \ge 1$ the space $\mathbb{R}^n \setminus \{ 0 \}$ has the homotopy type of the sphere $S^{n-1}$.
:::

::: proof
Let $i \colon S^{n-1} \to \mathbb{R}^n \setminus \{ 0 \}$ be the inclusion, and let $r(x) = x / |x|$. Then $r i = \mathrm{id}$. The homotopy
$$ H(x, t) = (1 - t) x + t \frac{x}{|x|} = \Bigl( 1 - t + \frac{t}{|x|} \Bigr) x $$
goes from the identity to $i r$. It is continuous, and it never takes the value $0$, since $H(x, t)$ is a positive multiple of $x$. So $i r \simeq \mathrm{id}$.
:::

Each point moves along its ray from the origin to the unit sphere, as in @fig:htpy-punctured-plane. The points of the sphere do not move at all. @sec:htpy-retraction calls such a homotopy a deformation retraction.

::: figure fig:htpy-punctured-plane {fig=g5-htpy-punctured-plane width=0.7}
The plane minus the origin, shrinking onto the unit circle. Each point $x$ moves along its ray to $x / |x|$: points outside the circle move in, points inside move out. The arrows show the motion of $24$ points, and the grey curve is the image under $H_{1/2}$ of the circle of radius $2.2$, which is the circle of radius $1.6$.
:::

For $n = 1$ the proposition says that $\mathbb{R} \setminus \{ 0 \}$ has the homotopy type of $S^0 = \{ -1, 1 \}$, two points. For $n = 2$ the plane minus a point has the homotopy type of the circle.

## The Möbius band and the solid torus

::: example ex:htpy-mobius (The Möbius band)
Let the Möbius band $M$ be the square $[0, 1] \times [-1, 1]$ with $(0, y)$ glued to $(1, -y)$ for each $y$. The middle segment $y = 0$ becomes a circle $C$ in $M$, by @prop:spq-circle. Define a homotopy on the square by
$$ J((s, y), t) = (s, (1 - t) y) . $$
It respects the gluing: $J((0, y), t) = (0, (1 - t) y)$ is glued to $(1, -(1 - t) y) = J((1, -y), t)$. So it gives a homotopy $H$ on $M$ by @cor:htpy-quotient-homotopy. Now $H_0 = \mathrm{id}_M$, the map $H_1$ sends $M$ onto $C$, and each $H_t$ fixes the points of $C$. With the inclusion $i \colon C \to M$ and $r = H_1 \colon M \to C$ we get $r i = \mathrm{id}_C$ and $i r = H_1 \simeq \mathrm{id}_M$. So $M \simeq C \cong S^1$ (@fig:htpy-mobius).
:::

::: figure fig:htpy-mobius {fig=g5-htpy-mobius width=0.9}
The Möbius band shrinking onto its core circle. (a) The band at $t = 0$, drawn in space with its core circle. (b) The band at $t = 1/2$, half as wide. (c) The core circle at $t = 1$. Each segment across the band shrinks to its midpoint on the core.
:::

The solid torus $S^1 \times D^2$ shrinks onto the circle $S^1 \times \{ 0 \}$ in the same way, by $((z, w), t) \mapsto (z, (1 - t) w)$ (@exr:htpy-solid-torus). So the doughnut of @fig:htpy-opening has the homotopy type of the circle, and so has the coffee cup.

## The capital letters

::: example ex:htpy-letters (The capital letters)
Draw the capital letters as in @fig:htpy-letters, as unions of segments and arcs. Many of them have an arm, a stroke $a$ with a free end, which meets the rest $L'$ of the letter in one end point $p$. Moving each point of $a$ along $a$ to $p$ is a homotopy that keeps $L'$ fixed. It gives a map $r \colon L \to L'$ with $r i = \mathrm{id}$ and $i r \simeq \mathrm{id}_L$, so $L \simeq L'$. Remove arms one after another.

1. The letters C, E, F, G, H, I, J, K, L, M, N, S, T, U, V, W, X, Y and Z become a single stroke with no loop, and then a point. They are contractible. That makes 19 letters.
2. The letters A, D, O, P, Q and R become a loop, which is homeomorphic to the circle. That makes 6 letters.
3. The letter B becomes two loops that meet at the middle of the stem. It is homeomorphic to $S^1 \vee S^1$.
:::

::: figure fig:htpy-letters {fig=g5-htpy-letters width=0.95}
The 26 capital letters of a sans serif font, in grey, sorted into three homotopy types. There are 19 contractible letters, 6 letters with the homotopy type of the circle, and the letter B with the homotopy type of the figure eight. Over each letter the part that is left after the arms are removed is drawn in colour: a point, a loop or two loops.
:::

So there are at most three classes. Are a point, the circle and the figure eight of different homotopy types? None is homeomorphic to another, by the count of cut points, but that does not settle homotopy type: a point and a segment are not homeomorphic, but they have the same homotopy type. Chapter 2 shows that the circle is not contractible, and Chapter 3 shows that the figure eight does not have the homotopy type of the circle.

## The comb space

The comb space $K$ of @prop:tcon-comb is the base $[0, 1] \times \{ 0 \}$ with the teeth $\{ 0 \} \times [0, 1]$ and $\{ 1/n \} \times [0, 1]$ for $n \ge 1$. It is contractible. The homotopy $F((x, y), t) = (x, (1 - t) y)$ pushes each tooth down onto the base and keeps the base fixed, so it stays in $K$. It goes from the identity to the map $(x, y) \mapsto (x, 0)$. Then $G((x, y), t) = ((1 - t) x, 0)$ moves the base to the point $(0, 0)$, and it goes from $F_1$ to the constant map. By @thm:htpy-equivalence-relation the identity of $K$ is nullhomotopic. The comb space is not locally path-connected, and @sec:htpy-retraction shows what this costs: not every point of $K$ can stay fixed during a contraction.

::: check chk:htpy-equivalence
1. Show that the inclusion of $\{ 1 \}$ into $\mathbb{R} \setminus \{ 0 \}$ is not a homotopy equivalence. (Look at $[\{ * \}, \cdot\,]$.)
2. Into which class of @ex:htpy-letters do the digits 0, 1, 6, 8 and 9 fall, drawn in the same font?
3. Show that the annulus $1 \le |x| \le 2$ in $\mathbb{R}^2$ has the homotopy type of $S^1$.
:::
