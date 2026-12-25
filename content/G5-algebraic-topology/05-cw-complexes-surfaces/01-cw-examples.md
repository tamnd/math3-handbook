---
title: Building spaces from cells
---

Chapter 3 built the torus from a point, two circles and a disc, and read its group from these pieces. This section makes the method general. We glue discs of each dimension along their boundary spheres, one dimension after the other.

## The torus from its cells

Start with one point $v$. Attach two copies of the interval $I$, and glue both ends of each copy to $v$. The result is the figure eight, with the two loops $a$ and $b$. Then attach a square along the loop of the word $a b a^{-1} b^{-1}$. By @ex:svk-torus-cell the result is the torus $T^2$. @fig:cw-opening shows the three stages.

So the torus has one piece of dimension $0$, two pieces of dimension $1$ and one piece of dimension $2$. Each piece, apart from the point, is an open disc: an open interval or the inside of the square. Its boundary is glued to the pieces of lower dimension. The counts $1$, $2$ and $1$ give $1 - 2 + 1 = 0$. Later sections show that this alternating sum depends only on the surface.

## Cells and their attachment

Write $D^n$ for the closed unit ball of $\mathbb{R}^n$, $S^{n-1}$ for its boundary sphere, and $\operatorname{int} D^n = D^n \setminus S^{n-1}$ for the open ball. The ball $D^0$ is one point, and $S^{-1}$ is empty. An *open $n$-cell* is a space homeomorphic to $\operatorname{int} D^n$, so an open $0$-cell is a point.

Let $X$ be a space, let $J$ be a set, and let $\varphi_\alpha \colon S^{n-1} \to X$ be a map for each $\alpha \in J$. Take one copy $D^n_\alpha$ of the ball for each $\alpha$, and let $\varphi$ be the map from the disjoint union of the boundaries $S^{n-1}_\alpha$ to $X$ that is $\varphi_\alpha$ on the copy $\alpha$. The union of the boundaries is closed in the union of the balls, so the adjunction space of @def:spq-adjunction
$$ Y = X \cup_\varphi \bigsqcup_{\alpha \in J} D^n_\alpha $$
is defined. We say that $Y$ comes from $X$ by attaching the $n$-cells $D^n_\alpha$ along the maps $\varphi_\alpha$. Attaching $0$-cells adds a set of points, since $S^{-1}$ is empty. Attaching a $1$-cell glues the two ends of an interval to two points of $X$, which may be equal. Attaching one $2$-cell is [[cell-attachment|attaching a cell]] in the sense of @sec:svk-cells.

::: lemma lem:cw-attach (The space after attaching cells) {lean="none: Mathlib has no space made by attaching cells"}
Let $Y$ come from $X$ by attaching the $n$-cells $D^n_\alpha$, and let $q$ be the quotient map from $X \sqcup \bigsqcup_\alpha D^n_\alpha$ onto $Y$.

1. The restriction of $q$ to $X$ is a homeomorphism onto a closed subset of $Y$.
2. For each $\alpha$, the map $q$ sends $\operatorname{int} D^n_\alpha$ homeomorphically onto an open subset $e_\alpha$ of $Y$. The sets $e_\alpha$ are disjoint, and their union is $Y \setminus q(X)$.
3. A set $F \subseteq Y$ is closed exactly when $q^{-1}(F) \cap X$ is closed in $X$ and $q^{-1}(F) \cap D^n_\alpha$ is closed in $D^n_\alpha$ for each $\alpha$.
:::

::: proof
Part 3 is the definition of the quotient topology, since a set is closed in a disjoint union exactly when it meets each piece in a closed set. For part 1, let $C \subseteq X$ be closed. The points of the union that $q$ sends into $q(C)$ form the set $C \sqcup \bigsqcup_\alpha \varphi_\alpha^{-1}(C)$. It is closed, since each $\varphi_\alpha$ is continuous. So $q(C)$ is closed by part 3. Hence $q$ restricted to $X$ is continuous, injective and closed, and so it is a homeomorphism onto the closed set $q(X)$. For part 2, the map $q$ glues no point of $\operatorname{int} D^n_\alpha$ to another point. So for an open set $U \subseteq \operatorname{int} D^n_\alpha$ the preimage of $q(U)$ is $U$, which is open. Thus $q(U)$ is open, and $q$ restricted to $\operatorname{int} D^n_\alpha$ is continuous, injective and open. A point of $Y$ outside $q(X)$ is the image of a point inside some ball.
:::

From now on we identify $X$ with its image $q(X)$, so that $X$ is a closed subspace of $Y$. The next lemma recognizes an adjunction space inside a known space.

::: lemma lem:cw-recognize (Recognizing an adjunction space) {lean="none: Mathlib has no space made by attaching cells"}
Let $X$ be compact, let $J$ be finite, and let $Z$ be a Hausdorff space. Let $g \colon X \sqcup \bigsqcup_{\alpha \in J} D^n_\alpha \to Z$ be continuous and onto, and suppose that $g(x) = g(y)$ exactly when $x$ and $y$ are glued in $Y = X \cup_\varphi \bigsqcup_\alpha D^n_\alpha$. Then $g$ induces a homeomorphism from $Y$ onto $Z$.
:::

::: proof
The map $g$ is constant on the classes of the gluing, so it induces a continuous map $\bar{g} \colon Y \to Z$ with $\bar{g} q = g$ (@thm:spq-quotient-universal). By the hypothesis $\bar{g}$ is a bijection. The space $Y$ is the image of a compact space, so it is compact (@thm:tcpt-image). A continuous bijection from a compact space onto a Hausdorff space is a homeomorphism (@thm:tcpt-homeomorphism).
:::

## Spheres

::: example ex:cw-sphere-one-cell (A sphere from one point and one cell)
Let $n \ge 1$. Attach one $n$-cell to a point $v$, by the constant map $S^{n-1} \to \{ v \}$. The result is the quotient $D^n / S^{n-1}$, as G1 notes for an adjunction space with a single point as its second space. Define $h \colon D^n \to S^n \subseteq \mathbb{R}^n \times \mathbb{R}$ by
$$ h(x) = \Bigl( \frac{\sin(\pi |x|)}{|x|} \, x , \ \cos(\pi |x|) \Bigr) \quad (x \neq 0) , \qquad h(0) = (0, 1) . $$
The first part has length $\sin(\pi |x|)$, which tends to $0$ as $x \to 0$, so $h$ is continuous. The two parts give $\sin^2 + \cos^2 = 1$, so $h$ maps into $S^n$.

The map sends the sphere $|x| = r$ to the points of $S^n$ with the last coordinate $\cos(\pi r)$. For $0 < r < 1$ it sends that sphere bijectively onto them, and it sends all of $S^{n-1}$ to the south pole $(0, -1)$. So $h$, together with the map that sends $v$ to $(0, -1)$, satisfies @lem:cw-recognize. Hence $S^n \cong D^n / S^{n-1}$: the sphere has a structure with one $0$-cell and one $n$-cell.
:::

The sphere also has a structure with two cells in each dimension. Start with $S^0 = \{ -1, 1 \}$, two points. The sphere $S^k \subseteq \mathbb{R}^{k+1}$ contains $S^{k-1}$ as the set where the last coordinate is $0$. The closed upper hemisphere, where the last coordinate is at least $0$, is homeomorphic to $D^k$ by the projection that forgets the last coordinate. Its inverse is $x \mapsto (x, \sqrt{1 - |x|^2})$, and the boundary of the hemisphere is $S^{k-1}$. The same holds for the lower hemisphere, with $-\sqrt{1 - |x|^2}$. Map $S^{k-1} \sqcup D^k_+ \sqcup D^k_-$ to $S^k$ by the inclusion on $S^{k-1}$ and by the two inverses on the two balls. This map is continuous and onto, and it glues exactly the points that the attachment along the identity of $S^{k-1}$ glues. By @lem:cw-recognize,
$$ S^k \cong S^{k-1} \cup_{\mathrm{id}} (D^k_+ \sqcup D^k_-) . $$
So $S^n$ is built from two $0$-cells, two $1$-cells, and so on up to two $n$-cells. @fig:cw-sphere-cells shows both structures on $S^2$.

::: figure fig:cw-sphere-cells {fig=g5-cw-sphere-cells width=0.95}
Two cell structures on the sphere $S^2$. (a) The disc $D^2$, whose boundary circle is pulled together to one point $v$. (b) The sphere with one $0$-cell $v$ at the south pole, and one $2$-cell, all the rest. (c) The sphere with two $0$-cells and two $1$-cells on the equator, and the two hemispheres as $2$-cells.
:::

The alternating counts agree. One point and one $2$-cell give $1 + 1 = 2$. Two cells in each of the dimensions $0$, $1$ and $2$ give $2 - 2 + 2 = 2$. The torus gave $0$. These numbers are the Euler characteristics of the sphere and the torus, defined in @sec:cw-surfaces.

## Graphs and the order of attachment

A topological graph (@def:svk-graph) is a set of vertices with $1$-cells attached. The interval $D^1 = [-1, 1]$ is a copy of $I$, and its boundary $S^0 = \{ -1, 1 \}$ goes to the start and the end of the edge. So the graphs of Chapter 3 are exactly the spaces built from $0$-cells and $1$-cells.

In the torus, the $2$-cell is attached along a loop that runs through the $1$-cells, which were attached first. This order is the rule in general. The cells of dimension $n$ are attached to the space made by the cells of dimension less than $n$. A disc could not be glued along its boundary to a later disc, since that disc is not there yet. The rule makes it possible to prove facts one dimension at a time, by induction.

Products give more examples. The circle has one $0$-cell and one $1$-cell, and the product of two circles has the four products of these cells. They are a point, two open intervals and one open square: the structure of the torus above. @exr:cw-product-cells counts the cells of other product structures on $S^1 \times S^1$.

::: check chk:cw-examples
1. Describe a structure on the circle $S^1$ with three $0$-cells. How many $1$-cells does it need, and what is the alternating count?
2. In @ex:cw-sphere-one-cell with $n = 1$, which point of $S^1$ is $h(\frac12)$? Which points of $D^1$ go to the north pole and to the south pole?
3. Attach one $1$-cell to a space with two points, with its ends at the two points. Which space do you get? What if both ends go to the same point?
:::
