---
title: The face lattice
---

## Faces in order

Let $T = \operatorname{conv}\{a, b, c\}$ be a triangle. Its faces are $\varnothing$, the three vertices, the three edges and $T$, so $T$ has $8$ faces. Order them by inclusion. Then $\varnothing$ is below all faces, $T$ is above all faces, and the vertex $\{a\}$ lies below the edges $[a, b]$ and $[a, c]$ and not below $[b, c]$. The square pyramid
$$ P = \operatorname{conv}\{(\pm 1, \pm 1, 0), (0, 0, 1)\} $$
has $f = (5, 8, 5)$, so it has $1 + 5 + 8 + 5 + 1 = 20$ faces. @fig:fltc-lattice draws them in rows by dimension, with a line from each face to each face of the next row that contains it.

A *partially ordered set* is a set with a relation $\le$ that is reflexive, antisymmetric and transitive. It is a *lattice* if each two elements $x, y$ have a least upper bound $x \vee y$, the join, and a greatest lower bound $x \wedge y$, the meet. Inclusion of sets is such a relation, and the next definition uses it.

::: definition def:fltc-face-lattice (Face lattice) {lean="none: Mathlib has no faces of polytopes"}
Let $P$ be a polytope. The **face lattice** $L(P)$ is the set of all faces of $P$, with $\varnothing$ and $P$, ordered by inclusion. For faces $F \subseteq G$ the *interval* $[F, G]$ is the set of the faces $H$ with $F \subseteq H \subseteq G$. Its *length* is $\dim G - \dim F$.
:::

::: figure fig:fltc-lattice {fig=g26-fltc-lattice width=0.9}
The face lattice of the square pyramid with the apex $5$ over the square $1234$. The rows hold the faces of dimension $-1$, $0$, $1$, $2$ and $3$, with $1$, $5$, $8$, $5$ and $1$ elements. A line joins two faces of next rows if one contains the other. The marked interval from the apex to the pyramid has $10$ elements, as the face lattice of a square has.
:::

The faces of a face are the faces that lie in it. We use this fact many times.

::: lemma lem:fltc-faces-of-face (Faces of a face) {lean="none: Mathlib has no faces of polytopes"}
Let $G$ be a face of a polytope $P$. A set $H \subseteq G$ is a face of $G$ if and only if it is a face of $P$. So $L(G) = [\varnothing, G]$.
:::

::: proof
A face of $G$ is a face of $P$ by @prop:pltp-faces, part 5. Conversely, let $H \subseteq G$ be a face of $P$. If $H = \varnothing$, it is a face of $G$. If $H \ne \varnothing$, then $H = F(P, u)$ for some $u$. Since $G \subseteq P$, we have $h_G(u) \le h_P(u)$. The points of $H$ lie in $G$ and have $\langle x, u \rangle = h_P(u)$, so $h_G(u) = h_P(u)$. Then $F(G, u) = G \cap F(P, u) = H$, and $H$ is a face of $G$.
:::

## The lattice theorem

The pyramid shows the main features. The faces fall into rows by dimension, and each step of inclusion between next rows adds exactly one to the dimension. Each interval of length $2$ looks like a diamond, with two faces in the middle. The next theorem states these facts for all polytopes.

::: theorem thm:fltc-lattice (The face lattice) {lean="none: Mathlib has no faces of polytopes"}
Let $P$ be a nonempty polytope of dimension $d$.

1. $L(P)$ is a finite lattice. The meet of two faces is $F \wedge G = F \cap G$, and the join $F \vee G$ is the intersection of all faces that contain $F \cup G$. It is the least face that holds $F$ and $G$.
2. If $F \subsetneq G$ are faces, then $\dim F < \dim G$. If $F \subseteq G$ and $\dim G - \dim F \ge 2$, then some face $H$ has $F \subsetneq H \subsetneq G$.
3. So each chain $\varnothing = F_{-1} \subsetneq F_0 \subsetneq \dots \subsetneq F_d = P$ of faces that no face can lengthen has $\dim F_i = i$ for each $i$.
4. Each interval $[F, G]$ of length $2$ has exactly four elements: $F$, $G$ and two faces of dimension $\dim F + 1$.
:::

::: proof

1. By @prop:pltp-faces, part 1, $L(P)$ is finite. By part 5, $F \cap G$ is a face, and it is the largest face below $F$ and $G$. The faces that contain $F \cup G$ include $P$, and there are finitely many of them. Their intersection is a face by part 5. It contains $F$ and $G$, and it lies in each face that contains both, so it is the least such face.
2. Let $F \subsetneq G$. By @lem:fltc-faces-of-face, $F$ is a proper face of the polytope $G$, so $\dim F < \dim G$ by @prop:pltp-faces, part 3. Now let $\dim G - \dim F \ge 2$. Then $\dim G \ge 1$. If $F = \varnothing$, then $G$ has a vertex $v$ by @prop:pltp-faces, part 4, and $H = \{v\}$ has $\varnothing \subsetneq H \subsetneq G$. If $F \ne \varnothing$, then $F$ is a proper face of $G$. By @thm:pltp-facets, part 3, applied to $G$, it is the intersection of the facets of $G$ that contain it. Since $F \ne G$, at least one facet $H$ of $G$ contains $F$. Then $\dim H = \dim G - 1 > \dim F$, so $F \subsetneq H \subsetneq G$, and $H$ is a face of $P$ by @lem:fltc-faces-of-face.
3. By part 2 the dimensions increase strictly along the chain, from $-1$ to $d$. If a step $F_{i-1} \subsetneq F_i$ raised the dimension by $2$ or more, part 2 would give a face between them, and the chain would not be maximal. So each step raises the dimension by exactly $1$.
4. Let $\dim G - \dim F = 2$. Then $F$ is a ridge of the polytope $G$, which has dimension $\dim G \ge 1$. By part 2 the faces strictly between $F$ and $G$ have dimension $\dim G - 1$, so they are the facets of $G$ that contain $F$. By @prop:pltp-ridge, applied to $G$, there are exactly two of them.
:::

Part 4 has two special forms. If $F = \varnothing$ and $G$ is an edge, then $G$ has exactly two vertices. If $F = \{v\}$ is a vertex and $G$ is a face of dimension $2$, then $v$ lies on exactly two edges of the polygon $G$. In dimension $3$ the interval $[E, P]$ of an edge $E$ says that each edge lies on exactly two facets.

In the language of ordered sets, part 3 says that $L(P)$ is *graded*: the function $\dim F + 1$ counts the steps of each maximal chain from $\varnothing$ to $F$. The polar polytope turns the lattice upside down. If $0 \in \operatorname{int} P$, then $F \mapsto \widehat{F}$ is a bijection from $L(P)$ onto $L(P^\circ)$ that reverses inclusion, by @prop:pltp-polar-faces. The face lattice of the octahedron is the face lattice of the cube read from the top down.

## Each interval is a face lattice

In the pyramid, the interval $[\{5\}, P]$ from the apex to the top holds the apex, the $4$ edges at the apex, the $4$ triangles and $P$. These $10$ faces are ordered as the faces $\varnothing$, the $4$ vertices, the $4$ edges and the square itself. In the cube, the interval from a vertex to the cube has $1 + 3 + 3 + 1 = 8$ elements, ordered as the faces of a triangle. The next result says that each interval is the face lattice of some polytope.

::: proposition prop:fltc-intervals (Intervals are face lattices) {lean="none: Mathlib has no faces of polytopes"}
Let $F \subseteq G$ be faces of a polytope $P$. There is a polytope $Q$ of dimension $\dim G - \dim F - 1$ and a bijection from $[F, G]$ onto $L(Q)$ that preserves inclusion in both directions.
:::

::: proof
We use polarity twice. If $F = G$, take $Q = \varnothing$, which has dimension $-1$ and $L(\varnothing) = \{\varnothing\}$. If $F = \varnothing$, take $Q = G$, by @lem:fltc-faces-of-face. Now let $\varnothing \ne F \subsetneq G$ and $e = \dim G$, so $e \ge 1$.

An affine bijection from $\operatorname{aff} G$ onto $\mathbb{R}^e$ preserves faces, inclusions and dimensions, as in @sec:pltp-faces. So we may take $G \subseteq \mathbb{R}^e$ with $0 \in \operatorname{int} G$, by @prop:cvxh-relative-interior and a translation. By @lem:fltc-faces-of-face the interval $[F, G]$ in $L(P)$ is the interval $[F, G]$ in $L(G)$. By @prop:pltp-polar-faces the map $H \mapsto \widehat{H}$ sends it onto the interval $[\widehat{G}, \widehat{F}] = [\varnothing, \widehat{F}]$ in $L(G^\circ)$, and it reverses inclusion. Here $\widehat{F}$ is a face of $G^\circ$ with $\dim \widehat{F} = e - 1 - \dim F = \dim G - \dim F - 1 =: r$, and $r \ge 0$. By @lem:fltc-faces-of-face, $[\varnothing, \widehat{F}] = L(\widehat{F})$.

So $[F, G]$ is $L(\widehat{F})$ upside down. If $r = 0$, then $\widehat{F}$ is a point, $L(\widehat{F})$ is a chain of two elements, and it is its own reverse, so $Q = \widehat{F}$ works. If $r \ge 1$, move $\widehat{F}$ into $\mathbb{R}^r$ with $0$ in its interior, as above. By @prop:pltp-polar-faces, $L(\widehat{F})$ upside down is $L(\widehat{F}^{\,\circ})$. So $Q = \widehat{F}^{\,\circ}$ has dimension $r$, and the composite of the two reversing bijections preserves inclusion.
:::

For a vertex $v$ of $P$ the polytope $Q$ of @prop:fltc-intervals for $[\{v\}, P]$ is a *vertex figure* of $P$ at $v$. It has dimension $d - 1$. Its vertices match the edges of $P$ at $v$, and its facets match the facets of $P$ that contain $v$. For the cube a vertex figure is a triangle, and for the apex of the square pyramid it is a square. Since $L(Q)$ is graded, @thm:fltc-lattice applies to each interval as well.

Two polytopes $P$ and $P'$ are *combinatorially equivalent* if there is a bijection from $L(P)$ onto $L(P')$ that preserves inclusion in both directions. Such a bijection preserves dimensions, by part 3 of @thm:fltc-lattice, so equivalent polytopes have the same f-vector. A square and a trapezoid are equivalent, and a square and a triangle are not.

::: check chk:fltc-lattice

1. How many elements has the face lattice of a square, and how many intervals of length $2$ does it have?
2. In the cube $[0, 1]^3$, list the elements of the interval $[\{0\}, G]$ for the face $G = \{x : x_3 = 0\}$.
3. Let $E$ be an edge of the cube. What is the dimension of the polytope $Q$ of @prop:fltc-intervals for $[E, [0, 1]^3]$, and what is $Q$?
:::
