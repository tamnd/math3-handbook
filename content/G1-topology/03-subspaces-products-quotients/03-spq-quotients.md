---
title: Quotients
---

An equivalence relation $\sim$ on a set $X$ gives the quotient set $X/{\sim}$ of its classes and the map $q \colon X \to X/{\sim}$ that sends each point to its class (@def:quotient-set). If $X$ is a space, we give $X/{\sim}$ the finest topology for which $q$ is continuous.

::: definition def:spq-quotient (Quotient topology)
Let $X$ be a topological space with an equivalence relation $\sim$, and let $q \colon X \to X/{\sim}$ be the quotient map. The **quotient topology** on $X/{\sim}$ is the final topology of $q$: a set $V$ of classes is open exactly when $q^{-1}(V)$ is open in $X$.
:::

::: lean def:spq-quotient
:::

The set $q^{-1}(V)$ is the union of the classes in $V$. So an open set of $X/{\sim}$ is a family of classes whose union is open in $X$. Often a space $Y$ is already given, with a map onto it, and we want to know if $Y$ is such a quotient.

::: definition def:spq-quotient-map (Quotient map)
A surjection $f \colon X \to Y$ between topological spaces is a **quotient map** when, for each $V \subseteq Y$, the set $V$ is open in $Y$ exactly when $f^{-1}(V)$ is open in $X$.
:::

::: lean def:spq-quotient-map
:::

A quotient map is continuous, and $Y$ has the final topology of $f$. If $f$ is a quotient map and $x \sim x'$ means $f(x) = f(x')$, the bijection $X/{\sim} \to Y$ that sends the class of $x$ to $f(x)$ is a homeomorphism. So $Y$ is the quotient of $X$ by the relation "same image". The final topology also gives the universal property, now for maps that are constant on the classes.

::: theorem thm:spq-quotient-universal (Maps out of a quotient)
Let $f \colon X \to Y$ be a quotient map, and let $g \colon X \to Z$ be continuous and constant on each set $f^{-1}(y)$. Then there is exactly one map $h \colon Y \to Z$ with $h \circ f = g$, and $h$ is continuous. If $g$ is also a quotient map, and $g(x) = g(x')$ exactly when $f(x) = f(x')$, then $h$ is a homeomorphism.
:::

::: lean thm:spq-quotient-universal
:::

@exr:spq-quotient-universal proves the theorem. To use it we need ways to show that a map is a quotient map, and the next test covers many cases.

::: proposition prop:spq-closed-surjection (Open or closed surjections)
A continuous surjection $f \colon X \to Y$ that is an open map or a closed map is a quotient map.
:::

::: proof
Let $f^{-1}(V)$ be open. Since $f$ is surjective, $f(f^{-1}(V)) = V$. If $f$ is open, $V$ is open. If $f$ is closed, $f(X \setminus f^{-1}(V)) = Y \setminus V$ is closed, so again $V$ is open. The converse holds since $f$ is continuous.
:::

::: lean prop:spq-closed-surjection
:::

In N3 a continuous map from a compact metric space $K$ into a metric space is closed. A closed subset of $K$ is compact (@prop:cpt-closed-subset), its image is compact (@thm:mcont-compact-image), and compact sets are closed (@prop:cpt-closed-bounded). Chapter 5 proves the same for compact spaces in general.

::: proposition prop:spq-circle (The circle as a quotient)
Let $\sim$ on $[0, 1]$ glue $0$ to $1$ and nothing else. Then $[0, 1]/{\sim}$ is homeomorphic to the circle $S^1$.
:::

::: proof
The map $w(t) = (\cos 2\pi t, \sin 2\pi t)$ from $[0, 1]$ onto $S^1$ is continuous, and $w(t) = w(t')$ exactly when $t = t'$ or $\{ t, t' \} = \{ 0, 1 \}$. The interval $[0, 1]$ is compact (@thm:cpt-heine-borel), so $w$ is closed and thus a quotient map by @prop:spq-closed-surjection. Apply @thm:spq-quotient-universal to $q$ and $w$.
:::

The same proof works for the square. Let $\sim$ glue $(s, 0)$ to $(s, 1)$ and $(0, t)$ to $(1, t)$; then the four corners form one class. The map $(s, t) \mapsto (w(s), w(t))$ from $[0, 1]^2$ onto $S^1 \times S^1 \subseteq \mathbb{R}^4$ is continuous and closed, and it glues exactly these points. So $[0, 1]^2/{\sim}$ is homeomorphic to $S^1 \times S^1$. This is the torus $T^2$. The torus in space of @fig:spq-torus is another copy of it, by the same proof with the map of the figure.

::: figure fig:spq-torus {fig=g1-spq-torus width=0.95}
The torus in two steps. (a) Gluing the edges $a$ of the square rolls it into a tube, with the seam $a$ on top and the two ends $b$. (b) Gluing the two end circles bends the tube into the torus.
:::

Other gluings of the edges of a square give other surfaces, as in @fig:spq-gluing-words. We read the edges once round the square, and an edge word such as $a b a^{-1} b^{-1}$ records the gluing. A letter marks a pair of edges glued so that the arrows match, and the exponent $-1$ marks an arrow that points against the direction of reading. The word $a b a^{-1} b$ gives the Klein bottle and the word $a b a b$ gives the projective plane. If only two opposite edges are glued, with a flip, we get the Möbius band, shown in @fig:spq-mobius. It has one side and one edge.

::: figure fig:spq-gluing-words {fig=g1-spq-gluing-words width=1}
Four squares with their edge words, read from the lower left corner round the square. Edges with the same letter are glued so that the arrows match; grey edges stay free. (a) The torus, $a b a^{-1} b^{-1}$. (b) The Klein bottle, $a b a^{-1} b$. (c) The projective plane, $a b a b$. (d) The Möbius band.
:::

::: figure fig:spq-mobius {fig=g1-spq-mobius width=0.6}
The Möbius band in space. Its edge, drawn thick, is one circle that goes twice round before it closes. The thin circle runs along the middle of the band.
:::

The Möbius band and the torus sit in $\mathbb{R}^3$. The Klein bottle and the projective plane do not embed in $\mathbb{R}^3$, but the proof needs tools beyond this volume. Each of them embeds in $\mathbb{R}^4$.

A second kind of gluing collapses a whole set to a point. For $A \subseteq X$, the relation that puts all points of $A$ in one class, and each other point in a class of its own, gives the space $X/A$. The interval $[0, 1]/\{ 0, 1 \}$ is the circle of @prop:spq-circle. In the same way the closed disc $D^2$ with its boundary circle collapsed is the sphere: the map
$$ g(r \cos\theta, r \sin\theta) = (\sin \pi r \cos\theta, \sin \pi r \sin\theta, -\cos \pi r) $$
sends $D^2$ onto $S^2$, sends the boundary circle to the north pole, and is injective on the open disc. It is continuous and closed, so $D^2/S^1 \cong S^2$ (@fig:spq-collapse).

::: figure fig:spq-collapse {fig=g1-spq-collapse width=0.85}
(a) The closed disc $D^2$, with its boundary circle $S^1$ thick. (b) The map $g$ sends the circles about the centre to circles of latitude, and the whole boundary circle to the north pole $N$. So $D^2/S^1$ is the sphere.
:::

Quotients can be badly behaved. A quotient of $\mathbb{R}$ can have the indiscrete topology (@exr:spq-r-mod-q), and a product of two quotient maps need not be a quotient map. A subspace of a quotient need not have the quotient topology either. The universal property holds in each case, and the work lies in proving that a given map is a quotient map.

::: check chk:spq-quotients
1. Let $f \colon \mathbb{R} \to \{ 0, 1 \}$ send $x$ to $0$ if $x < 0$ and to $1$ if $x \ge 0$. Find the topology on $\{ 0, 1 \}$ that makes $f$ a quotient map.
2. Show that the projection $p_1 \colon X \times Y \to X$ is a quotient map when $Y$ is not empty.
3. Which space is $[0, 1]/[0, \tfrac12]$?
:::
