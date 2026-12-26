---
title: The classification of surfaces
---

This section proves that each closed surface is a sphere, a connected sum of tori or a connected sum of projective planes, and that no two of these are homeomorphic. The proof has three parts. Radó's theorem, which we state without proof, cuts the surface into triangles. The triangles paste into one polygon. Then cut and paste brings the word of the polygon to a normal form.

## Triangulations

::: theorem thm:cw-rado (Radó's theorem) {lean="none: the proof needs the Schoenflies theorem, which Mathlib does not have"}
Each closed surface $S$ is homeomorphic to the surface $X_W$ of a family $W$ of words of length $3$.
:::

The family $W$ is a *triangulation* of $S$: the surface is cut into finitely many triangles, and each edge of a triangle is glued to exactly one other edge. Radó proved the theorem in 1925 [@rado1925]. The proof is long, and it rests on the Schoenflies theorem: a simple closed curve in the plane bounds a closed disc. Moise gives a full proof [@moise1977], and Thomassen gives a shorter one with graph theory [@thomassen1992]. All the surfaces of this volume come with explicit words, so for them we never need the theorem.

The square $a b a^{-1} b^{-1}$ cut along one diagonal is already a family of two triangles, with one vertex. Radó's triangulations are stricter: two different edges have different pairs of ends, and two different triangles have different sets of vertices. @fig:cw-triangulation shows such a triangulation of the torus with only $7$ vertices. It has $V - E + F = 7 - 21 + 14 = 0$, the value of the torus square. Each of the $\binom{7}{2} = 21$ pairs of vertices is an edge. In fact no strict triangulation of the torus has fewer vertices. With $\chi = 0$, which @cor:cw-distinct-surfaces makes an invariant, and $3F = 2E$, we get $E = 3V$, and $E \le \binom{V}{2}$ forces $V \ge 7$.

::: figure fig:cw-triangulation {fig=g5-cw-triangulation width=0.6}
A triangulation of the torus with $7$ vertices, $21$ edges and $14$ triangles, drawn on the square $a b a^{-1} b^{-1}$. The vertices are $0, 1, \ldots, 6$, and the triangles are $\{ i, i + 1, i + 3 \}$ and $\{ i, i + 2, i + 3 \}$ for $i$ modulo $7$. Each pair of vertices is joined by an edge.
:::

::: lemma lem:cw-one-polygon (One polygon) {lean="none: the statement uses the surface of a word, which this library has not defined yet"}
Let $W$ be a family of words whose surface $X_W$ is connected. Then pasting gives one word $w$ with $X_w \cong X_W$ and $\chi(w) = \chi(W)$.
:::

::: proof
Let $W$ have $F \ge 2$ words. Suppose that no letter occurs in two different words. Then the polygons of one word form a set that the gluing never joins to the others. So $X_W$ is the disjoint union of two nonempty closed sets, the images of the two parts, which contradicts connectedness. Hence some letter $u$ occurs in two words. Replace one of them by its inverse, if needed, so that the words are $u X$ and $u^{-1} Y$ up to a cyclic shift. Paste them by part 1 of @lem:cw-cut-paste. This keeps $\chi$ and lowers $F$ by one. After $F - 1$ steps there is one word.
:::

## Reading a word

Two numbers of a word decide its surface: the Euler characteristic and the type. The first step is to compute them.

::: algorithm alg:cw-word (Reading a word)
1. input: a word $w$ of length $k$ in which each letter occurs twice
2. number the vertices $v_0, \ldots, v_{k-1}$, so that edge $i$ runs from $v_i$ to $v_{i+1}$, with indices modulo $k$
3. the arrow of edge $i$ starts at $v_i$ if its exponent is $+1$, and at $v_{i+1}$ if it is $-1$
4. for each letter with the edges $i$ and $j$, join the two starts of the arrows and the two ends, in a union-find structure
5. let $V$ be the number of classes, $E = k/2$ and $\chi = V - E + 1$
6. the word is orientable if no letter occurs twice with the same exponent
7. return $V$, $\chi$, the type, and the name: $S^2$ for $\chi = 2$, $M_g$ with $g = (2 - \chi)/2$, or $N_h$ with $h = 2 - \chi$
:::

The functions `Classes`, `Euler`, `Orientable` and `Classify` in `examples/G5/surfaces/surfaces.go` follow the algorithm. Their tests check the words of @sec:cw-surfaces: $a b a^{-1} b^{-1}$ is the torus with $\chi = 0$, $a b a b$ is $\mathbb{R}P^2$ with $\chi = 1$, and $a b a b^{-1}$ and $a a b b$ are the Klein bottle with $\chi = 0$. The last step of the algorithm, the name, is justified by the theorem below.

## The moves

The proof reduces a word by four moves. @lem:cw-twisted gave the first one. The other three follow.

::: lemma lem:cw-moves (Moves on a word) {lean="none: the statement uses the surface of a word, which this library has not defined yet"}
Let $A$, $P$, $Q$, $R$, $S$, $U$, $U_1$, $U_2$ stand for subwords, and let $c$ and $d$ be new letters.

1. Cancellation: if $A$ is not empty, then $X_{x x^{-1} A} \cong X_A$.
2. Handle: $X_{a P b Q a^{-1} R b^{-1} S} \cong X_{c d c^{-1} d^{-1} R Q P S}$.
3. Vertex move: let the word be $a b U$, with $a$ and $b$ different letters, so that the other edge of $a$ lies in $U$. If $U = U_1 a^{-1} U_2$, then $X_{a b U} \cong X_{b c^{-1} U_2 c U_1}$. If $U = U_1 a U_2$, then $X_{a b U} \cong X_{U_2 c U_1 c b^{-1}}$.
:::

::: proof
For part 1, take the polygon as the closed upper half-disc $H = \{ z \in \mathbb{C} : |z| \le 1, \ \operatorname{Im} z \ge 0 \}$. Put $x$ on the segment from $-1$ to $0$ and $x^{-1}$ on the segment from $0$ to $1$, so that both arrows point to $0$. Gluing the pair identifies $-s$ with $s$. Put the edges of $A$ on the semicircle. The map $z \mapsto z^2$ sends $H$ onto the closed unit disc $D^2$, and it glues exactly $-s$ with $s$. So, as in @lem:cw-recognize, $H$ with the pair glued is the disc $D^2$, whose boundary circle is the semicircle with its two ends joined. The two ends $-1$ and $1$ are glued in $X_{x x^{-1} A}$ as well, as the starts of the two arrows. So both surfaces are $D^2$ with the boundary word $A$ glued.

For part 2, cut along an arc $c$ from the start of $a$ to the end of $a^{-1}$. The pieces are $a P b Q a^{-1} c^{-1}$ and $c R b^{-1} S$. Paste them along $b$, which gives $Q a^{-1} c^{-1} a P S c R$. Now cut along an arc $d$ from the start of $c^{-1}$ to the end of $S$. The pieces are $c^{-1} a P S d^{-1}$ and $d c R Q a^{-1}$. Paste them along $a$, which gives $P S d^{-1} c^{-1} d c R Q$. A cyclic shift and the renaming of $d^{-1}$ as $c$ and of $c^{-1}$ as $d$ give the claim.

For part 3, cut along an arc $c$ from the start of $a$ to the end of $b$. The pieces are the triangle $a b c^{-1}$ and $c U$. In the first case paste them along $a$: the words $a \, b c^{-1}$ and $a^{-1} U_2 c U_1$ give $b c^{-1} U_2 c U_1$. In the second case replace the triangle by its inverse $c b^{-1} a^{-1}$ and paste along $a$: the words $a \, U_2 c U_1$ and $a^{-1} c b^{-1}$ give $U_2 c U_1 c b^{-1}$.
:::

The moves keep $\chi$, since cutting and pasting keep it. A cancellation removes one letter and one vertex class, the class of the corner between $x$ and $x^{-1}$. The moves also keep the type. A cancellation removes an untwisted pair. A handle move replaces the untwisted pairs $a$ and $b$ by the untwisted pairs $c$ and $d$, and it keeps the exponents of all other letters. The first vertex move replaces the untwisted pair $a$ by the untwisted pair $c$. The second one starts from the twisted pair $a$ and ends with the twisted pair $c$, so the word is not orientable before or after. The twisted move of @lem:cw-twisted has a twisted pair on both sides.

The vertex move changes the corners. Let $v$ be the vertex between $a$ and $b$, in the class $C$, and let $v'$ be the vertex after $b$, in a class $C' \neq C$. The corner at $v$ goes with the triangle, and pasting merges it with the corner at the other end of the other edge $a$, which is also in $C$. The triangle brings a new corner at $v'$ into the polygon. So the class $C$ loses one corner, the class $C'$ gains one, and the other classes keep theirs.

## The normal form

::: theorem thm:cw-classification (Classification of surfaces) {lean="none: the statement uses the surface of a word, which this library has not defined yet"}
Let $w$ be a word of a polygon. Then $X_w$ is homeomorphic to exactly one of the surfaces $S^2$, $M_g$ for $g \ge 1$, and $N_h$ for $h \ge 1$. If $w$ is orientable, it is $S^2$ for $\chi(w) = 2$ and $M_g$ for $\chi(w) = 2 - 2g$. If $w$ is not orientable, it is $N_h$ for $\chi(w) = 2 - h$.
:::

::: proof
We change $w$ by the moves of @lem:cw-moves and @lem:cw-twisted. They keep the surface, the type and $\chi$. So it is enough to reach a word of the list.

Step 1. Cancel pairs $x x^{-1}$ of neighbours, cyclically, while the word has length at least $4$. If the word becomes $x x^{-1}$, then $X_w \cong S^2$, and we stop.

Step 2. Let $V \ge 2$. A vertex class with one corner $v$ means that the two edges at $v$ are $x$ and $x^{-1}$. Indeed, by the proof of @prop:cw-word-surface, the edge that arrives at $v$ is glued to the edge that leaves $v$, with $v$ to $v$. So by step 1 each class has at least two corners. Choose a class $C$ that does not contain all vertices. Some vertex $v$ of $C$ is followed by a vertex $v'$ outside $C$. Let $a$ and $b$ be the edges before and after $v$. They are different letters: $a = b^{-1}$ would allow a cancellation, and $a = b$ would put $v$ and $v'$ into one class. Apply a vertex move. The class $C$ loses one corner, so after finitely many moves it has one corner, and a cancellation removes it. If the word is or becomes $x x^{-1}$, then $X_w \cong S^2$, and we stop, as in step 1. Otherwise $V$ drops by one. Repeat until $V = 1$. Then no cancellation is possible, since it would need a class with one corner.

Step 3. Let $x$ be a twisted pair whose two edges are not neighbours. Apply @lem:cw-twisted. It makes the block $y y$, and each earlier block $z z$ lies inside $A$ or inside $B$, so it stays a block, perhaps as $z^{-1} z^{-1}$. The move keeps $\chi$ and $E$, so $V$ stays $1$. Repeat until all twisted pairs are blocks.

Step 4. Let $a$ be an untwisted pair that is not part of a block $c d c^{-1} d^{-1}$. Write the word as $a P a^{-1} Q$. Some untwisted pair $b$ outside the blocks has one edge in $P$ and one in $Q$. If not, each letter of $P$ has both edges in $P$, since blocks never contain $a$. Then the vertices from the end of $a$ to the start of $a^{-1}$ are glued only among themselves, by the edges of $P$ and by the pair $a$. So they form a class without the start of $a$, against $V = 1$. Apply the handle move to $a$ and $b$. It makes a block $c d c^{-1} d^{-1}$, and the earlier blocks lie inside $P$, $Q$, $R$ or $S$, so they stay blocks. Repeat until all pairs are in blocks.

Step 5. Now the word is a cyclic list of blocks $x x$ and $c d c^{-1} d^{-1}$. If both kinds occur, then some twisted block stands next to a block of the second kind. Replace the word by its inverse if needed, so that the word is $x x a b a^{-1} b^{-1} R$ up to a cyclic shift. The four moves of the proof of @prop:cw-three-crosscaps give a word with three twisted blocks and $R$ or $R^{-1}$, again a list of blocks. So the number of blocks of the second kind drops by one. Repeat until only one kind is left.

Now the word is a list of $g$ blocks $c d c^{-1} d^{-1}$, which is $M_g$ after renaming, or a list of $h$ blocks $x x$, which is $N_h$. The value $\chi = 2 - 2g$ or $\chi = 2 - h$ fixes $g$ or $h$. Finally, no two surfaces of the list are homeomorphic, by @cor:svk-abelianization-distinguishes.
:::

@fig:cw-surface-list draws the first surfaces of the list.

::: figure fig:cw-surface-list {fig=g5-cw-surface-list width=1}
The surfaces of the list. (a) The sphere $S^2$, word $a a^{-1}$. (b) The torus $M_1$, word $a b a^{-1} b^{-1}$. (c) The surface $M_2$ of genus $2$. (d) The projective plane $N_1$, word $a a$, drawn as a disc with antipodal boundary points glued. (e) The Klein bottle $N_2$, word $a b a b^{-1}$, drawn as a tube that passes through itself, which no embedding in $\mathbb{R}^3$ can avoid.
:::

The proof is an algorithm, which `NormalForm` in `examples/G5/surfaces/surfaces.go` carries out.

::: algorithm alg:cw-normal-form (Normal form of a word)
1. input: a word $w$ of a polygon
2. while a pair $x x^{-1}$ of neighbours exists and the length is at least $4$, cancel it
3. if the length is $2$ and the word is $x x^{-1}$, return $S^2$
4. while $V \ge 2$, apply a vertex move to a corner of a class with the fewest corners, and cancel again
5. while a twisted pair is not a block, apply the twisted move
6. while an untwisted pair is not in a block, apply the handle move with a pair that separates it
7. while a twisted block stands next to a handle block, replace them by three twisted blocks
8. return the word, renamed to $a_1 b_1 a_1^{-1} b_1^{-1} \cdots$ or to $a_1 a_1 a_2 a_2 \cdots$
:::

The tests run the algorithm on all $1680$ words with $4$ pairs whose letters first occur in alphabetical order with exponent $+1$. They check that each result has the normal form, and that each step keeps the name of @alg:cw-word. For example, the hexagon $a b c b a c$ is $N_3$. In it all three pairs are twisted, and step 5 turns it into $x x y y z z$.

Each step lowers a measure. The vertex moves lower the number of corners in the chosen class, the twisted and handle moves raise the number of blocks, and step 7 lowers the number of handle blocks. So the algorithm stops.

## The surfaces differ

With Radó's theorem, @thm:cw-classification gives the **classification theorem for surfaces**, @cor:cw-distinct-surfaces below. It turns the type and the Euler characteristic into properties of the surface, not of the word.

::: proposition prop:cw-surface-groups (The groups of the surfaces) {lean="none: the statement uses the surface of a word, which this library has not defined yet"}
Let $w$ be a word of a polygon. The group $\pi_1(X_w)$ has a presentation with $2 - \chi(w)$ generators and one relation. Its abelianization is $\mathbb{Z}^{2 - \chi(w)}$ if $w$ is orientable, and $\mathbb{Z}^{1 - \chi(w)} \oplus \mathbb{Z}/2$ if not.
:::

::: proof
By @prop:cw-word-surface, $X_w$ is a CW complex with $V$ vertices, $E$ edges and one $2$-cell. A maximal tree of the $1$-skeleton has $V - 1$ edges. So @prop:cw-presentation gives $E - V + 1 = 2 - \chi(w)$ generators and one relation. For the abelianization, @thm:cw-classification identifies $X_w$ with $S^2$, $M_g$ or $N_h$. By @cor:svk-abelianization-distinguishes the abelianizations are $0$, $\mathbb{Z}^{2g}$ and $\mathbb{Z}^{h-1} \oplus \mathbb{Z}/2$. With $\chi = 2$, $2 - 2g$ and $2 - h$ these are the stated groups.
:::

::: corollary cor:cw-distinct-surfaces (Closed surfaces are determined by two invariants) {lean="none: the proof needs the classification of surfaces, which this library has not stated yet"}
Each closed surface $S$ is homeomorphic to exactly one of $S^2$, $M_g$ and $N_h$. For two closed surfaces $S$ and $S'$ the following are equivalent.

1. $S$ and $S'$ are homeomorphic.
2. $S$ and $S'$ have the same homotopy type.
3. $\pi_1(S)$ and $\pi_1(S')$ have isomorphic abelianizations.
4. Words of $S$ and $S'$ have the same type and the same Euler characteristic.
:::

::: proof
By @thm:cw-rado and @lem:cw-one-polygon, $S$ is homeomorphic to $X_w$ for one word $w$, and @thm:cw-classification places it in the list. Homeomorphic spaces have the same homotopy type, so 1 implies 2, and 2 implies 3 by @thm:fgrp-homotopy-invariance. By @prop:cw-surface-groups the abelianization gives the type, from the torsion part, and $\chi$, from the rank. So 3 implies 4. By @thm:cw-classification the type and $\chi$ give the name in the list, so 4 implies 1.
:::

So the Euler characteristic $\chi(S)$ of a closed surface is well defined: every word, and every triangulation, of $S$ gives the same number. A closed surface is called *orientable* if it is homeomorphic to $S^2$ or to some $M_g$. For $S \cong M_g$ the number $g$ is the *genus* of $S$, with genus $0$ for $S^2$, and $\chi(S) = 2 - 2g$. For $S \cong N_h$ the number $h$ is the number of cross-caps, and $\chi(S) = 2 - h$. For example, $T^2 \# \mathbb{R}P^2$ is not orientable and has $\chi = -1$, so it is $N_3$, as @prop:cw-three-crosscaps found by moves. By @prop:cw-sum-words, $M_g \# M_{g'} \cong M_{g + g'}$ and $N_h \# N_{h'} \cong N_{h + h'}$, and @exr:cw-handle-crosscap shows $M_g \# N_h \cong N_{2g + h}$. In each case $\chi(S \# S') = \chi(S) + \chi(S') - 2$.

::: check chk:cw-classification
1. Find the surface of the word $a b c a^{-1} b^{-1} c^{-1}$ with @alg:cw-word, and then by moves.
2. Which surface is $M_2 \# \mathbb{R}P^2$? Which surface is $N_3 \# T^2$?
3. A closed surface has the group with abelianization $\mathbb{Z}^3 \oplus \mathbb{Z}/2$. Which surface is it, and what is its Euler characteristic?
:::
