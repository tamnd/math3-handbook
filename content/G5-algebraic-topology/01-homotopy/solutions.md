---
title: Solutions
---

## Check yourself

::: answer chk:htpy-examples
1. $H(x, t) = (1 - t) x^2$. It is continuous, $H_0(x) = x^2$ and $H_1(x) = 0$.
2. In the torus all four corners are one point, so $(1, 0)$, $(0, 1)$ and $(1, 1)$ are glued to $(0, 0)$. In the projective plane the corners form two classes: $(0, 0)$ is glued to $(1, 1)$, and $(1, 0)$ is glued to $(0, 1)$.
3. No. The set $q^{-1}(q(0))$ is $\{ 0, 1 \}$, but $J(0, t) = 0$ and $J(1, t) = 1 - t$, and $q(1 - t) \ne q(0)$ for $0 < t < 1$. So $q \circ J$ is not constant on the sets $q^{-1}(y) \times \{ t \}$.
:::

::: answer chk:htpy-classes
1. The segment from $z$ to $-z$ passes through $0$: at $t = 1/2$ the straight line homotopy gives $\tfrac12 z - \tfrac12 z = 0$, which is not in $S^1$.
2. A map from a point is a point, and a homotopy of such maps is a path. So $[\{ * \}, Y]$ is the set of path components of $Y$. It has $2$ elements for $S^0$ and $1$ for $S^1 \vee S^1$.
3. The restriction of $F$ to $S^1$ is the constant map $1$, and the homotopy $F((1 - t) x)$ ends at the constant map $F(0) = 0$.
:::

::: answer chk:htpy-equivalence
1. By @prop:htpy-composition a homotopy equivalence $f \colon X \to Y$ gives a bijection $[\{ * \}, X] \to [\{ * \}, Y]$, $[x] \mapsto [f(x)]$. The set $[\{ * \}, \{ 1 \}]$ has $1$ element, and $[\{ * \}, \mathbb{R} \setminus \{ 0 \}]$ has $2$, one for each half line.
2. The digit 1 is contractible. The digits 0, 6 and 9 have the homotopy type of the circle. The digit 8 has the homotopy type of the figure eight.
3. The radial homotopy $H(x, t) = (1 - t) x + t x / |x|$ of @prop:htpy-punctured-space keeps the annulus in itself, since $|H(x, t)| = (1 - t)|x| + t$ lies between $1$ and $|x|$. So it is a deformation retraction onto the unit circle, and @lem:htpy-deformation-equivalence applies.
:::

::: answer chk:htpy-retraction
1. No: $[0, 1]$ is connected, and the image of a connected space under a map is connected, but $\{ 0, 1 \}$ is not. Yes for $\mathbb{R} \setminus \{ \tfrac12 \}$: let $r(x) = 0$ for $x < \tfrac12$ and $r(x) = 1$ for $x > \tfrac12$. It is continuous, since both half lines are open.
2. $H((z, s), t) = (z, (1 - t) s)$.
3. Let $H((x, 1), t) = ((1 - t) x, 1)$ on the bar and let $H$ fix each point of the stem. The two formulas agree at $(0, 1)$, where the bar meets the stem, so $H$ is continuous by the pasting lemma. It starts at the identity, ends in the stem and fixes the stem.
:::

::: answer chk:htpy-cylinder
1. $M_{\mathrm{id}}$ is homeomorphic to $X \times I$ (@exr:htpy-cone-cylinder). For the inclusion of the point $0$ into $I$, the mapping cylinder is the segment $\{ 0 \} \times I$ with its end $(0, 1)$ glued to the point $0$ of $I$. That is two segments joined at one end, which is again a closed segment.
2. The points $(z, 1)$ with $z^2 = 1$, that is, $(1, 1)$ and $(-1, 1)$.
3. $S(I)$ is homeomorphic to the closed disc $D^2$: the cone on $I$ is a triangle, and two triangles glued along an edge form a square.
:::

::: answer chk:htpy-extension
1. For $n = 1$, at $(0, 1)$: $|x| = 0 \le \tfrac12$, so $r = (0, 0)$. At $(\tfrac12, 1)$: $|x| = \tfrac12 = 1 - \tfrac12$, and both formulas give $(1, 0)$. At $(1, \tfrac12)$: $|x| = 1 \ge \tfrac34$, so $r = (1, 2 - \tfrac32) = (1, \tfrac12)$, a fixed point.
2. The complete graph on $5$ vertices has $E = 10$, so $10 - 5 + 1 = 6$ circles. A cycle with $n$ vertices has $E = n$, so $1$ circle.
3. The quotient $S^1/A$ is again a circle. Make $S^1$ a graph with the ends of $A$ as vertices and $A$ and the other arc as edges. Then $A$ is a subgraph with all vertices, so $(S^1, A)$ has the property by @lem:htpy-graph-hep, and $A$ is contractible. By @thm:htpy-collapse the quotient map $S^1 \to S^1/A$ is a homotopy equivalence.
:::

::: answer chk:htpy-finite
1. The open sets are the down sets: $\varnothing$, $\{ a \}$, $\{ b \}$, $\{ a, b \}$, $\{ a, b, c \}$, $\{ a, b, d \}$ and $S$.
2. Yes. If $m$ is the greatest element, then $\mathrm{id} \le c_m$, where $c_m$ is the constant map at $m$. So $\mathrm{id} \simeq c_m$ by @lem:htpy-finite-order-homotopy, and the space is not empty.
3. The three edges $01$, $02$ and $12$. Each has $012$ as the only point above it, so each is an up beat point. A vertex lies below two edges and $012$, and the two edges have no least element. The point $012$ lies above six points with no greatest element.
:::

## Exercises

::: solution exr:htpy-letters-word
The letters T, L, G and Y are contractible. The letters O (three times) and P have the homotopy type of the circle. So the word has two classes: $\{ T, L, G, Y \}$ and $\{ O, P \}$. The letters O and P have the same homotopy type but are not homeomorphic. Removing any one point from O leaves a connected space. Removing from P the point where the tail meets the loop leaves two pieces, the open arc of the loop and the tail. A homeomorphism keeps this property, so O and P are not homeomorphic. In the same way T and L are not homeomorphic: one point of T cuts it into three pieces, and no point of L does.
:::

::: solution exr:htpy-rn-contract
Let $H(x, t) = (1 - t) x + t c$. Each coordinate of $H$ is a polynomial in the coordinates of $x$ and in $t$, so $H$ is continuous. Then $H_0 = \mathrm{id}$, $H_1$ is the constant map $c$, and $H(c, t) = (1 - t) c + t c = c$.
:::

::: solution exr:htpy-retract-closed
Let $r \colon X \to A$ be a retraction, and $i \colon A \to X$ the inclusion. If $x \in A$, then $r(x) = x$. If $r(x) = x$, then $x \in A$, since $r(x) \in A$. So $A = \{ x : r(x) = x \}$. Let $x \notin A$. Then $r(x) \ne x$, and since $X$ is Hausdorff there are disjoint open sets $U \ni x$ and $V \ni r(x)$. The set $W = U \cap (i r)^{-1}(V)$ is open and contains $x$. For $y \in W$, we have $y \in U$ and $r(y) \in V$, so $r(y) \ne y$ and $y \notin A$. So the complement of $A$ is open.

For a space that is not Hausdorff, take the two points $a < b$ with the open sets $\varnothing$, $\{ a \}$ and $\{ a, b \}$. The constant map at $a$ is continuous, so it is a retraction onto $\{ a \}$. But $\{ a \}$ is not closed, since $\{ b \}$ is not open.
:::

::: solution exr:htpy-mobius-minus-core
In the square $[0, 1] \times [-1, 1]$, the set $M \setminus C$ comes from $U = \{ (s, y) : y \ne 0 \}$. It is open and a union of classes, so the quotient map restricted to $U$ is a quotient map onto $M \setminus C$, as in @ex:htpy-punctured-torus. On $U$ let
$$ J((s, y), t) = \Big(s, \frac{y}{|y|} \big((1 - t) |y| + t\big)\Big) . $$
It moves each point along its vertical segment to $y = 1$ or $y = -1$, and it fixes the points with $|y| = 1$. The second coordinate is an odd function of $y$, so $J((0, y), t)$ is glued to $J((1, -y), t)$. By @cor:htpy-quotient-homotopy, $J$ gives a deformation retraction of $M \setminus C$ onto the image $E$ of the two edges $y = \pm 1$.

The gluing joins $(0, 1)$ to $(1, -1)$ and $(0, -1)$ to $(1, 1)$, so the two edges form one circle. With $w(u) = (\cos 2 \pi u, \sin 2 \pi u)$, send $(s, 1)$ to $w(s/2)$ and $(s, -1)$ to $w((s + 1)/2)$. This respects the gluing, so it gives a continuous bijection $E \to S^1$, by @thm:spq-quotient-universal and the closed form of the argument above. The space $E$ is compact and $S^1$ is Hausdorff, so $E \cong S^1$ by @thm:tcpt-homeomorphism.
:::

::: solution exr:htpy-lean-contractible
Mathlib has an instance, `RealTopologicalVectorSpace.contractibleSpace`, which says that each real topological vector space is contractible. Its proof applies `Convex.contractibleSpace` to the whole space. Lean finds the instance for $\mathbb{R}^n$.

```lean
import Mathlib.Analysis.Convex.Contractible
import Mathlib.Analysis.InnerProductSpace.PiL2

example (n : ℕ) : ContractibleSpace (EuclideanSpace ℝ (Fin n)) := by
  infer_instance
```
:::

::: solution exr:htpy-punctured-explicit
Let
$$ H(x, t) = p + \Bigl( (1 - t) + \frac{t \rho}{|x - p|} \Bigr) (x - p) . $$
The factor in the large brackets is positive, so $H(x, t) \ne p$, and $H$ is continuous on $(\mathbb{R}^n \setminus \{ p \}) \times I$, since $|x - p| > 0$. We have $H_0 = \mathrm{id}$. The point $H_1(x) = p + \rho (x - p)/|x - p|$ lies on the sphere. If $|x - p| = \rho$, the factor is $(1 - t) + t = 1$, so $H(x, t) = x$ for each $t$.
:::

::: solution exr:htpy-into-contractible
Let $G$ be a homotopy from $\mathrm{id}_Y$ to the constant map at $y_0$. Then $G(f(x), t)$ is a homotopy from $f$ to the constant map at $y_0$, so $f$ is nullhomotopic. Two maps $f, g \colon X \to Y$ are both homotopic to the same constant map, so $f \simeq g$ by @thm:htpy-equivalence-relation. Yes, each map $f$ from a contractible space $X$ is nullhomotopic. If $G$ is a homotopy from $\mathrm{id}_X$ to the constant map at $x_0$, then $f(G(x, t))$ is a homotopy from $f$ to the constant map at $f(x_0)$.
:::

::: solution exr:htpy-contractible-id
Let $X \simeq \{ * \}$ by $f \colon X \to \{ * \}$ and $g \colon \{ * \} \to X$. Then $X$ contains $g(*)$, and $\mathrm{id}_X \simeq g f$, which is the constant map at $g(*)$. Conversely, let $X$ not be empty, and let $\mathrm{id}_X$ be homotopic to the constant map $c$ at a point $x_0$. Let $f$ be the map to the point and $g(*) = x_0$. Then $f g = \mathrm{id}$ and $g f = c \simeq \mathrm{id}_X$.

Let $H$ be a homotopy from $\mathrm{id}_X$ to the constant map at $x_0$. For each $x$, the path $t \mapsto H(x, t)$ goes from $x$ to $x_0$. So $X$ is path-connected.
:::

::: solution exr:htpy-solid-torus
The homotopy $H((z, w), t) = (z, (1 - t) w)$ stays in $S^1 \times D^2$, keeps each point $(z, 0)$ fixed, and ends at $(z, 0)$. So it is a deformation retraction onto $S^1 \times \{ 0 \}$.

Let $\Phi((\cos \theta, \sin \theta), (u, v)) = ((2 + u) \cos \theta, (2 + u) \sin \theta, v)$. It is continuous, and it maps into the solid torus $T$, since the point has distance $2 + u$ from the $z$ axis and $(2 + u - 2)^2 + v^2 \le 1$. Its inverse sends $(x, y, z) \in T$ to $((x, y)/r, (r - 2, z))$ with $r = \sqrt{x^2 + y^2} \ge 1$, which is continuous. So $\Phi$ is a homeomorphism.
:::

::: solution exr:htpy-projective-minus-point
Let $q \colon D^2 \to \mathbb{R}P^2$ be the quotient map and $U = D^2 \setminus \{ 0 \}$. The set $U$ is open in $D^2$ and a union of classes, so as in @ex:htpy-punctured-torus the restriction of $q$ to $U$ is a quotient map onto $\mathbb{R}P^2$ minus the class of $0$. The homotopy $J(x, t) = (1 - t) x + t x / |x|$ of $U$ fixes each point of $S^1$, so $q \circ J$ is constant on each class $\{ x, -x \}$. By @cor:htpy-quotient-homotopy it gives a homotopy of $q(U)$, which is a deformation retraction onto $q(S^1)$.

The image $q(S^1)$ is $S^1$ with $z$ and $-z$ glued. The circle $S^1$ is closed in $D^2$ and a union of classes, so $q$ restricted to $S^1$ is a quotient map onto $q(S^1)$ in the same way. The map $z \mapsto z^2$ of $S^1$ to itself is onto and takes the same value exactly on such pairs. By @thm:spq-quotient-universal it gives a continuous bijection from $q(S^1)$ onto $S^1$. The space $q(S^1)$ is compact and $S^1$ is Hausdorff, so this is a homeomorphism (@thm:tcpt-homeomorphism).
:::

::: solution exr:htpy-cone-cylinder
Let $f$ map $X$ to the point $*$. The space $M_f$ is $X \times I$ and $*$ with each $(x, 1)$ glued to $*$. The quotient map $X \times I \to M_f$ is constant on $X \times \{ 1 \}$, so it gives a map $\alpha \colon C X \to M_f$ by @thm:spq-quotient-universal. In the other direction, the quotient map $X \times I \to C X$ and the map $* \mapsto$ apex agree with the gluing, so they give $\beta \colon M_f \to C X$. Both $\alpha \beta$ and $\beta \alpha$ are the identity on the classes of points of $X \times I$ and of $*$, so $\alpha$ is a homeomorphism.

For $\mathrm{id}_X$, the space $M_{\mathrm{id}}$ is $X \times I$ and $X$ with $(x, 1)$ glued to $x$. The map $X \times I \to M_{\mathrm{id}}$ is continuous. The map from the disjoint union to $X \times I$ that is the identity on $X \times I$ and sends $x \in X$ to $(x, 1)$ agrees with the gluing, so it gives a map $M_{\mathrm{id}} \to X \times I$. The two maps are inverse to each other.
:::

::: solution exr:htpy-core-compute
The function `ExampleCore` of the test file prints this table, from the face spaces to their cores.

| Complex | Points | Core |
|---|---|---|
| a point | 1 | 1 |
| an edge | 3 | 1 |
| a path of 3 vertices | 5 | 1 |
| the boundary of a triangle | 6 | 6 |
| the triangle | 7 | 1 |
| the boundary of a square | 8 | 8 |
| two triangles on an edge | 11 | 1 |
| two triangle boundaries at a vertex | 11 | 11 |
| the theta graph, cut | 11 | 11 |
| the boundary of a tetrahedron | 14 | 14 |

The cores of one point belong to the point, the edge, the path, the triangle and the two triangles on an edge. These complexes are contractible: the first three are trees (@lem:htpy-tree), and the last two can be drawn as convex sets in the plane. The other complexes have the homotopy types of $S^1$, $S^1 \vee S^1$ and $S^2$ (@prop:htpy-graph-wedge for the graphs), and their face spaces are their own cores, so the face spaces are not contractible by @cor:htpy-core-unique. McCord's theorem (@exr:htpy-mccord) explains why the two answers agree.
:::

::: solution exr:htpy-mapping-cylinder-proof
Let $\pi \colon (X \times I) \sqcup Y \to M_f$ be the quotient map. Define $J$ on $((X \times I) \sqcup Y) \times I$ by $J((x, s), t) = \pi(x, (1 - t) s + t)$ and $J(y, t) = \pi(y)$. It is continuous on each of the two pieces. At a glued point, $J((x, 1), t) = \pi(x, 1) = \pi(f(x)) = J(f(x), t)$. So $J$ is constant on each set $(\pi \times \mathrm{id})^{-1}(z, t)$. The map $\pi \times \mathrm{id}$ is a quotient map by @lem:htpy-quotient-product, so $J$ gives a continuous map $H$ on $M_f \times I$ by @thm:spq-quotient-universal, and $H$ is the formula of the theorem.

Then $H_0 = \mathrm{id}$. Next, $H_1([x, s]) = [x, 1] = f(x)$, so $H_1$ maps $M_f$ into $Y$. Finally $H(y, t) = y$ for each $y \in Y$ and each $t$. So $H$ is a deformation retraction onto $Y$, and $M_f \simeq Y$ by @lem:htpy-deformation-equivalence.
:::

::: solution exr:htpy-disc-hep-proof
The line through $(0, 2)$ and $(x, t)$ is the set of points $(\lambda x, 2 - \lambda (2 - t))$. It meets the bottom, where the last coordinate is $0$, at $\lambda = 2/(2 - t)$, in the point $(2x/(2 - t), 0)$. This point lies in $D^n$ exactly when $|x| \le 1 - t/2$. For $x \ne 0$ the line meets the side, where $|\lambda x| = 1$, at $\lambda = 1/|x|$, in the point $(x/|x|, 2 - (2 - t)/|x|)$. These are the two formulas.

Where $|x| = 1 - t/2 = (2 - t)/2$, the first formula gives $(x/|x|, 0)$, and the second gives $(x/|x|, 2 - 2) = (x/|x|, 0)$. So they agree. The two sets of the cases are closed, and on the second one $|x| \ge 1 - t/2 \ge \tfrac12$, so the formula is continuous. By @thm:tmap-pasting, $r$ is continuous.

In the first case $r(x, t)$ lies in $D^n \times \{ 0 \}$. In the second case $|x| \le 1$ gives $(2 - t)/|x| \ge 2 - t \ge 1$, and $|x| \ge (2 - t)/2$ gives $(2 - t)/|x| \le 2$. So the last coordinate lies in $[0, 1]$, and $r(x, t) \in S^{n-1} \times I$. A point $(x, 0)$ with $|x| \le 1$ is in the first case, and $r(x, 0) = (x, 0)$. A point $(x, t)$ with $|x| = 1$ is in the second case, and $r(x, t) = (x, 2 - (2 - t)) = (x, t)$. So $r$ is a retraction.
:::

::: solution exr:htpy-comb
Let $x_0 \in [0, 1]$. In the contraction of $P$ in @sec:htpy-retraction, replace the second half by $H((x, y), t) = ((2 - 2t) x + (2t - 1) x_0, 0)$ for $t \ge \tfrac12$, which moves the base inside itself to $(x_0, 0)$. The two halves agree at $t = \tfrac12$, so $H$ is continuous by the pasting lemma. It goes from the identity to the constant map at $(x_0, 0)$, and both halves keep $(x_0, 0)$ fixed.

Now let $0 < y_0 \le 1$, $c = (0, y_0)$, and let $H$ be a deformation retraction of $P$ onto $c$. Let $U$ be the set of points of $P$ with $y > y_0/2$. It is open in $P$ and contains $c$. The set $H^{-1}(U)$ is open and contains $\{ c \} \times I$, so by @thm:tcpt-tube it contains $W \times I$ for an open set $W \ni c$. For large $n$ the point $q = (1/n, y_0)$ lies in $W$, and the path $t \mapsto H(q, t)$ lies in $U$ and goes from $q$ to $c$. But $U$ is the union of the segments $\{ 1/m \} \times (y_0/2, 1]$ and $\{ 0 \} \times (y_0/2, 1]$, and the segment with $x = 1/n$ is open and closed in $U$. A path in $U$ that starts in it stays in it, so it cannot reach $c$. This is a contradiction.
:::

::: solution exr:htpy-triangle-boundary-core
The points are the vertices $0$, $1$, $2$ and the edges $01$, $02$, $12$, with a vertex below an edge when it is an end of the edge. The Hasse diagram is a cycle of six edges, through $0$, $01$, $1$, $12$, $2$, $02$ and back to $0$, with the vertices low and the edges high. Each vertex lies below two edges, which have no least element, and each edge lies above two vertices, which have no greatest element. So there is no beat point, and $X$ is a minimal finite space with $6$ points. So it is its own core, by the definition of a core. A homeomorphism is a bijection, so $X$ is not homeomorphic to the four point circle, and by @thm:htpy-stong the two spaces have different homotopy types. The face space of the boundary of a square, with $4$ vertices and $4$ edges, is a cycle of $8$ points in the same way and has no beat point.
:::

::: solution exr:htpy-stong
Let $X$ be a connected minimal finite space with at least two points, and let $x$ be a minimal point. If $\hat{F}_x$ were empty, then $\{ x \} = U_x$ would be open, and its complement would be a down set, so open too. This is not possible, since $X$ is connected. So $\hat{F}_x$ is not empty, and it has no least element, since $x$ is not a beat point. A finite partial order with only one minimal element has it as its least element, so $\hat{F}_x$ has two minimal elements $c \ne d$, which are not comparable. The point $x$ is maximal in $\hat{U}_c$: a point $z$ with $x < z < c$ would lie in $\hat{F}_x$ below $c$. Since $c$ is not a beat point, $\hat{U}_c$ has a second maximal element $b \ne x$. Then $b \ne d$, since $b < c$ and $d$ is not comparable with $c$. So $x$, $b$, $c$ and $d$ are four distinct points.

Let $X = \{ x, b, c, d \}$. The points $x$ and $b$ are not comparable, since both are maximal in $\hat{U}_c$. The set $\hat{U}_d$ contains $x$ and has no greatest element, so it contains another point. This point is $b$, since $c$ is not comparable with $d$. So the order is $x, b < c, d$, with no other relations, and $X$ is the four point circle.
:::

::: solution exr:htpy-mccord
The open sets of $S$ are listed in the answer to @chk:htpy-finite, and the sets $U_v$ are $\{ a \}$, $\{ b \}$, $\{ a, b, c \}$ and $\{ a, b, d \}$. The preimage $\mu^{-1}(\{ a \})$ is $a$ with the insides of the edges $ac$ and $ad$, an open arc about $a$. In the same way $\mu^{-1}(\{ b \})$ is an open arc about $b$. The preimage of $\{ a, b, c \}$ is $Q \setminus \{ d \}$, and the preimage of $\{ a, b, d \}$ is $Q \setminus \{ c \}$. Each open set of $S$ is a union of sets $U_v$, so its preimage is open, and $\mu$ is continuous. An open arc is homeomorphic to an open interval, and a circle minus a point is homeomorphic to an open interval, so each preimage $\mu^{-1}(U_v)$ is contractible. In general McCord uses the *order complex* of a finite $T_0$ space, whose simplices are its chains, and sends each point to the least vertex of the open simplex that contains it [@mccord1966].
:::
