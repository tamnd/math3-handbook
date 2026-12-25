---
title: The blow-up of a point of the plane
---

## Pairs of a point and a line

We write $[u : v]$ for the line through the origin of $\mathbb{A}^2$ that contains the point $(u, v)$. A point $(x, y)$ lies on it exactly when $xv = yu$.

::: definition def:blw-plane (Blow-up of the plane)
The **blow-up of a point**, here of the origin $0$ of $\mathbb{A}^2$, is the set
$$ B = \{ ((x, y), [u : v]) \in \mathbb{A}^2 \times \mathbb{P}^1 : xv = yu \} $$ {#eq:blw-plane}
with the morphism $\sigma : B \to \mathbb{A}^2$, $((x, y), [u : v]) \mapsto (x, y)$. The set $E = \sigma^{-1}(0) = \{ 0 \} \times \mathbb{P}^1$ is the **exceptional curve** of the blow-up.
:::

::: lean def:blw-plane
:::

By @prop:mrat-product, $B$ is closed in $\mathbb{A}^2 \times \mathbb{P}^1$. The open sets $u \ne 0$ and $v \ne 0$ cover it. In the first we may take $u = 1$. Then $y = xv$, and $x$ and $v = y/x$ are free. We write $y_1 = v$. In the second, $v = 1$ and $x = yu$, and we write $x_1 = u$. So $B$ is the union of two open sets that are isomorphic to $\mathbb{A}^2$ (@fig:blw-charts). There $\sigma$ is
$$ (x, y_1) \mapsto (x, xy_1) \qquad \text{and} \qquad (x_1, y) \mapsto (x_1y, y) . $$ {#eq:blw-charts}
The curve $E$ is the line $x = 0$ in the first chart and the line $y = 0$ in the second. On the common part $x_1 = 1/y_1$ and $y = xy_1$.

::: figure fig:blw-charts {fig=g7-blw-charts width=0.95}
The plane and the two charts of its blow-up. The curve $E$ is the vertical thick line in the first chart and the horizontal one in the second. The other thick line is $y = 2x$ in each picture. Lines through the origin of the plane become parallel lines, which meet $E$ in different points. The first chart misses the line $x = 0$, and the second one misses the line $y = 0$.
:::

::: proposition prop:blw-plane (The blow-up of the plane) {lean="none: this library has only the bijection of points outside the origin, not the isomorphism, the smoothness and the closure"}
1. $B$ is a smooth irreducible surface.
2. $\sigma$ is surjective, and it restricts to an isomorphism $B \setminus E \to \mathbb{A}^2 \setminus \{ 0 \}$.
3. $E$ is isomorphic to $\mathbb{P}^1$, and $B$ is the closure of $B \setminus E$ in $\mathbb{A}^2 \times \mathbb{P}^1$.
:::

::: proof
The two charts are isomorphic to $\mathbb{A}^2$, so $B$ is smooth of dimension $2$. They are irreducible open sets with common points, and so their union $B$ is irreducible. If $(x, y) \ne 0$, then $[x : y]$ is the only $[u : v]$ with $xv = yu$. The inverse of $\sigma$ on $\mathbb{A}^2 \setminus \{ 0 \}$ is the morphism $q \mapsto (q, [x(q) : y(q)])$. This gives part 2, since $\sigma(E) = \{ 0 \}$. A nonempty open subset of the irreducible space $B$ is dense in it, and $B$ is closed.
:::

Over $\mathbb{R}$ we can draw $B$. Turn a line about the origin of a horizontal plane, and lift it at the same time. The lines sweep out a twisted surface (@fig:blw-surface). After a half turn the line is the same again, so the top edge and the bottom edge of the picture must be glued. Near $E$ we get a Möbius band.

::: figure fig:blw-surface {fig=g7-blw-surface width=0.62}
The real blow-up of the plane at a point. Each line through the point is drawn at the height that belongs to its direction. The vertical axis is $E$. The highest line and the lowest line are the same line of the blow-up.
:::

## A point of a variety

The pairs in $B$ with $q \ne 0$ are the graph of the map $q \mapsto [x(q) : y(q)]$, the projection from the origin. This works for every variety.

::: definition def:blw-variety (Blow-up of a variety at a point) {lean="none: Mathlib has no projection from a point and no products of quasi-projective varieties, so the blow-up of a variety at a point has no statement there"}
Let $X \subseteq \mathbb{P}^n$ be a quasi-projective variety, $p \in X$, and $\pi_p$ the projection from $p$ (@def:vdim-projection). The *blow-up of $X$ at $p$* is the closure $\widetilde{X}$ of the graph
$$ \{ (q, \pi_p(q)) : q \in X, \ q \ne p \} \subseteq X \times \mathbb{P}^{n - 1} $$
in $X \times \mathbb{P}^{n - 1}$, with the first projection $\sigma : \widetilde{X} \to X$. The set $E = \sigma^{-1}(p)$ is the *exceptional set*, and it is the exceptional curve if it is a curve.
:::

Another basis of the linear forms that vanish at $p$ changes only the coordinates of $\mathbb{P}^{n - 1}$. The graph is closed in $(X \setminus \{ p \}) \times \mathbb{P}^{n - 1}$ (@prop:mrat-graph). So it is $\widetilde{X} \setminus E$, and
$$ \sigma : \widetilde{X} \setminus E \to X \setminus \{ p \} \quad \text{is an isomorphism.} $$ {#eq:blw-outside}
If $X$ is projective, then $\widetilde{X}$ is projective, as a closed subset of $X \times \mathbb{P}^{n - 1}$ (@prop:mrat-segre). If $X$ is irreducible and not a point, then $\widetilde{X}$ is irreducible of the same dimension. For an open set $U \subseteq X$ with $p \in U$ the blow-up of $U$ is $\sigma^{-1}(U)$. Let $p$ be the origin of an affine piece $\mathbb{A}^n$ with the coordinates $x_1, \dots, x_n$. Then $\pi_p(q) = [x_1(q) : \dots : x_n(q)]$, and for $X = \mathbb{A}^2$ we get $B$ again.

The definition uses the embedding of $X$. On a smooth surface only two functions matter, and every choice of local parameters gives the same result.

::: proposition prop:blw-local (Blow-up of a smooth point of a surface) {lean="none: Mathlib has no local parameters at a point of a variety as regular functions, so the local form of the blow-up has no statement there"}
Let $X$ be a quasi-projective variety and $p$ a smooth point of $X$ with $\dim_p X = 2$. Let $s, t$ be local parameters at $p$. Then $p$ has an open neighbourhood $U$ on which $s$ and $t$ are regular, with $p$ as their only common zero, and with an isomorphism over $U$
$$ \sigma^{-1}(U) \;\cong\; U_{s, t} = \{ (q, [a : b]) \in U \times \mathbb{P}^1 : s(q)\,b = t(q)\,a \} . $$ {#eq:blw-local}
So $E$ is isomorphic to $\mathbb{P}^1$. All points of $E$ are smooth on $\widetilde{X}$. At the point $(p, [1 : c])$ the functions $s$ and $t/s - c$ are local parameters, and $E$ has the equation $s = 0$ there.
:::

::: proof
Let $x_1, \dots, x_n$ be affine coordinates with $p$ as the origin. Both the $x_i$ and $s, t$ generate the ideal $\mathfrak{m}_p$. So there are functions with
$$ x_i = a_is + b_it , \qquad s = \sum_i c_ix_i , \qquad t = \sum_i d_ix_i $$
on an affine open neighbourhood $U$ of $p$. Let $A$ be the matrix with the rows $(a_i, b_i)$, and let $D$ be the matrix with the rows $(c_i)$ and $(d_i)$. Put the first equations into the last two. Since $s$ and $t$ are independent modulo $\mathfrak{m}_p^2$, the matrix $D(p)A(p)$ is the unit matrix. So $A(p)$ has rank $2$. We make $U$ smaller, such that $A(q)$ has rank $2$ for all $q \in U$ and $U$ is irreducible (@prop:tspc-one-component). If $s(q) = t(q) = 0$, then all $x_i(q) = 0$, so $q = p$.

*The closure.* The set $U_{s, t}$ is closed in $U \times \mathbb{P}^1$. In each of the two charts of $\mathbb{P}^1$ it is given by one equation in an irreducible variety of dimension $3$. So all its components have dimension at least $2$ (@cor:vdim-many-equations). The part $\{ p \} \times \mathbb{P}^1$ has dimension $1$ and contains no component. Hence $U_{s, t}$ is the closure of its part over $U \setminus \{ p \}$, where $[a : b] = [s(q) : t(q)]$.

*The isomorphism.* Consider the maps
$$ (q, w) \mapsto (q, A(q)w) , \qquad (q, v) \mapsto (q, D(q)v) $$
for column vectors $w$ of length $2$ and $v$ of length $n$, up to factors. The first is a morphism on $U_{s, t}$, since $A(q)$ has rank $2$. Over $q \ne p$ it sends the vector $(s, t)$ to $(x_1, \dots, x_n)$. By the part on the closure it maps $U_{s, t}$ into $\sigma^{-1}(U)$. The vector $v = (x_1, \dots, x_n)(q)$ satisfies $v = A(q)D(q)v$. This is a closed condition on $(q, v)$, so it holds on $\sigma^{-1}(U)$ too. Hence $D(q)v \ne 0$ there, and the second map is a morphism from $\sigma^{-1}(U)$ to $U_{s, t}$, again by closure. The two maps are inverse to each other over $U \setminus \{ p \}$, and so they are inverse to each other (@prop:mrat-graph).

*Smooth points.* Let $e = (p, [1 : c])$. In the chart $a = 1$ the set $U_{s, t}$ is $\{ (q, b) : t(q) = b\,s(q) \} \subseteq U \times \mathbb{A}^1$. The functions $s$, $t$ and $b - c$ generate the maximal ideal of the local ring at $e$, and $t = bs$. So $s$ and $b - c$ generate it. Every component through $e$ has dimension at least $2$, so $e$ is a smooth point with these local parameters. On $E$ we have $s = 0$. Conversely $s = 0$ gives $t = 0$ and $q = p$. For $e = (p, [0 : 1])$ exchange $s$ and $t$.
:::

So near $E$ the blow-up looks like the blow-up of the plane, with $s$ and $t$ for $x$ and $y$. An isomorphism of surfaces near $p$ gives an isomorphism of the blow-ups near $E$. We call a point of $E$ a *direction* at $p$.

::: corollary cor:blw-smooth-surface (Blow-ups can be repeated) {lean="none: Mathlib has no blow-up of a variety and no smooth projective surfaces, so this corollary has no statement there"}
Let $X$ be a smooth irreducible projective surface and $p \in X$. Then $\widetilde{X}$ is a smooth irreducible projective surface. If every point of $X$ has a neighbourhood that is isomorphic to an open subset of $\mathbb{A}^2$, then $\widetilde{X}$ has this property too.
:::

::: proof
The first claim is @eq:blw-outside together with @prop:blw-local. For the second claim let $U$ be a neighbourhood of $p$ with an isomorphism to an open subset of $\mathbb{A}^2$ that sends $p$ to $0$. Then $\sigma^{-1}(U)$ is isomorphic to an open subset of $B$, and the two charts of $B$ are planes. Outside $E$ nothing changes.
:::

Every point of $\mathbb{P}^2$ lies in an affine plane. So after any number of blow-ups we can still work with two coordinates and with polynomials near each point.

::: check chk:blw-point
1. Which point of $E$ is not in the first chart of $B$, and which line of the plane does it belong to?
2. Let $p$ be a smooth point of a curve $X$. Show that $\sigma : \widetilde{X} \to X$ is bijective.
3. Let $X = V(xy, xz) \subseteq \mathbb{A}^3$ and $p = 0$. What is the set $E$?
:::
