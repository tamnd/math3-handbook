---
title: Solutions
---

## Check yourself

::: answer chk:cw-examples
1. Take the three cube roots of $1$ as the $0$-cells. The three open arcs between them are the $1$-cells, so three $1$-cells are needed. The alternating count is $3 - 3 = 0$.
2. For $x = \frac12$ the formula gives $h(\frac12) = (\sin(\pi / 2), \cos(\pi / 2)) = (1, 0)$. The north pole $(0, 1)$ is $h(0)$, and the two ends $\pm 1$ of $D^1$ go to the south pole $(0, -1)$.
3. With the ends at the two points, the result is an arc, homeomorphic to $I$. With both ends at one point $p$, the result is a circle through $p$, together with the other point as an isolated point.
:::

::: answer chk:cw-complexes
1. Let the vertices be $v_0$, $v_1$, $v_2$ and the closed edges $E_{01}$, $E_{12}$, $E_{20}$. A subcomplex that contains an open edge contains its two ends. The connected subcomplexes are the three vertices, the three closed edges, the three unions of two closed edges, and the whole circle. These are $10$ subcomplexes.
2. The closure of $e$ in $\mathbb{R}P^2$ is $\mathbb{R}P^1$, which also contains the $0$-cell $\mathbb{R}P^0$. So $e$ is not closed. The smallest subcomplex that contains $e$ is $\mathbb{R}P^1 = e^0 \cup e$.
3. $g(\frac12, 0) = [\frac12, 0, \frac{\sqrt{3}}{2}]$, the line through the origin and the point $(1, 0, \sqrt{3})$.
:::

::: answer chk:cw-properties
1. The vertices $0$, $1$, $2$ and the open edges $(-1, 0)$, $(0, 1)$, $(1, 2)$, $(2, 3)$. These are $7$ cells, a finite number, as @thm:cw-compact-finite says.
2. $A$ is homeomorphic to $I$, so it is contractible. The quotient $X/A$ has one vertex, the image of $A$, and one edge, so it is a circle. The proposition says that the quotient map $X \to X/A$ is a homotopy equivalence.
3. $s(e_1) = e_2$, so $F(e_1, \frac12) = (\frac12 e_1 + \frac12 e_2) / |\frac12 e_1 + \frac12 e_2| = (e_1 + e_2)/\sqrt{2}$.
:::

::: answer chk:cw-fundamental-group
1. The tree is the one vertex, so @prop:cw-presentation gives $\langle a, b, c \mid a b c, a c b \rangle$. The first relation gives $c = b^{-1} a^{-1}$. Then the second becomes $a b^{-1} a^{-1} b = 1$, so $a$ and $b$ commute. The group is $\langle a, b \mid a b a^{-1} b^{-1} \rangle \cong \mathbb{Z}^2$, which is abelian.
2. The structure has one $0$-cell and one $n$-cell. For $n \ge 3$ the $2$-skeleton is one point, which is simply connected, and @thm:cw-two-skeleton gives $\pi_1(S^n) = 1$. For $n = 2$ there are no $1$-cells, so @prop:cw-presentation gives a presentation with no generators, and the group is trivial.
3. The edges outside the new tree are $h_{10}$, $h_{11}$, $u_{01}$, $u_{10}$ and $u_{11}$. These five are the generators.
:::

::: answer chk:cw-surfaces
1. The word $a b c a^{-1} b^{-1} c^{-1}$ has $V = 2$ and $\chi = 2 - 3 + 1 = 0$, and it is orientable. The word $a b c a b c$ has $V = 3$ and $\chi = 3 - 3 + 1 = 1$, and it is not orientable.
2. Here $A = b$ and $B = b$, so the lemma gives $y y b b^{-1}$. By @prop:cw-sum-words this is $X_{y y} \# X_{b b^{-1}} \cong \mathbb{R}P^2 \# S^2$. The sphere minus an open disc is a closed disc, so the connected sum with $S^2$ gives $\mathbb{R}P^2$ again.
3. By @prop:cw-sum-words the word is $a b a^{-1} b^{-1} c d c^{-1} d^{-1} e e$. All its vertices lie in one class, so $\chi = 1 - 5 + 1 = -3$.
:::

::: answer chk:cw-classification
1. @chk:cw-surfaces found $V = 2$ and $\chi = 0$, and the word is orientable, so it is the torus $M_1$. By moves, apply the handle move of @lem:cw-moves to $a$ and $b$, with $P$ and $R$ empty, $Q = c$ and $S = c^{-1}$. With the new letters $e$ and $f$ the result is $e f e^{-1} f^{-1} c c^{-1}$. Cancel $c c^{-1}$ to get $e f e^{-1} f^{-1}$, the torus.
2. $M_2 \# \mathbb{R}P^2$ is not orientable and has $\chi = -2 + 1 - 2 = -3$, so it is $N_5$. $N_3 \# T^2$ has $\chi = -1 + 0 - 2 = -3$ and is not orientable, so it is also $N_5$.
3. The torsion $\mathbb{Z}/2$ shows that the surface is not orientable, by @prop:cw-surface-groups. Then $1 - \chi = 3$, so $\chi = -2$ and the surface is $N_4$.
:::

## Exercises

::: solution exr:cw-product-cells
The product cells are the products of a cell of the first circle and a cell of the second. There are $m n$ products of two vertices, $m n + m n = 2 m n$ products of a vertex and an edge, and $m n$ products of two edges. The alternating count is $m n - 2 m n + m n = 0$. The structure of @fig:cw-skeleta, with $4$, $8$ and $4$ cells, has $m = n = 2$.
:::

::: solution exr:cw-genus-two-word
By @prop:cw-sum-words, $M_2 \cong X_w$ for $w = a b a^{-1} b^{-1} c d c^{-1} d^{-1}$. Number the vertices $v_0, \ldots, v_7$. The letter $a$ glues $v_0$ to $v_3$ and $v_1$ to $v_2$. The letter $b$ glues $v_1$ to $v_4$ and $v_2$ to $v_3$. The letter $c$ glues $v_4$ to $v_7$ and $v_5$ to $v_6$, and $d$ glues $v_5$ to $v_0$ and $v_6$ to $v_7$. So all eight vertices lie in one class, and $\chi = 1 - 4 + 1 = -2$. The maximal tree is the one vertex, so
$$ \pi_1(M_2) \cong \langle a, b, c, d \mid a b a^{-1} b^{-1} c d c^{-1} d^{-1} \rangle . $$
:::

::: solution exr:cw-rp2-cells
The $0$-cell is the line $[1, 0, 0]$. The $1$-cell is the set of lines $[x_1, x_2, 0]$ with $x_2 \neq 0$, the lines in the plane $x_3 = 0$ other than the first one. The $2$-cell is the set of lines $[x_1, x_2, x_3]$ with $x_3 \neq 0$. The attaching map is the quotient map $(\cos \theta, \sin \theta) \mapsto [\cos \theta, \sin \theta]$, which becomes $e^{i \theta} \mapsto e^{2 i \theta}$, that is $z \mapsto z^2$. The $1$-skeleton is a circle with one vertex and one edge $a$, and the attaching loop runs round it twice. So $\pi_1(\mathbb{R}P^2) \cong \langle a \mid a^2 \rangle \cong \mathbb{Z}/2$.
:::

::: solution exr:cw-lean-closed-cell
The lemma `isCompact_closedCell` of Mathlib is the statement.

```lean
example {X : Type*} [TopologicalSpace X] (C : Set X) [CWComplex C] (n : ℕ) (i : cell C n) :
    IsCompact (closedCell n i) := by
  exact isCompact_closedCell
```

A proof by hand uses that the closed cell is the image of a closed ball under the characteristic map, which is continuous on it: `(isCompact_closedBall _ _).image_of_continuousOn (continuousOn n i)`.
:::

::: solution exr:cw-sphere-word
For $|x| < 1$ we have $\rho > 0$, and $f$ is continuous there. Near $(\pm 1, 0)$, the distance from $f(x, y)$ to $(\pm 1, 0, 0)$ is at most $|x \mp 1| + \rho$, which tends to $0$. So $f$ is continuous. Since $x^2 + \rho^2 = 1$, $f$ maps into $S^2$. For a point $(x, u, v)$ of $S^2$ with $|x| < 1$, write $(u, v) = \rho (\cos \varphi, \sin \varphi)$ with $-\pi \le \varphi \le \pi$. Then $y = \rho \varphi / \pi$ satisfies $|y| \le \rho$, so $(x, y) \in D^2$ and $f(x, y) = (x, u, v)$. So $f$ is onto. The first coordinate of $f$ is $x$, and for fixed $x$ the map $y \mapsto \varphi = \pi y / \rho$ is injective on $[-\rho, \rho]$. Its two ends $\varphi = \pm \pi$ give the same point. These ends are the points $(x, \pm \rho) = z, \bar{z}$ of $S^1$. So $f$ glues exactly $z$ to $\bar{z}$, and @lem:cw-recognize gives $X_{a a^{-1}} \cong S^2$.
:::

::: solution exr:cw-cpn-cells
Replacing $(z_0, z_1)$ by $(\lambda z_0, \lambda z_1)$ multiplies the numerator and the denominator by $|\lambda|^2$, so the map is well defined. It is continuous, since it comes from a continuous map on $\mathbb{C}^2 \setminus \{ 0 \}$. It maps into $S^2$, since
$$ |2 z_0 \bar{z}_1|^2 + (|z_0|^2 - |z_1|^2)^2 = (|z_0|^2 + |z_1|^2)^2 . $$
Take representatives with $|z_0|^2 + |z_1|^2 = 1$. A point $(w, t)$ of $S^2$ forces $|z_0|^2 = (1 + t)/2$, $|z_1|^2 = (1 - t)/2$ and $z_0 \bar{z}_1 = w / 2$. For $t = -1$ the only point is $[0, 1]$. For $t > -1$, multiply by a unit so that $z_0 > 0$. Then $z_0 = \sqrt{(1 + t)/2}$ and $z_1 = \bar{w} / (2 z_0)$, and these values satisfy the three equations since $|w|^2 = 1 - t^2$. So the map is bijective. A continuous bijection from the compact space $\mathbb{C}P^1$ onto the Hausdorff space $S^2$ is a homeomorphism. The attaching map of the $4$-cell is the quotient map $S^3 \to \mathbb{C}P^1$ followed by this homeomorphism:
$$ (z_0, z_1) \mapsto \bigl( 2 z_0 \bar{z}_1, \ |z_0|^2 - |z_1|^2 \bigr) . $$
It is onto, since the quotient map and the homeomorphism are onto.
:::

::: solution exr:cw-s-infinity
1. The image of a loop $\gamma \colon I \to S^\infty$ is compact. By @thm:cw-compact-finite it meets only finitely many open cells, so it lies in a finite skeleton, which is some $S^n$. Then $\gamma$ also lies in $S^{n+1}$, and it is null-homotopic there by @prop:fgrp-sphere. The homotopy is also a homotopy in $S^\infty$. Two points lie in a common $S^n$ with $n \ge 1$, so $S^\infty$ is also path-connected.
2. Let $x_k$ be the first nonzero coordinate of $x$. The coordinate $k$ of $O(x)$ is $0$ for odd $k$, and $x_{k/2} = 0$ for even $k$, since $k/2 < k$. So the coordinate $k$ of $(1 - t) x + t O(x)$ is $(1 - t) x_k$, which is nonzero for $t < 1$. For $t = 1$ the vector is $O(x)$, a unit vector. The first coordinate of $O(x)$ is $0$, so $O(x)$ is orthogonal to $e_1$. Hence $|\cos(\pi t / 2) O(x) + \sin(\pi t / 2) e_1|^2 = \cos^2(\pi t / 2) + \sin^2(\pi t / 2) = 1$.
3. Let $F'(x, t)$ be the first vector of part 2 divided by its length, and let $G'(x, t) = \cos(\pi t / 2) O(x) + \sin(\pi t / 2) e_1$. Then $F'$ is a homotopy from the identity to $O$, and $G'$ is a homotopy from $O$ to the constant map at $e_1$. On $S^n \times I$ both formulas are continuous maps into $S^{2n+1}$, followed by the inclusion of $S^{2n+1}$ into $S^\infty$. The sphere is $S^{2n+1}$ because $O$ moves the coordinate $n + 1$ to the place $2n + 2$. By condition 3 of @def:cw-complex and @lem:htpy-quotient-product they are continuous on $S^\infty \times I$, as in the proof of @prop:cw-s-infinity. Joined, they contract $S^\infty$.
:::

::: solution exr:cw-name-words
The word $a b c d a^{-1} b^{-1} c^{-1} d^{-1}$ has one vertex class, so $\chi = 1 - 4 + 1 = -2$. It is orientable, so it is $M_2$. The word $a b c a^{-1} c b$ has $V = 2$, so $\chi = 2 - 3 + 1 = 0$. The pairs $b$ and $c$ are twisted, so it is $N_2$, the Klein bottle. The word $a b a c b c$ has one vertex class, so $\chi = 1 - 3 + 1 = -1$. All three pairs are twisted, so it is $N_3$. `Classify` returns `M_2`, `N_2` and `N_3`.
:::

::: solution exr:cw-rpn-subcomplexes
The closure of the $k$-cell of $\mathbb{R}P^n$ is $\mathbb{R}P^k$, which contains all cells of dimension at most $k$. So a subcomplex whose highest cell has dimension $k$ is $\mathbb{R}P^k$. The subcomplexes are $\emptyset, \mathbb{R}P^0, \ldots, \mathbb{R}P^n$, which are $n + 2$ sets. On $S^n$ the closures of the two $k$-cells are the two closed hemispheres $D^k_+$ and $D^k_-$ of $S^k$, and each contains $S^{k-1}$. So a subcomplex whose highest cell has dimension $k$ is $D^k_+$, $D^k_-$ or $S^k$. With the empty set, $S^n$ has $1 + 3 (n + 1) = 3 n + 4$ subcomplexes.
:::

::: solution exr:cw-compute-words
1. The program prints these steps. For $a b c d a^{-1} b^{-1} c^{-1} d^{-1}$: one handle move to `efEFcdCD`, and the normal form $M_2$. For $a b c a^{-1} c b$: two vertex moves and one cancellation, ending at `ddee`, which is renamed to `aabb`, that is $N_2$. For $a b a c b c$: two twisted moves, ending at `aabbcc`, that is $N_3$. For $a b a^{-1} c b^{-1} c^{-1}$: one vertex move to `aDBdbA`, one cancellation to `DBdb`, and the torus `abAB`.
2. For $n = 1$: $S^2$ once and $N_1$ once. For $n = 2$: $S^2$ twice, $M_1$ once, $N_1$ five times and $N_2$ four times. For $n = 3$: $S^2$ five times, $M_1$ ten times, $N_1$ $22$ times, $N_2$ $42$ times and $N_3$ $41$ times. For $n = 4$: $S^2$ $14$ times, $M_1$ $70$ times, $M_2$ $21$ times, $N_1$ $93$ times, $N_2$ $304$ times, $N_3$ $690$ times and $N_4$ $488$ times. The total for $n = 4$ is $1680$.
3. In an orientable word in which no two pairs cross, an innermost pair stands as neighbours $x x^{-1}$. Cancel it and use induction: the word becomes $a a^{-1}$, which is $S^2$. Conversely, a word with a twisted pair is not orientable. If two untwisted pairs cross, the handle move gives $c d c^{-1} d^{-1} u$. If $u$ is empty, this is the torus. If not, it is $T^2 \# X_u$ by @prop:cw-sum-words. Each word has $\chi \le 2$, since its $1$-skeleton is a connected graph with $V \le E + 1$. So $\chi \le 2 - 2 = 0$, and the surface is not $S^2$. The words with no crossing pairs match $2n$ points round a circle by chords that do not cross. The first point is matched to a point that splits the rest into two such matchings, so their number $C_n$ satisfies $C_n = \sum_{i=0}^{n-1} C_i C_{n-1-i}$. This gives $1, 2, 5, 14$, the Catalan numbers.
:::

::: solution exr:cw-earring
Two different circles $C_m$ and $C_n$ meet only at $0$. Each set $C_n \setminus \{ 0 \}$ is connected and closed in $H \setminus \{ 0 \}$. Its complement $\bigcup_{m \neq n} C_m \setminus \{ 0 \}$ is also closed in $H \setminus \{ 0 \}$, since a limit of points of infinitely many different circles is $0$. So the sets $C_n \setminus \{ 0 \}$ are open and closed, and they are infinitely many components.

Let $X$ be a finite CW complex and $x \in X$. Then $X \setminus \{ x \}$ is the union of the open cells that do not contain $x$ and of $e \setminus \{ x \}$ for the cell $e$ that contains $x$. Each open cell is connected, and $e \setminus \{ x \}$ has at most two components. So $X \setminus \{ x \}$ is a finite union of connected sets. Each component is a union of some of them, so there are finitely many components.

The set $H$ is closed and bounded in $\mathbb{R}^2$, so it is compact. If $H$ were homeomorphic to a CW complex $X$, then $X$ would be compact and finite by @thm:cw-compact-finite. Then $H \setminus \{ 0 \}$ would have finitely many components, which is false.
:::

::: solution exr:cw-hep-deformation
Let $Y = D^n \times \{ 0 \} \cup S^{n-1} \times I$. The homotopy $H_s(y, t) = (1 - s)(y, t) + s \, r(y, t)$ stays in the convex set $D^n \times I$. It starts at the identity, ends at $r$, and fixes $Y$, since $r$ fixes $Y$. So $Y$ is a deformation retract of $D^n \times I$.

Let $Y_n = R \cup X^n \times I$, with $Y_{-1} = R$. For each $n$-cell $\alpha$ not in $A$, let $D^{(n)}_s(\Phi_\alpha(y), t) = (\Phi_\alpha \times \mathrm{id})(H_s(y, t))$, and let $D^{(n)}_s$ be the identity on the rest of $Y_n$. This is well defined, since $H_s$ fixes $Y$, and it is continuous by @lem:cw-topology and @lem:htpy-quotient-product. It is a deformation retraction of $Y_n$ onto $Y_{n-1}$. Let $\lambda_n(s)$ be $0$ for $s \le 2^{-n-1}$, $1$ for $s \ge 2^{-n}$, and linear in between. Let $D^{(n)}_0$ be the identity of $X \times I$. Define
$$ \Theta_s = D^{(0)}_{\lambda_0(s)} \circ D^{(1)}_{\lambda_1(s)} \circ D^{(2)}_{\lambda_2(s)} \circ \cdots . $$
On $Y_n$ all factors after $D^{(n)}$ are the identity, so the composite is finite there. When $\lambda_{n-1}(s) > 0$ we have $\lambda_n(s) = 1$, so the point already lies in $Y_{n-1}$, where $D^{(n-1)}$ is defined. So $\Theta$ is well defined, and it is continuous on each $X^n \times I \times I$. These sets give $X \times I \times I$ its topology, by @lem:htpy-quotient-product as in @sec:cw-complexes. Also $\Theta_0$ is the identity, each $\Theta_s$ fixes $R$, and $\Theta_1$ maps $X \times I$ into $Y_{-1} = R$.
:::

::: solution exr:cw-reduce-by-hand
Number the vertices $v_0, \ldots, v_5$. The letter $a$ glues $v_0$ to $v_3$ and $v_1$ to $v_2$. The letter $b$ glues $v_1$ to $v_5$ and $v_2$ to $v_4$. The letter $c$ glues $v_3$ to $v_0$ and $v_4$ to $v_5$. So the classes are $C = \{ v_0, v_3 \}$ and $C' = \{ v_1, v_2, v_4, v_5 \}$, with $V = 2$ and $\chi = 0$. No two neighbours cancel, so step 1 does nothing.

Step 2 uses the class $C$, with two corners. The vertex $v_0$ lies between $c^{-1}$ and $a$, and it is followed by $v_1 \in C'$. Shift the word to $c^{-1} a b a^{-1} c b^{-1}$, and let $x = c^{-1}$. The word is $x a U$ with $U = b a^{-1} x^{-1} b^{-1}$, so $U_1 = b a^{-1}$ and $U_2 = b^{-1}$. Part 3 of @lem:cw-moves, in its first case, gives $a d^{-1} b^{-1} d b a^{-1}$. Now $C$ has one corner, between $a^{-1}$ and $a$. Step 1 cancels this pair by part 1 of @lem:cw-moves, which leaves $d^{-1} b^{-1} d b$. After renaming this is $a b a^{-1} b^{-1}$, the torus. Steps 3 to 5 do nothing.
:::

::: solution exr:cw-step-four
1. A block is a run of neighbouring edges: two for $x x$ and four for $c d c^{-1} d^{-1}$. It does not contain $a$, since $a$ is untwisted and is not part of a block of the second kind. A run of neighbouring edges without $a$ and $a^{-1}$ lies inside $P$ or inside $Q$.
2. Number the vertices $v_0, \ldots, v_{2E-1}$, with $v_0$ the start of $a$, and let $v_s$ be the start of $a^{-1}$. The pair $a$ glues $v_1$ to $v_s$ and $v_0$ to $v_{s+1}$. A pair with both edges in $P$ glues vertices among $v_1, \ldots, v_s$, and a pair with both edges in $Q$ glues vertices among the others. So $v_1, \ldots, v_s$ form a union of classes without $v_0$, and $V \ge 2$. Hence some pair $b$ has one edge in $P$ and the other in $Q$. By part 1 it is not part of a block, so it is untwisted.
3. Write the word as $a P' b Q' a^{-1} R b^{-1} S$, as in part 2 of @lem:cw-moves. The move keeps $\chi$ and the number $E$ of pairs, so $V = \chi + E - 1$ stays $1$. No block contains $a$ or $b$, so each block lies inside $P'$, $Q'$, $R$ or $S$, as in part 1. These subwords appear unchanged in $c d c^{-1} d^{-1} R Q' P' S$. So each move keeps the old blocks and adds a new block with two pairs. Hence there are at most $E / 2$ moves.
4. Shift the word to $a b c d a^{-1} b^{-1} c^{-1} d^{-1} x x$. With the pairs $a$ and $b$ we have $P'$ and $R$ empty, $Q' = c d$ and $S = c^{-1} d^{-1} x x$. The handle move gives $e f e^{-1} f^{-1} c d c^{-1} d^{-1} x x$, so all pairs lie in blocks. Step 5 applies to $x x e f e^{-1} f^{-1} R$ with $R = c d c^{-1} d^{-1}$, and it gives three twisted blocks and $R$ or $R^{-1}$. One more application of step 5 gives five twisted blocks, that is $N_5$. Check: the word has $V = 1$ and $E = 5$, so $\chi = 1 - 5 + 1 = -3 = 2 - 5$, and it is not orientable.
:::

::: solution exr:cw-klein-diagonal
Number the vertices $v_0, \ldots, v_3$. The diagonal $c$ runs from $v_0$ to $v_2$. Cutting $a b \cdot a b^{-1}$ gives the triangles $a b c^{-1}$ and $c a b^{-1}$. The second triangle has the same exponent on $a$ as the first, so replace it by its inverse $b a^{-1} c^{-1}$, and shift it to $a^{-1} c^{-1} b$. Pasting $a \cdot b c^{-1}$ and $a^{-1} \cdot c^{-1} b$ gives $b c^{-1} c^{-1} b$. Shift it to $b b c^{-1} c^{-1}$, and invert the letter $c$. The result is $x x y y$ with $x = b$ and $y = c^{-1}$. By @prop:cw-sum-words, $K \cong X_{x x y y} \cong X_{x x} \# X_{y y} = \mathbb{R}P^2 \# \mathbb{R}P^2$.
:::

::: solution exr:cw-handle-crosscap
By @prop:cw-sum-words, a connected sum of surfaces of the list has the word that joins their words. A cyclic shift shows that the order of the factors does not matter.

1 and 2. First, $T^2 \# N_h \cong T^2 \# \mathbb{R}P^2 \# N_{h-1}$. By @prop:cw-three-crosscaps this is $N_3 \# N_{h-1} \cong N_{h+2}$, where $N_0$ means that the factor is absent. The moves of that proof, done with the rest of the word present, give three twisted blocks and the rest or its inverse, as in step 5 of the proof of @thm:cw-classification. Now use induction on $g$. The case $g = 1$ is the claim above. For $g \ge 2$, $M_g \# N_h \cong M_{g-1} \# (T^2 \# N_h) \cong M_{g-1} \# N_{h+2}$, which is $N_{2(g-1) + h + 2} = N_{2g + h}$ by induction. Part 1 is the case $h = 1$.

3. The joined word contains a twisted pair, so it is not orientable. Its Euler characteristic is $\chi(M_g) + \chi(N_h) - 2 = (2 - 2g) + (2 - h) - 2 = 2 - (2g + h)$. So @thm:cw-classification gives $N_{2g+h}$ again.
:::

::: solution exr:cw-dehn1907
1. The words $x x H_g$ and $x x y y H_g$ have one vertex class each, since $x x$, $x x y y$ and $H_g$ have one class. So $\chi(x x H_g) = 1 - (1 + 2g) + 1 = 1 - 2g$ and $\chi(x x y y H_g) = 1 - (2 + 2g) + 1 = -2g$. Both words are not orientable. By @thm:cw-classification they are $N_{2g+1}$ and $N_{2g+2}$. So an odd $h$ needs the first form with $g = (h - 1)/2$, and an even $h$ needs the second form with $g = (h - 2)/2$. No other form gives $N_h$, since the forms differ in $\chi$.
2. Each word has one vertex, so all letters are generators. The groups are $\langle x, c_i, d_i \mid x^2 \prod [c_i, d_i] \rangle$ and $\langle x, y, c_i, d_i \mid x^2 y^2 \prod [c_i, d_i] \rangle$. In the abelianization the commutators vanish, and the relations become $2x = 0$ and $2(x + y) = 0$. With the basis $x + y$, $y$, $c_i$, $d_i$ the abelianizations are $\mathbb{Z}^{2g} \oplus \mathbb{Z}/2$ and $\mathbb{Z}^{2g+1} \oplus \mathbb{Z}/2$, as @prop:cw-surface-groups says.
3. By @prop:cw-sum-words, $X_{x x y y H_g} \cong X_{x x y y} \# X_{H_g}$. By @lem:cw-twisted, $X_{x x y y} \cong K$, as in the paragraph before @fig:cw-normal-form. So the surface is $K \# M_g$.
:::

::: solution exr:cw-brahana1921
1. Suppose that triangles $T_1, \ldots, T_j$ with $j < F$ are chosen. If no other triangle shares a letter with them, then $X_W$ is the disjoint union of two nonempty closed sets, as in the proof of @lem:cw-one-polygon. So some triangle shares a letter with them, and it is $T_{j+1}$.
2. Paste $T_{j+1}$ to the word of $T_1, \ldots, T_j$ along one shared letter, by @lem:cw-cut-paste. If the letter has the same exponent in both, first replace $T_{j+1}$ by its inverse. Each pasting removes two edges and adds three, so the length grows by $1$. After $F - 1$ pastings the length is $3 + F - 1 = F + 2$.
3. Pasting changes neither the space nor the gluing of the vertices, so $V$ stays the same. The new word has $E - (F - 1)$ letters and one polygon. So its Euler characteristic is $V - (E - F + 1) + 1 = V - E + F = \chi(W)$.
4. Here $F = 14$, so the word has length $16$ and $8$ letters. With $V = 7$ we get $\chi = 7 - 8 + 1 = 0$. The surface is the torus.
:::
