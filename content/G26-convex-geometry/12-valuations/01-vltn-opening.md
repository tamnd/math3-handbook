---
title: Cutting polygons
---

Cut the rectangle $[0, 2] \times [0, 1]$ along the line $x = 1$, and put the right half on top of the left half. The result is the unit square with the height $2$, so the two rectangles $2 \times 1$ and $1 \times 2$ are made of the same pieces. This section shows that each polygon can be cut into pieces that make up a square of the same area. In space the same question has the answer no, and the rest of the chapter grows out of the reason.

## Cuts

In this chapter a **polytope** in $\mathbb{R}^n$ is the convex hull of finitely many points, and a polygon is a polytope in the plane. A proper rigid motion is a map $g(x) = \rho x + t$ with $\rho \in SO(n)$, a rotation, and $t \in \mathbb{R}^n$. It keeps lengths, angles and volumes, and it maps polytopes to polytopes.

::: definition def:vltn-scissors (Cut and scissors congruence) {lean="none: Mathlib has no scissors congruence"}
A **cut** of a set $A \subseteq \mathbb{R}^n$ is a list of polytopes $A_1, \dots, A_m$ with interior points such that $A = A_1 \cup \dots \cup A_m$ and no two of the $A_i$ have a common interior point. Two sets $A$ and $B$ are **scissors congruent** if there are cuts $A_1, \dots, A_m$ of $A$ and $B_1, \dots, B_m$ of $B$ and proper rigid motions $g_1, \dots, g_m$ with $g_i A_i = B_i$ for each $i$. We write $A \sim B$.
:::

A set with a cut is a finite union of polytopes with interior points. Such a set is a polyhedral set, or a polygonal set if $n = 2$. Scissors congruent sets have the same volume, because the boundary of a polytope has volume $0$, so the volume of $A$ is the sum of the volumes of the pieces.

::: lemma lem:vltn-transitive (Scissors congruence is an equivalence) {lean="none: Mathlib has no scissors congruence"}
The relation $\sim$ is reflexive, symmetric and transitive on polyhedral sets. If $A = A' \cup A''$ and $B = B' \cup B''$, where $A'$ and $A''$ have no common interior point, and also $B'$ and $B''$, and if $A' \sim B'$ and $A'' \sim B''$, then $A \sim B$.
:::

::: proof
Reflexive and symmetric are clear, with the motions $g_i^{-1}$ for symmetry. Let $A \sim B$ with pieces $A_i$, $B_i = g_i A_i$, and $B \sim C$ with a cut $B'_1, \dots, B'_k$ of $B$ and motions $h_j$. The sets $B_i \cap B'_j$ are polytopes by @cor:pltp-operations. Keep those with interior points.

They cover $B_i$. A polytope without interior points lies in a hyperplane. So the part $U$ of $B_i$ that the kept sets miss is open in $B_i$ and lies in finitely many hyperplanes. If $U$ is not empty, then it meets the interior of $B_i$, since $B_i$ is the closure of its interior. So $U$ contains a ball, which finitely many hyperplanes cannot cover, since they have volume $0$. So $U = \emptyset$.

Thus the sets $g_i^{-1}(B_i \cap B'_j)$ cut $A$, the sets $h_j (B_i \cap B'_j)$ cut $C$, and the motions $h_j g_i$ are proper. Two of the new pieces lie in two pieces of an old cut, so they have no common interior point. The last claim follows when we join the two cuts of $A$ and of $B$.
:::

## The theorem of Bolyai and Gerwien

::: theorem thm:vltn-bolyai-gerwien (Bolyai and Gerwien) {lean="none: Mathlib has no scissors congruence"}
Two polygonal sets in the plane are scissors congruent if and only if they have the same area.
:::

::: proof
Equal area is necessary, as noted after @def:vltn-scissors. For the converse, we show that each polygonal set $A$ is scissors congruent to the rectangle $[0, 1] \times [0, \operatorname{area}(A)]$. Then @lem:vltn-transitive gives the claim. We use four steps, shown in @fig:vltn-cut.

Step 1: $A$ is cut into triangles. Let $A = P_1 \cup \dots \cup P_k$ with polygons $P_i$. The lines through all edges of all $P_i$ cut the plane into finitely many convex cells, each an intersection of closed half-planes. By @thm:pltp-facets each $P_i$ is the intersection of the half-planes of its edges. A cell with an interior point in $P_i$ lies on the same side of each of these lines, so it lies in $P_i$. So the bounded cells in $A$ cut $A$. Cut each cell into triangles by the diagonals from one corner.

Step 2: a triangle is scissors congruent to a parallelogram. Let the triangle have the corners $a$, $b$, $c$, and let $M$ and $N$ be the midpoints of $ac$ and $bc$. The rotation by $\pi$ about $N$ maps $c$ to $b$ and $M$ to $M' = 2N - M = b + (M - a)$. So the triangle $MNc$ goes to $M'Nb$, and the trapezoid $abNM$ together with $M'Nb$ is the parallelogram $abM'M$.

Step 3: a parallelogram is scissors congruent to a rectangle. Let $P(x) = \operatorname{conv}\{(0, 0), (b, 0), (b + x, h), (x, h)\}$ with $b, h > 0$, so that $P(0)$ is a rectangle. Let $x$ be real and $0 < r \le b$. The point $(x + r, h)$ lies on the top edge of $P(x)$, and the segment from $(0, 0)$ to it cuts $P(x)$ into $T = \operatorname{conv}\{(0, 0), (x + r, h), (x, h)\}$ and $Q = \operatorname{conv}\{(0, 0), (b, 0), (b + x, h), (x + r, h)\}$. The triangle $T + (b, 0)$ lies on the right of the edge of $Q$ from $(b, 0)$ to $(b + x, h)$, and $P(x + r) = Q \cup (T + (b, 0))$. So $P(x) \sim P(x + r)$, and a chain of such steps gives $P(0) \sim P(s)$ for each real $s$.

Step 4: a rectangle with the sides $b$ and $a$ is scissors congruent to one with the sides $1$ and $ab$. Cut it into two halves, as in the opening, and repeat until $a \le 1$. Let $s = \sqrt{1 - a^2}$. By Step 3 the rectangle is scissors congruent to $P(s)$ with $h = a$, whose side from $(0, 0)$ to $(s, a)$ has the length $1$. Seen from this side, $P(s)$ is a parallelogram with the base $1$ and the height $ab$. By Step 3 again it is scissors congruent to a rectangle with the sides $1$ and $ab$.

Now move the rectangles of all the triangles of $A$ on top of each other, as the rectangles $[0, 1] \times [y_{i-1}, y_i]$. By @lem:vltn-transitive, $A \sim [0, 1] \times [0, \operatorname{area}(A)]$.
:::

::: figure fig:vltn-cut {fig=g26-vltn-cut width=0.95}
The steps of @thm:vltn-bolyai-gerwien. (a) A triangle cut through the midpoints $M$, $N$ of two sides; the top piece turns by $\pi$ about $N$. (b) The parallelogram $P(x)$ is $T \cup Q$, and $P(x + r)$ is $Q \cup (T + (b, 0))$. (c) A rectangle and the parallelogram with a side of length $1$.
:::

::: example ex:vltn-rectangle-square (A rectangle becomes a square)
Let $R = [0, 3] \times [0, 1]$, and let us cut it into a square of side $\sqrt{3}$. By Step 3 with $b = 3$, $h = 1$, $x = 0$ and $r = \sqrt{2}$, $R$ is scissors congruent to the parallelogram $P$ with the corners $(0, 0)$, $(3, 0)$, $(3 + \sqrt{2}, 1)$, $(\sqrt{2}, 1)$. Its side from $(0, 0)$ to $(\sqrt{2}, 1)$ has the length $\sqrt{3}$, and the height over this side is $3/\sqrt{3} = \sqrt{3}$. Along this side, the opposite side is shifted by $\langle (3, 0), (\sqrt{2}, 1) \rangle / \sqrt{3} = \sqrt{6} \approx 2.449$. So Step 3 applies with $b = h = \sqrt{3}$, in two steps with $r = \sqrt{6} - \sqrt{3}$ and $r = \sqrt{3}$. The program `cut` of `examples/G26/valuations` makes these three cuts and the common refinement of @lem:vltn-transitive. It finds that $R$ and the square have a common cut into $6$ pieces, and it checks that the areas add up to $3$.
:::

## The question in space

For polyhedra the same theorem would make volume a matter of cutting and moving. Hilbert asked for a proof that this is impossible, in the third problem of his lecture of 1900 [@hilbert1902b]. In the English translation it asks for "two tetrahedra of equal bases and equal altitudes which can in no way be split up into congruent tetrahedra, and which cannot be combined with congruent tetrahedra to form two polyhedra which themselves could be split up into congruent tetrahedra." Such tetrahedra have the same volume. Dehn found them a year later [@dehn1901]. @sec:vltn-dehn gives his proof, and @ex:vltn-hilbert-pair gives two tetrahedra of the kind that Hilbert asked for.

The tool of Dehn is a function on polyhedra that adds up over the pieces of a cut. Volume is one such function. @sec:vltn-valuations studies the functions with this property on convex bodies, the valuations.

::: check chk:vltn-opening

1. Cut a triangle with the base $4$ and the height $1$ into pieces that make up a rectangle, and give the sides of the rectangle.
2. Do scissors congruent sets always have the same perimeter? Give a reason or an example.
3. In Step 3 let $b = h = 1$, $x = 0$ and $r = 1$. Give the corners of $T$, $Q$ and $T + (b, 0)$.
:::
