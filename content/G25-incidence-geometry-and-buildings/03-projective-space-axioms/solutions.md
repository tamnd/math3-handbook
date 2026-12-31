---
title: Solutions
---

## Check yourself

::: answer chk:vebl-opening
1. Without carries, $0110 + 1100 = 1010$, so it is girl $10$. The row $6, 10, 12$ is on day 7.
2. A girl has two companions on each of four days, so eight in all, and there are eight other girls. A solution comes from the affine plane $\mathbb{F}_3^2$. It has nine points, and its twelve lines fall into four classes of three parallel lines. Each class is a day.
3. Each girl has two companions on each day. So the number of her companions is even, but there are $11$ other girls.
:::

::: answer chk:vebl-axioms
1. There are $(3^4 - 1) / 2 = 40$ points. Each line has $4$ points, so there are $40 \cdot 39 / (4 \cdot 3) = 130$ lines.
2. The lines are $AB = \{1, 2, 3\}$ and $CE = \{3, 4, 7\}$, and they meet in $3$. So $AC = \{1, 4, 5\}$ and $BE = \{2, 5, 7\}$ must meet, and the common point is $5$.
3. V1 holds, since two corners are on one edge. V2 holds as well. Four different points $A, B, C, E$ are all the corners, so the edges $AB$ and $CE$ never meet, and V2 asks nothing. V3 fails.
:::

::: answer chk:vebl-dimension
1. Yes. The formula allows it, since $2 + 2 = 5 + (-1)$. If $e_1, \dots, e_6$ is the standard basis of $\mathbb{R}^6$, then the plane on $e_1, e_2, e_3$ and the plane on $e_4, e_5, e_6$ have no common point.
2. The sum of the two dimensions is $3$. If $U$ is contained in $W$, they are $1$ and $2$. If $U$ and $W$ have one common point, they are $0$ and $3$. If they have no common point, they are $-1$ and $4$.
3. It shows that $P$ is not on the line $XY$. So $P, X, Y$ is a triangle, and @lem:vebl-triangle can be used.
:::

::: answer chk:vebl-desargues
1. We need a point of $OP$ that is not $P$ and not $O$. For $P_1 = O$ the lines $CP_1$ and $OP'$ meet in $O$, so $P_2 = O = P_1$. Then the new triangles have a corner in common, and they are not in perspective from $C$.
2. No. If the three lines are in one plane, then all six vertices are in it, and both triangles lie in this plane.
3. No. By @cor:vebl-embedding a plane in a projective space of dimension at least $3$ is isomorphic to some $\mathbf{P}^2(D)$, and this is a Desarguesian plane.
:::

::: answer chk:vebl-central
1. The point $C$ is the origin of the chart, and $H$ is the plane at infinity. The group consists of the maps $v \mapsto \lambda v$ with $\lambda \ne 0$.
2. The line $CQ$ is in $E$, and $CR$ is in $F$. If they are equal, the line is in $E \cap F = m$, so $Q$ is on $m$. But $Q$ was chosen off $m$.
3. Not in each plane. By @cor:dsrg-all it holds in a projective plane if and only if the plane is Desarguesian.
:::

::: answer chk:vebl-veblen-young
1. The group $T$ has one element for each point off $H$, so $40 - 13 = 27$ elements. $T_C$ has $3$, $T_k$ has $9$, and $K$ has $3$ elements.
2. A homology with the axis $H$ also fixes each point of $H$. We must show that $\rho$ is an elation, so that its centre is in $H$.
3. For $11$ points $q = 10$, which is not a prime power. So there is no such space by @cor:vebl-finite. For $10$ points $q = 9$, and $\mathbf{P}^3(\mathbb{F}_9)$ is such a space.
:::

::: answer chk:vebl-spreads
1. There are $(3^4 - 1) / (3^2 - 1) = 10$ lines and $(2^6 - 1) / (2^3 - 1) = 9$ planes.
2. No. The space has $31$ points, and each line has three. But $31$ is not divisible by $3$.
3. Two lines of a plane meet, so the plane contains at most one line of the spread. Each line that is not in the plane has one point in it. If there were no line of the spread in the plane, then the $q^2 + 1$ lines would cover only $q^2 + 1$ of its $q^2 + q + 1$ points. But all points are covered.
:::

## Exercises

::: solution exr:vebl-four-space
$\mathbf{P}^4(\mathbb{F}_2)$ has $2^5 - 1 = 31$ points and $31 \cdot 30 / (3 \cdot 2) = 155$ lines. Through one point there are $30 / 2 = 15$ lines, since each of them has two of the other $30$ points. $\mathbf{P}^4(\mathbb{F}_3)$ has $(3^5 - 1) / 2 = 121$ points and $121 \cdot 120 / (4 \cdot 3) = 1210$ lines, and $120 / 3 = 40$ lines go through one point.
:::

::: solution exr:vebl-skew
1. Yes. Both lines contain $[1 : 1 : 1 : 1]$, since $(1, 0, 1, 0) + (0, 1, 0, 1) = (1, 1, 0, 0) + (0, 0, 1, 1)$.
2. A common point has a vector $(a, b, a, b) = (c, c, d, 2d)$. So $a = c = b$ and $a = d$, $b = 2d$. This gives $d = 2d$, so $d = 0$ and all numbers are $0$.
3. The line consists of $O$, a point $[a : b : a : b]$ of $k$ and a point $[c : c : d : 2d]$ of $m$. The two points differ by a multiple of $(0, 0, 0, 1)$, up to a factor. So we can take $a = c = d = b = 1$. The points are $[1 : 1 : 1 : 1]$ and $[1 : 1 : 1 : 2]$. The fourth point of the line is $[1 : 1 : 1 : 0]$.
:::

::: solution exr:vebl-affine-three
1. V1 holds. V3 fails, since each line has only two points. V2 holds, because $AB = \{A, B\}$ and $CE = \{C, E\}$ have no common point if the four points are different. So V2 asks nothing.
2. There are $8$ points and $28$ lines, and $7$ directions. The directions are the nonzero vectors of $\mathbb{F}_2^3$, and they form a Fano plane with $7$ new lines. So there are $15$ points and $35$ lines. This is $\mathbf{P}^3(\mathbb{F}_2)$ with the plane at infinity.
:::

::: solution exr:vebl-join-dimension
1. By @eq:vebl-dimension it is $1 + 2 - 0 = 3$.
2. The join has at most the dimension $5$, so the meet has at least the dimension $3 + 3 - 5 = 1$. The dimensions $1$, $2$ and $3$ are all possible. For $1$ take the subspaces on $e_1, \dots, e_4$ and on $e_3, \dots, e_6$, for $2$ those on $e_1, \dots, e_4$ and on $e_2, \dots, e_5$, and for $3$ two equal subspaces.
3. The two planes generate a subspace of dimension $2 + 2 + 1 = 5$. So the space has at least the dimension $5$.
:::

::: solution exr:vebl-even-girls
1. One on each day. These are $\{4, 8, 12\}$, $\{2, 8, 10\}$, $\{4, 10, 14\}$, $\{2, 12, 14\}$, $\{6, 8, 14\}$, $\{2, 4, 6\}$ and $\{6, 10, 12\}$, from day 1 to day 7.
2. A number is even if its last binary digit is $0$. If the digits are $x, y, z, w$, this is the equation $w = 0$. So these girls are the points of a plane of $\mathbf{P}^3(\mathbb{F}_2)$. It has $7$ lines, and each of them is one of the rows.
3. These are the numbers with the first digit $0$, so the plane $x = 0$. The rows are $\{1, 2, 3\}$, $\{1, 4, 5\}$, $\{1, 6, 7\}$, $\{3, 5, 6\}$, $\{3, 4, 7\}$, $\{2, 4, 6\}$ and $\{2, 5, 7\}$, again one on each day. By question 3 at the end of @sec:vebl-spreads this is so for each plane.
:::

::: solution exr:vebl-count-central
There are $q^3 + q^2 + q + 1$ planes $H$, as many as points. A plane has $q^2 + q + 1$ points $C$, and by @ex:vebl-central-three the group $\Gamma(C, H)$ has $q$ elements, so $q - 1$ elations. There are $q^3$ points $C$ off $H$, and then the group has $q - 1$ elements, so $q - 2$ homologies. An elation or a homology has only one axis and one centre by @cor:vebl-one-axis. So nothing is counted twice.

For $q = 2$ there are $15 \cdot 7 = 105$ elations and no homologies. For $q = 3$ there are $40 \cdot 13 \cdot 2 = 1040$ elations and $40 \cdot 27 = 1080$ homologies. For $q = 4$ there are $85 \cdot 21 \cdot 3 = 5355$ elations and $85 \cdot 64 \cdot 2 = 10880$ homologies.
:::

::: solution exr:vebl-pasch
Let $A, B, C, E$ be four different points, and let $O$ be on $AB$ and on $CE$. If $AB = CE$, all four points are on one line, and $AC$ and $BE$ are this line. Let $AB \ne CE$. If $O = A$, then $A$ is on $CE$, so $AC = CE$ contains $E$, and $E$ is also on $BE$. The cases in which $O$ is $B$, $C$ or $E$ are similar.

Now let $O$ be different from the four points. Then $O, B, E$ are not on one line, since otherwise $AB = OB = OE = CE$. The point $A$ is on the side $OB$ and $C$ is on the side $OE$, and both are different from $O$. So the line $AC$ meets the side $BE$.
:::

::: solution exr:vebl-meet-of-hyperplanes
Take a basis $C$ of $U$. It has $k + 1$ points. Extend it by points $A_1, \dots, A_r$ to a basis $B$ of $\mathcal{P}$. Then $r = (d + 1) - (k + 1) = d - k$. Let $H_i$ be generated by $B \setminus \{A_i\}$. It has the dimension $d - 1$, so it is a hyperplane. Let $W_j$ be generated by $B \setminus \{A_1, \dots, A_j\}$. We show by induction that $H_1 \cap \dots \cap H_j = W_j$. This is true for $j = 1$. Let it be true for $j < r$. The point $A_{j + 1}$ is in $W_j$ and not in $H_{j + 1}$. So $\langle W_j, H_{j + 1} \rangle = \mathcal{P}$, and by @eq:vebl-dimension $W_j \cap H_{j + 1}$ has the dimension $\dim W_j - 1 = \dim W_{j + 1}$. It contains $W_{j + 1}$, so it is equal to it. For $j = r$ we get $W_r = \langle C \rangle = U$.

If $W$ is any subspace and $H$ a hyperplane, then $\dim (W \cap H) \ge \dim W + (d - 1) - d = \dim W - 1$. So the meet of $s$ hyperplanes has at least the dimension $d - s$, and $s \ge d - k$ if this meet is $U$.
:::

::: solution exr:vebl-two-point-lines
1. Only one property needs a proof. Let $A \sim B$ and $B \sim C$ with three different points. If they are on one line, then $AC = AB$ has at least three points. If not, take a third point $X$ of $AB$ and a third point $Y$ of $BC$. The proof of @lem:vebl-triangle uses only V1 and V2. It gives a common point $Z$ of $XY$ and $AC$. If $Z = A$, then the line $XY$ contains $A$ and $X$, so it is $AB$, and $Y$ is on $AB$ and on $BC$. Then $Y = B$, which is false. In the same way $Z \ne C$. So $AC$ has a third point.
2. Let $A \sim B$ with $A \ne B$, and let $G$ be a third point of $AB$. Then $AG = AB$ has at least three points, so $G \sim A$. So the class contains the whole line $AB$, and this line has at least three points. V1 and V3 hold in the class, and V2 holds since the lines $AC$ and $BE$ in it are contained in the class. If $A$ and $B$ are in different classes, then $AB$ does not have three points.
3. V1 holds by the construction. For V2 let $A, B, C, E$ be four different points, and let $O$ be on $AB$ and on $CE$. If both lines are lines of the spaces, then they have the point $O$ in common. So they are in the same space, and V2 holds there. If $AB = \{A, B\}$ is a new line, then $O$ is $A$ or $B$. For $O = A$ the point $A$ is on $CE$. Then $AC = CE$ contains $E$, which is on $BE$. For $O = B$ the line $BE = CE$ contains $C$, which is on $AC$. The case that $CE$ is a new line is the same with other names.
:::

::: solution exr:vebl-dual-space
A hyperplane of $\mathbf{P}^n(D)$ belongs to a linear subspace of dimension $n$ of $V = D^{n + 1}$. This is the set of the columns $v$ with $av = 0$ for a row $a \ne 0$ with entries in $D$. Two rows $a$ and $b$ give the same hyperplane if and only if $b = \lambda a$ with $\lambda \ne 0$. So the hyperplanes correspond to the subspaces of dimension $1$ of the left vector space $V^*$ of all rows.

A subspace $W$ of dimension $n - 2$ belongs to a linear subspace $W'$ of $V$ of dimension $n - 1$. The rows $a$ with $av = 0$ for all $v \in W'$ form a subspace of $V^*$ of dimension $(n + 1) - (n - 1) = 2$. Conversely, a subspace of dimension $2$ of $V^*$ is spanned by two rows. Their common zeros form a linear subspace of dimension $n - 1$ of $V$, and the rows that are $0$ on it are again the given subspace, since the dimensions agree. So the new lines correspond to the subspaces of dimension $2$ of $V^*$.

A left vector space over $D$ is a right vector space over $D^{\mathrm{op}}$. So the new points and lines are those of $\mathbf{P}(V^*)$, which is isomorphic to $\mathbf{P}^n(D^{\mathrm{op}})$. It is a synthetic projective space by @prop:vebl-linear.
:::

::: solution exr:vebl-four-planes
1. Let $k$ have $q + 1$ points, and let $m$ be another line. If $k$ and $m$ are in one plane, then this is a projective plane, and by @thm:rpp-counts all its lines have the same number of points. If not, take points $A$ on $k$ and $B$ on $m$. The line $AB$ is in one plane with $k$ and in one plane with $m$. So $m$ has as many points as $AB$, and $AB$ as many as $k$.
2. For $d = 0$ there is one point. Let $d \ge 1$, let $H$ be a hyperplane and $O$ a point off $H$. Each point $P \ne O$ is on exactly one line through $O$, and this line has exactly one point in $H$ by @prop:vebl-hyperplane. So there are as many lines through $O$ as points in $H$, and each has $q$ points besides $O$. The number of points is $1 + q |H|$, and the statement follows by induction.
3. The planes $H_i$ and $H_j$ meet in the line through the two other points of the basis. Three of the planes meet in one point of the basis, and all four have no common point. So the points that are in exactly three of the planes are $A_1, \dots, A_4$. On each of the $6$ lines $A_i A_j$ there are $q - 1$ other points, and they are in exactly two planes. The plane $H_i$ has $q^2 + q + 1$ points, and $3 + 3(q - 1) = 3q$ of them are on the sides of its triangle. So $(q - 1)^2$ points are only in $H_i$. The number of points in none of the planes is
$$ q^3 + q^2 + q + 1 - 4 - 6(q - 1) - 4(q - 1)^2 = (q - 1)^3 . $$
For $q = 2$ the numbers are $1$, $4$, $6$ and $4$ for none, one, two and three planes. In the figure these are the middle, the points in the faces, the points on the edges, and the corners.
:::

::: solution exr:vebl-converse
1. Let $G$ be the common point of $k$ and $l$, and let $E$ be the plane that they generate. If $m$ does not contain $G$, then it meets $k$ and $l$ in two different points of $E$. So $m$ is in $E$, and all three lines are in one plane. If $m$ contains $G$, then $G$ is a common point.
2. The lines $PQ$ and $P'Q'$ meet, so there is a plane that contains both. It contains the lines $PP'$ and $QQ'$, so these lines meet. In the same way any two of the three lines $PP'$, $QQ'$, $RR'$ meet. Suppose that they are in one plane $F$. Then $F$ contains all six points, so it is the plane of $PQR$ and also the plane of $P'Q'R'$. But these are different. So by part 1 the three lines have a common point.
:::

::: solution exr:vebl-complex-spread
1. The lines of the spread are the subspaces of dimension $1$ of $\mathbb{F}_9^2$. One of them is $x_1 = x_2 = 0$, the multiples of $(0, 1)$. Each other one is spanned by exactly one vector $(1, c + di)$. This is the vector $(1, 0, c, d)$ over $\mathbb{F}_3$. Its product with $i$ is $(i, -d + ci)$, which is $(0, 1, -d, c)$. These two vectors span the subspace over $\mathbb{F}_3$.
2. The point belongs to the vector $(1 + i, 1)$. We need $(1 + i)(c + di) = 1$. Since $(1 + i)(1 - i) = 2$, the inverse of $1 + i$ is $(1 - i) / 2 = 2(1 - i) = 2 + i$. So $c = 2$ and $d = 1$. Check: $(1, 0, 2, 1) + (0, 1, -1, 2) = (1, 1, 1, 0)$.
3. Replace $\mathbb{F}_9$ by $\mathbb{C} = \{a + bi : a, b \in \mathbb{R}\}$. The same computation shows that the lines are the subspaces of dimension $1$ of $\mathbb{C}^2$. Each nonzero vector of $\mathbb{C}^2$ is in exactly one of them. So they are a spread of lines. Two of its lines have no common point, and two lines in one plane meet. So two of them are never in one plane.
:::

::: solution exr:vebl-spread-count
1. The numbers are $8$, $2$ and $1$, for each choice of the lines.
2. Each spread is in $30$ packings.
3. A spread has $5$ lines, so there are $56 \cdot 5 = 280$ pairs of a line and a spread that contains it. This is $35 \cdot 8$. A line meets $3 \cdot 6 = 18$ other lines, so it is disjoint from $35 - 1 - 18 = 16$ lines. The number of pairs of a spread and two of its lines in an order is $56 \cdot 5 \cdot 4 = 1120 = 35 \cdot 16 \cdot 2$. The program also finds that $6$ lines are disjoint from two given disjoint lines. For three lines in an order we get $56 \cdot 5 \cdot 4 \cdot 3 = 3360 = 35 \cdot 16 \cdot 6 \cdot 1$. A packing has $7$ spreads, and $240 \cdot 7 = 1680 = 56 \cdot 30$.
:::

::: solution exr:vebl-not-a-space
1. The five rows of day 1 contain each girl once, and so do the rows of each other day. We show that each pair walks together. For a pair of girls from $1$ to $7$ look at the difference of the numbers modulo $7$. It is $\pm 1$, $\pm 2$ or $\pm 3$, and it does not change from day to day. The pairs of the row $\{2, 3, 5\}$ have the differences $1$, $2$ and $3$, one of each kind. In seven days each of them runs through all seven pairs of its kind. For the girls from $8$ to $14$ the pairs $\{10, 11\}$, $\{12, 14\}$ and $\{9, 13\}$ of day 1 have the differences $1$, $2$ and $4 = -3$. For a pair $\{a, 7 + b\}$ with $a, b$ from $1$ to $7$ take $b - a$ modulo $7$. The seven pairs $\{1, 8\}$, $\{6, 14\}$, $\{4, 13\}$, $\{7, 10\}$, $\{7, 11\}$, $\{4, 9\}$ and $\{6, 12\}$ of day 1 have the values $0, 1, 2, 3, 4, 5, 6$. Girl $15$ walks with $1$ and $8$ on day 1, and so with each other girl once. So each pair comes at least once. There are $105$ pairs and $35 \cdot 3 = 105$ places for pairs, so each comes exactly once.
2. The rows with $1, 2$ and with $8, 14$ are $\{1, 2, 4\}$ on day 7 and $\{4, 8, 14\}$ on day 5. They meet in $4$. The rows with $1, 8$ and with $2, 14$ are $\{1, 8, 15\}$ on day 1 and $\{2, 11, 14\}$ on day 6. They have no common girl. So V2 fails for $A = 1$, $B = 2$, $C = 8$, $E = 14$.
3. No. In $\mathbf{P}^3(\mathbb{F}_2)$ the axiom V2 holds by @prop:vebl-linear, and this does not depend on the names of the points.
:::

::: solution exr:vebl-lean-line
```lean
import Mathlib

open Projectivization

theorem mem_line_iff {K V : Type*} [DivisionRing K] [AddCommGroup V] [Module K V]
    (u v w : V) (hu : u ≠ 0) (hv : v ≠ 0) (hw : w ≠ 0) :
    mk K w hw ∈ Subspace.span {mk K u hu, mk K v hv} ↔
      ∃ a b : K, a • u + b • v = w := by
  have hs : Subspace.span {mk K u hu, mk K v hv} =
      (Submodule.span K {u, v}).projectivization := by
    apply le_antisymm
    · rw [Subspace.span_le_subspace_iff]
      rintro _ (rfl | rfl)
      · exact (Submodule.mk_mem_projectivization_iff _ hu).2
          (Submodule.subset_span (by simp))
      · exact (Submodule.mk_mem_projectivization_iff _ hv).2
          (Submodule.subset_span (by simp))
    · rw [← Subspace.submodule.le_iff_le, Submodule.projectivization,
        OrderIso.apply_symm_apply, Submodule.span_le]
      rintro _ (rfl | rfl)
      · exact (Subspace.mem_submodule_iff _ hu).2
          (Subspace.subset_span _ (by simp))
      · exact (Subspace.mem_submodule_iff _ hv).2
          (Subspace.subset_span _ (by simp))
  rw [hs, Submodule.mk_mem_projectivization_iff, Submodule.mem_span_pair]
```

The first part shows two inclusions between subspaces. In each of them it is enough to look at the two points, or at the two vectors.
:::

::: solution exr:vebl-partial-spread
1. Two lines of a plane have a common point, so they are not disjoint.
2. Let there be ten disjoint lines. They cover $30$ points, so they leave out one point $P$. Let $H$ be a hyperplane that does not contain $P$. For example, let $H$ be generated by the other four points of a basis that contains $P$. It has $15$ points, and all of them are covered. If $a$ of the lines are contained in $H$, then the other $10 - a$ lines have one point in $H$. So $15 = 3a + (10 - a) = 10 + 2a$. But $15$ is odd, and this is a contradiction.
3. Let $U$ be a subspace of dimension $2$ of $\mathbb{F}_8$ over $\mathbb{F}_2$. The space $U \oplus \mathbb{F}_8$ has the dimension $5$. For $s \in \mathbb{F}_8$ let $L_s = \{(x, sx) : x \in U\}$, and let $L = \{(0, y) : y \in U\}$. These are nine subspaces of dimension $2$. If a vector $(x, y)$ with $x \ne 0$ is in $L_s$, then $s = y / x$. So it is in only one of the $L_s$, and it is not in $L$. A nonzero vector $(0, y)$ is in no $L_s$. So the nine lines are disjoint.
:::

::: solution exr:vebl-three-points
1. If one of $A, B, C$ is $0$, the statement is clear from the definition. If $A = B$, the left side is $C$. The right side is $A + (A + C)$. For $C = A$ this is $A = C$. For $C \ne A$ the third point of the line through $A$ and $A + C$ is $C$. The case $B = C$ is the same by symmetry, since $A + B = B + A$. If $A = C$, both sides are $A + (A + B)$ in some order. Now let the three points be different. If they are on one line, then $A + B = C$ and $B + C = A$, and both sides are $0$.

There remains the case that $A, B, C$ are not on one line. The four points $A$, $A + B$, $B + C$, $C$ are different. The line through $A$ and $A + B$ and the line through $B + C$ and $C$ meet in $B$. So by V2 the line $k$ through $A$ and $B + C$ meets the line $m$ through $A + B$ and $C$. This is the step that needs V2. The points of $k$ are $A$, $B + C$ and $A + (B + C)$. The points of $m$ are $A + B$, $C$ and $(A + B) + C$. The point $A$ is not on $m$, since otherwise $m = AB$ contains $C$. The point $C$ is not on $k$, since otherwise $k = BC$ contains $A$. The point $B + C$ is not on $m$, since otherwise $m = BC$ contains $A + B$, and then $BC$ and $AB$ meet in $A + B \ne B$. In the same way $A + B$ is not on $k$. So the common point is the third point of both lines, and the two sums are equal.

2. By part 1 the set $V$ is a group. It is commutative, and $A + A = 0$ for all $A$. So it is a vector space over $\mathbb{F}_2$ with $0 \cdot A = 0$ and $1 \cdot A = A$. A subspace of dimension $1$ is $\{0, A\}$, and we take it as the point $A$. The subspace spanned by two different points $A$ and $B$ is $\{0, A, B, A + B\}$, and its points are the points of the line $AB$. So $\mathcal{P} = \mathbf{P}(V)$.
:::

::: solution exr:vebl-infinite
1. Let $B$ be a basis of $U$, by @thm:vebl-basis. The point $P$ is not in $\langle B \rangle$, so $B \cup \{P\}$ is independent, by the first step in the proof of that theorem. Extend it to a basis $B'$ of $\mathcal{P}$, and let $H$ be generated by $B' \setminus \{P\}$. Then $U \subseteq H$. Since $B'$ is independent, $P \notin H$. Also $\langle H, P \rangle = \mathcal{P}$. If $H$ is empty, then $\mathcal{P} = \{P\}$, and $H$ is a hyperplane. Let $H$ have a point. A subspace that is larger than $H$ contains a point $Q \notin H$. By part 2 of @lem:vebl-join it contains $\langle H, Q \rangle = \langle H, P \rangle = \mathcal{P}$. So $H$ is a hyperplane.
2. Take all hyperplanes that contain $U$. Their intersection contains $U$. If $P$ is a point that is not in $U$, then by part 1 one of the hyperplanes does not contain $P$. So the intersection is $U$.
3. The polynomials with $p(t) = 0$ form a linear subspace $V_t$ of $V$. The constant $1$ is not in it, and each $p$ is $p(t)$ plus an element of $V_t$. So $V_t$ and the constants generate $V$, and $H_t$ is a hyperplane, as in part 1. A polynomial $p \ne 0$ has only finitely many zeros, so $[p]$ is not in all $H_t$. The points in $H_{t_1}, \dots, H_{t_r}$ are the multiples of $(x - t_1) \cdots (x - t_r)$, and these form a space of infinite dimension.
:::
