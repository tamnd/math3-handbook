---
title: Solutions
---

## Check yourself

::: answer chk:pltp-opening

1. A corner $x \in \{\pm 1\}^3$ goes to $(2, 0)$ if $x_1 - x_3 = 2$ and $x_2 = x_3$. The first condition gives $x_1 = 1$ and $x_3 = -1$, so only the corner $(1, -1, -1)$ goes there.
2. $(\frac12, \frac14, 0) = \frac12 e_1 + \frac14 e_2 + \frac18 e_3 + \frac18 (-e_3)$. The weights are $\ge 0$ and their sum is $1$.
3. The cross-polytope in $\mathbb{R}^4$ is the set of $x$ with $|x_1| + |x_2| + |x_3| + |x_4| \le 1$. This needs the $2^4 = 16$ inequalities $\langle \varepsilon, x \rangle \le 1$ with $\varepsilon \in \{\pm 1\}^4$. It has the $8$ corners $\pm e_i$.
:::

::: answer chk:pltp-elimination

1. The rows are $-t \le 0$, $x + t \le 1$ and $-x + t \le 1$. The coefficient of $t$ is negative in the first row and positive in the other two. The sums give $x \le 1$ and $-x \le 1$, so the projection is $[-1, 1]$.
2. One step gives $pq + r$ rows with $p + q + r = 10$. This is largest for $r = 0$ and $p = q = 5$, with $25$ rows.
3. Yes to both. The empty set is $\operatorname{conv} \varnothing$, and $\varnothing$ is a finite set. It is also the bounded set of solutions of the single row $\langle 0, x \rangle \le -1$.
:::

::: answer chk:pltp-main

1. The cone is the set of $x$ with $x_2 \ge |x_1|$. It is $\operatorname{pos}\{(1, 1), (-1, 1)\}$.
2. Take $y = (0, 1)$. Then $\langle (1, 0), y \rangle = 0 \le 0$, $\langle (2, -1), y \rangle = -1 \le 0$ and $\langle (1, 1), y \rangle = 1 > 0$. So case 2 of @cor:pltp-farkas holds, and case 1 fails.
3. The half-strip is $\operatorname{conv}\{(0, 0), (1, 0)\} + \operatorname{pos}\{(0, 1)\}$.
:::

::: answer chk:pltp-faces

1. Number the rows $1$, $2$, $3$. The vertices $0$, $e_1$ and $e_2$ have the active sets $\{1, 2\}$, $\{2, 3\}$ and $\{1, 3\}$. The edges $[0, e_1]$, $[0, e_2]$ and $[e_1, e_2]$ are $P_{\{2\}}$, $P_{\{1\}}$ and $P_{\{3\}}$. The triangle is $P_\varnothing$, and the empty face is $P_{\{1, 2, 3\}}$.
2. No. Only the row $x_1 \le 1$ is active at $(1, 0, 0)$. Its normal $e_1$ spans a space of rank $1 < 3$, so the point is not a vertex. It is the center of a facet.
3. The active rows at $(1, 1, 1)$ are $x_i \le 1$ for $i = 1, 2, 3$. By @lem:pltp-normal-cone the normal cone is $\operatorname{pos}\{e_1, e_2, e_3\}$, the set of $u$ with $u \ge 0$.
:::

::: answer chk:pltp-polar

1. By @thm:pltp-polar, part 1, the polar has the rows $-y_1 - y_2 \le 1$, $2y_1 - y_2 \le 1$ and $-y_1 + 2y_2 \le 1$. The pairs of rows meet at $(0, -1)$, $(-1, 0)$ and $(1, 1)$. So the polar is $\operatorname{conv}\{(1, 1), (0, -1), (-1, 0)\}$.
2. By @prop:pltp-polar-faces the faces of dimension $k$ of $P$ match the faces of dimension $3 - k$ of $P^\circ$. So the f-vector of $P^\circ$ is the reversed list, which is again $(5, 10, 10, 5)$.
3. It is both. Each vertex of a polygon lies in exactly two edges, and each edge is a segment, which is a simplex of dimension $1$.
:::

::: answer chk:pltp-fans

1. For the square, the four closed quadrants belong to the corners, the four rays $\operatorname{pos}\{\pm e_1\}$ and $\operatorname{pos}\{\pm e_2\}$ belong to the edges, and $\{0\}$ belongs to the square. For the segment, the half-planes $u_1 \le 0$ and $u_1 \ge 0$ belong to $0$ and $e_1$, and the line $u_1 = 0$ belongs to the segment.
2. The sum is $\frac12 (e_1 + e_2) + [-e_1, e_1] + [-e_2, e_2] + [-\frac12 (e_1 + e_2), \frac12 (e_1 + e_2)]$. By @prop:pltp-zonotope, $F(Z, u)$ is an edge if and only if $u$ is orthogonal to exactly one of $e_1$, $e_2$ and $e_1 + e_2$. This gives six rays, so there are $6$ edges.
3. Yes: for each $u$ the faces $F([0, 1]^2, u)$ and $F([0, 2] \times [0, 1], u)$ are both a corner, both an edge or both the rectangle. No: for $u = (1, 0)$ the square has an edge and $[0, 1] \times \{0\}$ has the vertex $(1, 0)$.
:::

::: answer chk:pltp-moving

1. Its apex lies in four facets, and $4 > 3$. With one row for each facet, the apex has four active rows. Their normals have rank $3$, so the apex is a vertex with more than $3$ active rows.
2. With the rows in the order $x_1 \le 1$, $-x_1 \le 1$, $x_2 \le 1$, $-x_2 \le 1$, $P(t) = [-1 - t_2, 1 + t_1] \times [-1 - t_4, 1 + t_3]$. It is a rectangle with interior points if and only if $t_1 + t_2 > -2$ and $t_3 + t_4 > -2$. Then it has the fan of the square.
3. The point $x_J(t)$ involves only the $t_j$ with $j \in J$, so $\langle u_i, x_J(t(s)) \rangle - h_i$ is a combination of $1$ and the $s^j$ with $j \in J$. Since $i \notin J$, the term $-s^i$ cannot cancel.
:::

::: answer chk:pltp-examples

1. $h_Z(u) = |u_1| + |u_2| + |u_1 + u_2|$. The sign patterns of $(u_1, u_2, u_1 + u_2)$ for $u$ off the three lines give the vertices $\pm(2, 2)$, $\pm(2, 0)$ and $\pm(0, 2)$. For example $u_1 > 0 > u_2$ and $u_1 + u_2 > 0$ give $e_1 - e_2 + (e_1 + e_2) = (2, 0)$.
2. Both points map $\{1, 2\}$ onto $\{1, 2\}$, coordinate $3$ to $3$ and coordinate $4$ to $4$. The least face with both points belongs to $(\{1, 2\}, \{3\}, \{4\})$. It has dimension $4 - 3 = 1$, so it is the edge between them.
3. $B_2$ is the set of matrices with the rows $(t, 1 - t)$ and $(1 - t, t)$ for $t \in [0, 1]$. So $F_{11} = F_{22} = \{ P_{(2,1)} \}$ and $F_{12} = F_{21} = \{ P_{(1,2)} \}$.
:::

## Exercises

::: solution exr:pltp-five-points
The point $(1, 1)$ is $\frac13 ((0, 0) + (2, 0) + (1, 3))$, so the hull is $P = \operatorname{conv}\{(0, 0), (2, 0), (3, 2), (1, 3)\}$. Let $Q$ be the set of solutions of

$$ -y \le 0 , \qquad y - 3x \le 0 , \qquad 2x - y \le 4 , \qquad x + 2y \le 7 . $$

The four points satisfy the four rows, so $P \subseteq Q$. On $Q$ we have $y \ge 0$, $x \ge y/3 \ge 0$ and $x \le 7$, so $Q$ is bounded. By @prop:pltp-faces, part 4, a vertex of $Q$ has two independent active rows. The six pairs of rows meet at $(0, 0)$, $(2, 0)$, $(7, 0)$, $(-4, -12)$, $(1, 3)$ and $(3, 2)$. The points $(7, 0)$ and $(-4, -12)$ fail a row. So the vertices of $Q$ are among the four points, and $Q = \operatorname{conv} \operatorname{vert} Q \subseteq P$.

So $P = Q$. Its vertices are $(0, 0)$, $(2, 0)$, $(3, 2)$ and $(1, 3)$, since each of them lies in $Q$ with two independent active rows. Each row holds with equality at two vertices, so it gives an edge, that is, a facet. By @thm:pltp-facets, part 2, these four rows are the facet inequalities. Our program finds the same four rows.
:::

::: solution exr:pltp-four-rows
The set is bounded, since $0 \le x_1 \le 2$ and $0 \le x_2 \le 2$ on it. By @prop:pltp-faces, part 4, the vertices are the points of the set with two independent active rows. The six pairs of rows give:

- $x_1 = 0$, $x_2 = 0$: the point $(0, 0)$;
- $x_1 = 0$, $x_1 + 2x_2 = 4$: the point $(0, 2)$;
- $x_1 = 0$, $3x_1 + x_2 = 6$: the point $(0, 6)$, which fails $x_1 + 2x_2 \le 4$;
- $x_2 = 0$, $x_1 + 2x_2 = 4$: the point $(4, 0)$, which fails $3x_1 + x_2 \le 6$;
- $x_2 = 0$, $3x_1 + x_2 = 6$: the point $(2, 0)$;
- $x_1 + 2x_2 = 4$, $3x_1 + x_2 = 6$: then $x_2 = 6 - 3x_1$ and $x_1 + 12 - 6x_1 = 4$, so the point is $(\frac85, \frac65)$.

So the vertices are $(0, 0)$, $(0, 2)$, $(2, 0)$ and $(\frac85, \frac65)$. Our program finds the same list.
:::

::: solution exr:pltp-hexagon-polar
Let $v_k = (\cos(k\pi/3), \sin(k\pi/3))$. The hexagon $H$ contains the disc of radius $\cos(\pi/6) = \frac{\sqrt3}{2}$, so $0 \in \operatorname{int} H$. By @thm:pltp-polar, part 1, $H^\circ = \{ y : \langle v_k, y \rangle \le 1, \ k = 0, \dots, 5 \}$.

Let $w_k = \frac{2}{\sqrt3} (\cos(\pi/6 + k\pi/3), \sin(\pi/6 + k\pi/3))$. The angle between $w_k$ and $v_j$ is $\pm\pi/6$, $\pm\pi/2$ or $\pm 5\pi/6$. So $\langle v_j, w_k \rangle$ is $1$ for $j = k, k + 1$, and it is $0$ or $-1$ for the other $j$. So $w_k \in H^\circ$ with two independent active rows, and $w_k$ is a vertex by @prop:pltp-faces, part 4. The rows $k$ and $k + 2$ meet at a point of length $2$ in the direction of $v_{k+1}$, which fails row $k + 1$. The rows $k$ and $k + 3$ are parallel.

So $H^\circ = \operatorname{conv}\{w_0, \dots, w_5\}$. It is the regular hexagon $H$ turned by $\pi/6$ and scaled by $\frac{2}{\sqrt3}$. For example $w_0 = (1, \frac{1}{\sqrt3})$ and $w_1 = (0, \frac{2}{\sqrt3})$.
:::

::: solution exr:pltp-cross-facets
Let $C = \operatorname{conv}\{\pm e_1, \dots, \pm e_n\}$ and $Q = \{ x : |x_1| + \dots + |x_n| \le 1 \}$. The set $Q$ is convex and contains the points $\pm e_i$, so $C \subseteq Q$. Conversely, let $x \in Q$ and $s = \sum_i |x_i|$. Then

$$ x = \sum_i |x_i| \operatorname{sgn}(x_i) e_i + (1 - s) \Big( \tfrac12 e_1 + \tfrac12 (-e_1) \Big) $$

is a convex combination of the points $\pm e_i$, so $x \in C$. Thus $C$ is the set of solutions of the $2^n$ rows $\langle \varepsilon, x \rangle \le 1$ with $\varepsilon \in \{\pm 1\}^n$.

Fix $\varepsilon$. On the points $\pm e_i$ the value of $\langle \varepsilon, \cdot \rangle$ is $\pm \varepsilon_i$, so $h_C(\varepsilon) = 1$, and the maximum is reached exactly at the $n$ points $\varepsilon_i e_i$. By @prop:pltp-faces, part 4, $F(C, \varepsilon) = \operatorname{conv}\{\varepsilon_1 e_1, \dots, \varepsilon_n e_n\}$. These $n$ points are affinely independent, so the face is a simplex of dimension $n - 1$, that is, a facet. By @thm:pltp-facets, part 2, each facet is one of these $2^n$ faces, and they are distinct. So the facets are the $2^n$ simplices $\operatorname{conv}\{\varepsilon_i e_i\}$, with the inequalities $\langle \varepsilon, x \rangle \le 1$.
:::

::: solution exr:pltp-segments
A segment $[p, q]$ is $\frac12(p + q) + [-a, a]$ with $a = \frac12 (q - p)$. So a sum of segments is a zonotope $c + \sum_i [-a_i, a_i]$, and by @prop:pltp-zonotope its faces are $F(Z, u) = c + \sum_i \operatorname{sgn}\langle a_i, u \rangle a_i + \sum_{\langle a_i, u \rangle = 0} [-a_i, a_i]$.

Two segments. If $a_1$ and $a_2$ are independent, the sum is the parallelogram with the corners $c \pm a_1 \pm a_2$. If they are dependent, the sum is a segment parallel to them, or a point if $a_1 = a_2 = 0$.

Three segments with pairwise independent directions. The three lines $a_i^\perp$ are distinct, so they cut the plane into six open sectors. For $u$ in a sector, $F(Z, u)$ is the point $v_s = c + \sum_i s_i a_i$, where $s_i = \operatorname{sgn}\langle a_i, u \rangle$. Different sectors give different sign lists $s$. If $s' \ne s$, then $\langle v_{s'}, u \rangle < \langle c, u \rangle + \sum_i |\langle a_i, u \rangle| = h_Z(u)$ for $u$ in the sector of $s$, so $v_{s'} \ne v_s$. So $Z$ has six vertices. On each of the six rays of the lines, $F(Z, u)$ is an edge, a translate of $[-a_i, a_i]$. So the sum is a hexagon with $Z = 2c - Z$, whose opposite edges are parallel and have the same length.
:::

::: solution exr:pltp-compute-elimination
Write the rows as $-z \le 0$, $x + z \le 2$, $y + z \le 2$, $x + y - z \le 1$, $-x \le 0$ and $-y \le 0$. The coefficient of $z$ is positive in rows 2 and 3, negative in rows 1 and 4, and $0$ in rows 5 and 6. By @thm:pltp-fourier-motzkin the projection has the $2 \cdot 2 + 2 = 6$ rows

$$ x \le 2 , \quad y \le 2 , \quad 2x + y \le 3 , \quad x + 2y \le 3 , \quad x \ge 0 , \quad y \ge 0 . $$

These come from the sums of rows 2 and 1, 3 and 1, 2 and 4, and 3 and 4.

The rows $2x + y \le 3$ and $y \ge 0$ give $x \le \frac32$, so the row $x \le 2$ can go. In the same way $y \le 2$ can go. The four other rows hold with equality on the edges from $(0, 0)$ to $(0, \frac32)$, from $(0, 0)$ to $(\frac32, 0)$, from $(\frac32, 0)$ to $(1, 1)$ and from $(0, \frac32)$ to $(1, 1)$. By @thm:pltp-facets, part 2, each of them is needed. The vertices of the projection are $(0, 0)$, $(0, \frac32)$, $(\frac32, 0)$ and $(1, 1)$. For example $(1, 1)$ comes from the point $(1, 1, 1)$.

The program in `examples/G26/polytopes` checks this in its test `TestExercises`. It eliminates $z$ with exact rational arithmetic, finds the six rows above and the four vertices, and finds the same vertices after it drops $x \le 2$ or $y \le 2$.

```go
six := []Ineq{
	ineq(0, 0, 0, -1), ineq(2, 1, 0, 1), ineq(2, 0, 1, 1),
	ineq(1, 1, 1, -1), ineq(0, -1, 0, 0), ineq(0, 0, -1, 0),
}
out := Eliminate(six, 2)
same(t, "exercise 6: vertices", Vertices(out, 2), "[(0, 0) (0, 3/2) (3/2, 0) (1, 1)]")
```

Here `ineq(b, a...)` is the row $\langle a, x \rangle \le b$, and the coordinate with the index $2$ is $z$.
:::

::: solution exr:pltp-farkas-rows
If $\lambda \ge 0$ has $\sum_i \lambda_i a_i = 0$ and $\sum_i \lambda_i b_i < 0$, and $x$ solves the rows, then $0 = \langle \sum_i \lambda_i a_i, x \rangle = \sum_i \lambda_i \langle a_i, x \rangle \le \sum_i \lambda_i b_i < 0$. This is false, so there is no solution.

Conversely, suppose that no such $\lambda$ exists. Apply @cor:pltp-farkas in $\mathbb{R}^{n+1}$ to the vectors $(a_i, b_i)$ and $(0, -1)$. Case 1 would give $\lambda \ge 0$ with $\sum_i \lambda_i a_i = 0$ and $\sum_i \lambda_i b_i = -1$, which we excluded. So case 2 holds: there is $(y, s)$ with $\langle a_i, y \rangle + s b_i \le 0$ for all $i$ and $-s > 0$. Let $x = y / (-s)$. Then $\langle a_i, x \rangle - b_i \le 0$ for all $i$, so $x$ is a solution.
:::

::: solution exr:pltp-products
For a polytope $K$ with $0 \in \operatorname{int} K$ we have $K^\circ = \{ y : h_K(y) \le 1 \}$, $h_K(0) = 0$, and $h_K(y) > 0$ for $y \ne 0$, since $\varepsilon y / |y| \in K$ for a small $\varepsilon > 0$.

By @prop:cvxh-combinations, a point of $P \oplus Q$ is a convex combination $\sum_k \alpha_k (x_k, 0) + \sum_l \beta_l (0, w_l)$. With $t = \sum_k \alpha_k$ this is $(t x, (1 - t) w)$ with $x \in P$, $w \in Q$ and $t \in [0, 1]$. So $P \oplus Q = \{ (t x, (1 - t) w) : x \in P, \ w \in Q, \ t \in [0, 1] \}$, and the same holds for $P^\circ \oplus Q^\circ$.

First identity. A point $(y, z)$ lies in $(P \times Q)^\circ$ if and only if $\langle x, y \rangle + \langle w, z \rangle \le 1$ for all $x \in P$ and $w \in Q$, that is, $h_P(y) + h_Q(z) \le 1$. If $(y, z) = (t y', (1 - t) z')$ with $y' \in P^\circ$ and $z' \in Q^\circ$, then $h_P(y) + h_Q(z) = t h_P(y') + (1 - t) h_Q(z') \le 1$. Conversely, let $\alpha = h_P(y)$ and $\beta = h_Q(z)$ with $\alpha + \beta \le 1$, and let $t = \alpha$. If $t > 0$, let $y' = y / t$, so $h_P(y') = 1$. If $t = 0$, then $y = 0$, and let $y' = 0$. In both cases $y' \in P^\circ$ and $y = t y'$. Since $\beta \le 1 - t$, the same steps give $z' \in Q^\circ$ with $z = (1 - t) z'$. So $(P \times Q)^\circ = P^\circ \oplus Q^\circ$.

Second identity. By @thm:pltp-polar, part 1, $P^\circ$ and $Q^\circ$ are polytopes with $0$ in the interior. The first identity for them and part 2 give $(P^\circ \times Q^\circ)^\circ = P^{\circ\circ} \oplus Q^{\circ\circ} = P \oplus Q$. The product $P^\circ \times Q^\circ$ is a polytope by @cor:pltp-operations, with $0$ in the interior. So by part 2, $(P \oplus Q)^\circ = (P^\circ \times Q^\circ)^{\circ\circ} = P^\circ \times Q^\circ$.
:::

::: solution exr:pltp-lean-interval
The set $[\min s, \max s]$ is convex and contains $s$, so it contains the hull. Conversely, the hull contains the two points $\min s$ and $\max s$ of $s$, so it contains the segment between them, which is the interval. In Mathlib, `Finset.min'` and `Finset.max'` are the least and the largest element of a nonempty finite set. The code below runs on our test machine with Mathlib.

```lean
import Mathlib.Analysis.Convex.Birkhoff

open Set

theorem convexHull_finset_eq_Icc (s : Finset ℝ) (hs : s.Nonempty) :
    convexHull ℝ (s : Set ℝ) = Icc (s.min' hs) (s.max' hs) := by
  apply Subset.antisymm
  · apply convexHull_min _ (convex_Icc _ _)
    intro x hx
    exact ⟨s.min'_le x hx, s.le_max' x hx⟩
  · rw [← segment_eq_Icc (s.min'_le _ (s.max'_mem hs))]
    exact segment_subset_convexHull (s.min'_mem hs) (s.max'_mem hs)
```
:::

::: solution exr:pltp-simple-and-simplicial
We use three facts about a polytope $P$ and a face $G$ of $P$.

(a) A face $K$ of $P$ with $K \subseteq G$ is a face of $G$. Indeed, if $K = F(P, u)$ is not empty, then the points of $K$ reach $h_P(u) \ge h_G(u)$, so $F(G, u) = G \cap K = K$.

(b) Let $G = \operatorname{conv}\{p_0, \dots, p_k\}$ with affinely independent points. For each $i$ there is an affine function $g$ on $\mathbb{R}^n$ with $g(p_i) = 1$ and $g(p_l) = 0$ for $l \ne i$. It is $\ge 0$ on $G$. So $\operatorname{conv}\{p_l : l \ne i\}$ is the face of $G$ where $g$ is least, and $\{p_i\}$ is the face where $g$ is largest. So the vertices of $G$ are $p_0, \dots, p_k$. By @prop:pltp-faces, part 4, a facet of $G$ is the hull of the vertices in it. It misses at least one vertex and needs $k$ of them, so it is some $\operatorname{conv}\{p_l : l \ne i\}$.

(c) If $F$ and $G$ are faces of $P$ and $F \subsetneq G$, then $\dim F < \dim G$, by (a) and @prop:pltp-faces, part 3.

Now let $P$ be simple and simplicial with $\dim P = d \ge 3$, and $A = \operatorname{aff} P$. Let $F$ be a facet, with the vertices $w_1, \dots, w_d$. By (b) and @prop:pltp-faces, part 5, $R_i = \operatorname{conv}\{w_l : l \ne i\}$ is a ridge of $P$. By @prop:pltp-ridge it lies in exactly one facet $G_i \ne F$. By (a) and (b), the $w_l$ with $l \ne i$ are vertices of the simplex $G_i$, so $G_i = \operatorname{conv}(R_i \cup \{y_i\})$ for one more vertex $y_i$. If $y_i \in F$, then $G_i \subseteq F$, and (c) gives $G_i = F$. So $y_i \notin F$.

The face $G_i \cap F$ contains $R_i$ and is not $F$, by (c). By (c) and (b) it is $R_i$. So the facets $G_1, \dots, G_d$ are distinct. The vertex $w_j$ lies in $F$ and in the $d - 1$ facets $G_i$ with $i \ne j$. Since $P$ is simple, these are all the facets that contain $w_j$.

Fix $i \ne k$. By (b), $Q = \operatorname{conv}(\{w_l : l \ne i, k\} \cup \{y_i\})$ is a facet of $G_i$, so it is a ridge of $P$. Let $H$ be the second facet that contains $Q$. Since $d \ge 3$, there is a $j \notin \{i, k\}$, and $w_j \in Q \subseteq H$. So $H$ is $F$ or some $G_l$ with $l \ne j$. Now $H \ne F$, since $y_i \in H$, and $H \ne G_i$. So $H = G_l$ with $l \ne i$. The face $G_l \cap F = R_l$ contains all $w_m$ with $m \ne i, k$, so $l = k$. Then $y_i$ is a vertex of $P$ in $G_k$, so it is a vertex of $G_k$, and $y_i \notin F$ gives $y_i = y_k$.

So all $y_i$ are one point $y$. Let $T = \operatorname{conv}\{w_1, \dots, w_d, y\} \subseteq P$. The point $y$ is not in $\operatorname{aff} F$, since $P \cap \operatorname{aff} F = F$. So $T$ is a simplex of dimension $d$, and $\operatorname{aff} T = A$. By (b) its facets are $F$ and the $G_i$. For each of these facets $G$ of $P$, choose $u_G$ with $G = F(P, u_G)$. Since $G \subseteq T \subseteq P$, we get $h_T(u_G) = h_P(u_G)$ and $F(T, u_G) = T \cap G = G$. By @thm:pltp-facets, part 1, for $T$,

$$ T = A \cap \{ x : \langle x, u_G \rangle \le h_P(u_G) \text{ for } G = F, G_1, \dots, G_d \} . $$

Each of these rows holds on $P$, so $P \subseteq T$. Thus $P = T$ is a simplex. For $d = 2$ the claim fails, since each polygon is simple and simplicial.
:::

::: solution exr:pltp-birkhoff-edges
Write $B_n$ with the rows $-x_{ij} \le 0$, and write each of the $2n$ equations for the sums as two rows. Let $\sigma \ne \tau$, $M = \frac12 (P_\sigma + P_\tau)$, and let $S$ be the set of $(i, j)$ with $j = \sigma(i)$ or $j = \tau(i)$. The active rows at $M$ are the equations and the rows $-x_{ij} \le 0$ with $(i, j) \notin S$. By @prop:pltp-faces, part 2, the face $G = \{ X \in B_n : x_{ij} = 0 \text{ for } (i, j) \notin S \}$ has $M$ in its relative interior. Each face $F$ with $M \in F$ has $I(F) \subseteq I(M)$, so $F = P_{I(F)} \supseteq G$.

By @thm:pltp-birkhoff, part 1, and @prop:pltp-faces, part 4, the vertices of $G$ are the $P_\rho$ with $\rho(i) \in \{\sigma(i), \tau(i)\}$ for all $i$. Let $\pi = \sigma^{-1}\tau$. If $\sigma(i) = \tau(i)$, then row $i$ and column $\sigma(i)$ have one entry in $S$, so $\rho(i) = \sigma(i)$. The other rows and columns form a graph with the edges in $S$, in which each node has two edges. From row $i$, the edge $(i, \tau(i))$ and then the edge of $\sigma$ in column $\tau(i)$ lead to row $\sigma^{-1}\tau(i) = \pi(i)$. So the cycles of the graph match the cycles of $\pi$ of length at least $2$. In each such cycle, $\rho$ takes all its $\sigma$ edges or all its $\tau$ edges. So $G$ has $2^r$ vertices, where $r$ is the number of these cycles of $\pi$.

If $r = 1$, then $G$ has only the vertices $P_\sigma$ and $P_\tau$, so $G = [P_\sigma, P_\tau]$ is an edge. If $r \ge 2$, suppose that $[P_\sigma, P_\tau]$ is a face. It contains $M$, so it contains $G$ and its $2^r \ge 4$ vertices. But each point of the segment other than $P_\sigma$ and $P_\tau$ is not an extreme point of $B_n$. This is a contradiction, so $[P_\sigma, P_\tau]$ is not an edge.

In $S_3$, each $\pi \ne \mathrm{id}$ is a transposition or a $3$-cycle, so it is one cycle. So each pair of the six vertices of $B_3$ spans an edge, and $f_1(B_3) = \binom{6}{2} = 15$. This agrees with the f-vector $(6, 15, 18, 9)$ that our program finds.
:::

::: solution exr:pltp-permutahedron-rows
Let $Q$ be the set on the right side, and let $H$ be the hyperplane $\sum_i x_i = n(n + 1)/2$. For each vertex $p = (\sigma(1), \dots, \sigma(n))$, the sum of all coordinates is $1 + \dots + n$. For $S$ with $|S| = k$, the numbers $p_i$ with $i \in S$ are $k$ distinct positive integers, so their sum is at least $1 + \dots + k = k(k + 1)/2$. The set $Q$ is convex, so $\Pi_n \subseteq Q$.

Conversely, $\Pi_n \subseteq H$ and $\dim \Pi_n = n - 1$ by @prop:pltp-permutahedron, part 2, so $\operatorname{aff} \Pi_n = H$. In the proof of part 2, the face $F(\Pi_n, u)$ depends only on the ordered partition into the level sets of $u$, and the facets belong to the partitions $(S, S')$ with two blocks. The vector $u = -\mathbb{1}_S$, with the coordinate $-1$ on $S$ and $0$ elsewhere, has these level sets. So each facet is $F(\Pi_n, -\mathbb{1}_S)$ for some $S$. Its value $h_{\Pi_n}(-\mathbb{1}_S)$ is the largest value of $-\sum_{i \in S} p_i$ at a vertex, which is $-|S|(|S| + 1)/2$. So the facet row is $\sum_{i \in S} x_i \ge |S|(|S| + 1)/2$. By @thm:pltp-facets, part 1, $\Pi_n$ is the set of points of $H$ that satisfy these rows. Each of them is a row of $Q$, so $Q \subseteq \Pi_n$.
:::

::: solution exr:pltp-line-free
Let $P = \{ x : \langle a_i, x \rangle \le b_i, \ i = 1, \dots, m \}$ be nonempty with no line. Choose $x \in P$ for which the rank $k$ of $\{ a_i : i \in I(x) \}$ is largest. Suppose that $k < n$. By @thm:rank-nullity there is a $w \ne 0$ with $\langle a_i, w \rangle = 0$ for all $i \in I(x)$. If $\langle a_j, w \rangle = 0$ for all $j$, then the line $x + \mathbb{R} w$ lies in $P$, which is false. So, after we change $w$ to $-w$ if necessary, some $j$ has $\langle a_j, w \rangle > 0$.

Let $t^*$ be the least of the numbers $(b_j - \langle a_j, x \rangle) / \langle a_j, w \rangle$ over the $j$ with $\langle a_j, w \rangle > 0$. These $j$ are not in $I(x)$, so $t^* > 0$. The point $y = x + t^* w$ satisfies all rows. The rows of $I(x)$ stay active, and one more row $j$ with $\langle a_j, w \rangle \ne 0$ becomes active. Each combination of the $a_i$ with $i \in I(x)$ is orthogonal to $w$, so $a_j$ is not such a combination. Then the active rows at $y$ have rank at least $k + 1$, which contradicts the choice of $x$. So $k = n$.

For $u = \sum_{i \in I(x)} a_i$ we get $\langle z, u \rangle \le \sum_{i \in I(x)} b_i$ for $z \in P$, with equality only at $z = x$, since the active normals span $\mathbb{R}^n$. So $F(P, u) = \{x\}$, and $P$ has a vertex.
:::

::: solution exr:pltp-simplex-section
Let $P \subseteq \mathbb{R}^n$ be a polytope with interior points. By @thm:pltp-main, $P = \{ x : \langle a_i, x \rangle \le b_i, \ i = 1, \dots, m \}$. A row with $a_i = 0$ is $0 \le b_i$, which holds, so we drop it and take all $a_i \ne 0$.

Step 1: $\operatorname{pos}\{a_1, \dots, a_m\} = \mathbb{R}^n$. If some $b$ is not in this cone, @cor:pltp-farkas gives a $y$ with $\langle a_i, y \rangle \le 0$ for all $i$ and $\langle b, y \rangle > 0$. Then $y \ne 0$ and $x + t y \in P$ for $x \in P$ and all $t \ge 0$. This is false, since $P$ is bounded.

Step 2: some $\lambda$ with all $\lambda_i > 0$ has $\sum_i \lambda_i a_i = 0$. By step 1, for each $j$ we have $-a_j = \sum_i \mu^{(j)}_i a_i$ with $\mu^{(j)} \ge 0$. The sum over $j$ gives $\sum_i (1 + \sum_j \mu^{(j)}_i) a_i = 0$.

Step 3. Let $s(x) = (b_1 - \langle a_1, x \rangle, \dots, b_m - \langle a_m, x \rangle)$, an affine map from $\mathbb{R}^n$ to $\mathbb{R}^m$. By step 1 the $a_i$ span $\mathbb{R}^n$, so $s$ is injective. Its image $L$ is an affine subspace, and $s(P) = L \cap \{ z : z \ge 0 \}$. By step 2, $\sum_i \lambda_i s_i(x) = \sum_i \lambda_i b_i =: c$ for all $x$. For $x \in \operatorname{int} P$ all rows are strict, since $x + \varepsilon a_i \in P$ for a small $\varepsilon > 0$. So $c > 0$. Let

$$ \Delta = \{ z \in \mathbb{R}^m : z \ge 0, \ \textstyle\sum_i \lambda_i z_i = c \} = \operatorname{conv}\{ (c / \lambda_1) e_1, \dots, (c / \lambda_m) e_m \} , $$

a simplex of dimension $m - 1$. Then $s(P) = L \cap \Delta$, and $P$ is the image of the section $L \cap \Delta$ under the injective affine map $s^{-1} : L \to \mathbb{R}^n$.
:::

::: solution exr:pltp-simplex-projection
Let $P$ be a nonempty polytope. By @thm:pltp-main, $P = \operatorname{conv}\{v_1, \dots, v_k\}$. Let $\Delta = \operatorname{conv}\{e_1, \dots, e_k\} \subseteq \mathbb{R}^k$, a simplex, and let $M$ be the linear map with $M e_i = v_i$. A linear map keeps convex combinations, so by @prop:cvxh-combinations $M \Delta = \operatorname{conv}\{v_1, \dots, v_k\} = P$.

Now let $P = -P$. Then $P = \operatorname{conv}\{-v_1, \dots, -v_k\}$ too, so $P = \operatorname{conv}\{\pm v_1, \dots, \pm v_k\}$. The same map $M$ sends the cross-polytope $\operatorname{conv}\{\pm e_1, \dots, \pm e_k\}$ onto $\operatorname{conv}\{\pm v_1, \dots, \pm v_k\} = P$.
:::

::: solution exr:pltp-zonotope-three
We prove more: if $P \subseteq \mathbb{R}^n$ is a nonempty polytope and each face of $P$ of dimension $2$ is centrally symmetric, then $P$ is a zonotope. In $\mathbb{R}^3$ with $\dim P = 3$, the faces of dimension $2$ are the facets. A point and a segment are also centrally symmetric. We use (a) of the solution of @exr:pltp-simple-and-simplicial and these three facts.

(b) For each $u_0$ there is an $\varepsilon > 0$ with $F(P, u) \subseteq F(P, u_0)$ for $|u - u_0| < \varepsilon$. If $F(P, u_0) = P$, there is nothing to prove. Otherwise let $R > 0$ bound $|v|$ over the vertices, and let $\delta > 0$ be the least gap $h_P(u_0) - \langle v, u_0 \rangle$ over the vertices $v \notin F(P, u_0)$. For $|u - u_0| < \delta / (2R)$, such a $v$ has $\langle v, u \rangle < h_P(u_0) - \delta/2 < \langle w, u \rangle$ for each vertex $w \in F(P, u_0)$. So $F(P, u)$ has no vertex outside $F(P, u_0)$, and @prop:pltp-faces, part 4, gives the claim.

(c) If all edges of a polytope $F$ are parallel to a linear subspace $V$, then $x - y \in V$ for all $x, y \in F$. We use induction on $k = \dim F$. For $k \le 1$, $F$ is a point or itself an edge. Let $k \ge 2$, $A = \operatorname{aff} F$ and $D = A - A$. If $F$ has no facet, then $F = A$ by @thm:pltp-facets, part 1, which is false. Each facet $G$ is a polytope whose edges are edges of $F$, so by induction its space $D_G = \operatorname{aff} G - \operatorname{aff} G$ lies in $V$. If the spaces $D_G$ span $D$, then $D \subseteq V$. If not, they lie in a hyperplane $W$ of $D$, so all $D_G = W$, since $\dim D_G = k - 1$. Take $w \in W$ with $w \ne 0$. The vector $u_G$ of @thm:pltp-facets is orthogonal to $D_G$, so part 1 gives $F + t w \subseteq F$ for all $t$. This is false, since $F$ is bounded.

(d) Let $H_1, \dots, H_k$ be distinct hyperplanes through $0$ in a space $E$ of dimension $m$, and $O$ the set of points in no $H_j$. Let $\varphi$ be locally constant on $O$. Suppose that each point $w$ in exactly one $H_j$ has a ball $B$ about it with $\varphi$ constant on $B \setminus H_j$. Then $\varphi$ is constant. Proof: let $u, u' \in O$. Each space $H_j \cap H_l$ with $j \ne l$ has dimension $m - 2$, so it spans with $u$ a space $S_{jl}$ of dimension at most $m - 1$. Choose $y$ in a small ball about $u'$ in $O$ and off all $S_{jl}$. The segment $[u, y]$ meets each $H_j$ at most once and misses all $H_j \cap H_l$. On a segment in $O$, the set where $\varphi$ takes a given value is open and closed, so $\varphi$ is constant there. So $\varphi(u') = \varphi(y)$, and along $[u, y]$ the ball condition joins the values on both sides of each crossing. So $\varphi(u) = \varphi(y)$.

Now let $\ell_1, \dots, \ell_k$ be the distinct lines through $0$ that are parallel to edges of $P$. If $k = 0$, then $P$ is a point by (c). Let $H_i = \ell_i^\perp$, and let $U$ be the set of $u$ in no $H_i$.

Step 1. For $u \in U$, $F(P, u)$ is a vertex. Each edge of $F(P, u)$ is an edge of $P$ on which $\langle \cdot, u \rangle$ is constant, so $u$ would lie in some $H_i$. By (c) with $V = \{0\}$, $F(P, u)$ is a point.

Step 2. Fix $i$, and let $W_i$ be the set of points of $H_i$ in no $H_j$ with $j \ne i$. For $u \in W_i$, the edges of $F(P, u)$ are parallel to $\ell_i$, so by (c) $F(P, u)$ is a vertex or an edge parallel to $\ell_i$. Let $\lambda(u)$ be its length. If $u \in H_i$ is near $u_0 \in W_i$ and $F(P, u_0)$ is an edge $E$, then $F(P, u) \subseteq E$ by (b), and $\langle \cdot, u \rangle$ is constant on $E$, so $F(P, u) = E$. So $\lambda$ is locally constant on $W_i$. In $H_i$, the sets $H_i \cap H_j$ are hyperplanes, which we call walls. Let $w$ lie on exactly one wall $H_i \cap H_j$. Then $w \in H_l$ only if $\ell_l \subseteq D = \ell_i + \ell_j$. Let $G = F(P, w)$. Its edges lie in $D$, so by (c) $\dim G \le 2$ and $x - y \in D$ for $x, y \in G$. Choose $z \in H_i \setminus H_j$ and $b \in \ell_j$ with $b \ne 0$. For $u = w + s$ with $s \in H_i$ small, (b) and (a) give $F(P, u) = F(G, u)$. The linear forms on $D$ that vanish on $\ell_i$ form a line, and $\langle x - y, w \rangle = 0$ for $x, y \in G$. So $\langle x - y, u \rangle = \mu \langle x - y, z \rangle$ for $x, y \in G$, where $\mu = \langle b, s \rangle / \langle b, z \rangle$. So $F(P, u)$ is $F(G, z)$ on one side of the wall and $F(G, -z)$ on the other. Since $G$ is centrally symmetric, $G = 2c - G$, so $F(G, -z) = 2c - F(G, z)$, and both have the same length. By (d) in $H_i$, $\lambda$ is constant on $W_i$. Some edge $E = F(P, u_E)$ is parallel to $\ell_i$, so $u_E \in H_i$. By (b) there is a $u \in W_i$ near $u_E$ with $F(P, u) \subseteq E$, so $F(P, u) = E$ as above, and $\lambda > 0$. Let $a_i \in \ell_i$ have $|a_i| = \lambda$. Then for each $u \in W_i$, $F(P, u)$ is an edge $[x, x + a_i]$ for some $x$.

Step 3. For $u \in U$ let $v(u)$ be the vertex $F(P, u)$, and let $g(u) = v(u) - \frac12 \sum_i \operatorname{sgn}\langle a_i, u \rangle a_i$. By (b), $g$ is locally constant on $U$. Let $w$ lie in exactly one $H_i$, so $w \in W_i$ and $F(P, w) = [x, x + a_i]$. For $u \in U$ near $w$, (b) and (a) give $v(u) = x + a_i$ if $\langle a_i, u \rangle > 0$ and $v(u) = x$ if $\langle a_i, u \rangle < 0$. So $v(u) - \frac12 \operatorname{sgn}\langle a_i, u \rangle a_i = x + \frac12 a_i$ on both sides, and the other signs do not change near $w$. By (d) in $\mathbb{R}^n$, $g$ has a constant value $c$ on $U$.

Step 4. Let $Z = c + \sum_i [-\frac12 a_i, \frac12 a_i]$. For $u \in U$, @prop:pltp-zonotope gives $F(Z, u) = c + \frac12 \sum_i \operatorname{sgn}\langle a_i, u \rangle a_i = F(P, u)$. Each vertex $v$ of a polytope $K$ is $F(K, u_0)$ for some $u_0$. The other vertices have $\langle \cdot, u \rangle < \langle v, u \rangle$ for all $u$ near $u_0$, so $F(K, u) = \{v\}$ for these $u$, by @prop:pltp-faces, part 4. This open set meets $U$. So each vertex of $P$ is a vertex of $Z$, and each vertex of $Z$ is a vertex of $P$. By @prop:pltp-faces, part 4, $P = \operatorname{conv} \operatorname{vert} P = \operatorname{conv} \operatorname{vert} Z = Z$.
:::

::: solution exr:pltp-rational
Suppose first that $P = \{ x : \langle a_i, x \rangle \le b_i \}$ with rational $a_i$ and $b_i$. Let $v$ be a vertex. By @prop:pltp-faces, part 4, the $a_i$ with $i \in I(v)$ span $\mathbb{R}^n$, so $n$ of them are independent. Then $v$ is the only solution of these $n$ equations $\langle a_i, x \rangle = b_i$. By @cor:cramer its coordinates are quotients of determinants of rational matrices, so they are rational.

Conversely, let the vertices of $P$ be rational, and let $d = \dim P$. Gaussian elimination works inside $\mathbb{Q}$, so the solutions of a rational linear system have a rational basis. If $d = 0$, then $P = \{v\}$ is the set of solutions of the rational rows $x_i \le v_i$ and $-x_i \le -v_i$. Let $d \ge 1$ and $A = \operatorname{aff} P$. The space $A - A$ is spanned by the rational vectors $v - v_0$ for the vertices $v$, so $A$ is the set of solutions of rational equations $\langle c_k, x \rangle = \langle c_k, v_0 \rangle$. Write each of them as two rows.

Let $F$ be a facet with the vector $u_F$ of @thm:pltp-facets, and let $K$ be the space of $u$ with $\langle u, w - w' \rangle = 0$ for all vertices $w, w'$ of $F$. It is rational and contains $(A - A)^\perp$. It also contains $u_F$, and $u_F \notin (A - A)^\perp$, since $\langle \cdot, u_F \rangle$ is not constant on $P$. So a rational basis vector $u$ of $K$ is not in $(A - A)^\perp$. The linear forms on $A - A$ that vanish on the hyperplane $\operatorname{aff} F - \operatorname{aff} F$ form a line. So $u = \mu u_F + r$ with $\mu \ne 0$ and $r \in (A - A)^\perp$. Then $\langle x, u \rangle = \mu \langle x, u_F \rangle + \text{const}$ on $A$, so $F = F(P, \pm u)$ with the sign of $\mu$. Its value $h_P(\pm u) = \langle w, \pm u \rangle$ at a vertex $w$ of $F$ is rational. By @thm:pltp-facets, part 1, these rational facet rows and the rows of $A$ define $P$.
:::

::: solution exr:pltp-mcmullen
If $Z = c + \sum_i [-a_i, a_i]$ is a zonotope, then by @prop:pltp-zonotope each nonempty face is a zonotope $c' + \sum_j [-a'_j, a'_j]$, and it equals $2c'$ minus itself. So each face of dimension $2$ is centrally symmetric. The converse is the claim that we proved in the solution of @exr:pltp-zonotope-three, for a polytope in $\mathbb{R}^n$ of any dimension. The Handbook chapter states this result of McMullen [@henkrichtergebertziegler2017, p. 393].

The 24-cell. The value of $\langle \cdot, e_1 \rangle$ on the points $\pm e_i \pm e_j$ is at most $1$, with equality exactly at $e_1 \pm e_2$, $e_1 \pm e_3$ and $e_1 \pm e_4$. By @prop:pltp-faces, part 4,

$$ F(C, e_1) = e_1 + \operatorname{conv}\{\pm e_2, \pm e_3, \pm e_4\} , $$

a translate of the octahedron in the space of $e_2, e_3, e_4$. The value of $\langle \cdot, \mathbb{1} \rangle$ is at most $2$, with equality exactly at the six points $e_i + e_j$. Let $w_1 = \frac12 (1, 1, -1, -1)$, $w_2 = \frac12 (1, -1, 1, -1)$ and $w_3 = \frac12 (1, -1, -1, 1)$. These vectors are orthogonal and have length $1$, and the six points are $\frac12 \mathbb{1} \pm w_k$. For example $e_1 + e_2 = \frac12 \mathbb{1} + w_1$ and $e_3 + e_4 = \frac12 \mathbb{1} - w_1$. So $F(C, \mathbb{1}) = \frac12 \mathbb{1} + \operatorname{conv}\{\pm w_1, \pm w_2, \pm w_3\}$ is a regular octahedron.

Now let $u = (1, 1, 1, 0)$. Its largest value $2$ on the points occurs exactly at $e_1 + e_2$, $e_1 + e_3$ and $e_2 + e_3$. So $F(C, u)$ is a triangle, a face of dimension $2$. A centrally symmetric polygon $G = 2c - G$ has an even number of vertices, since $v \mapsto 2c - v$ maps the vertices onto the vertices. Its only fixed point is $c$, which is the midpoint of $[x, 2c - x]$ for each $x \in G$, so $c$ is not a vertex. So the triangle is not centrally symmetric, and by the first part $C$ is not a zonotope. The test `Test24Cell` in `examples/G26/polytopes` finds the f-vector $(24, 96, 96, 24)$, six vertices on each facet and three on each face of dimension $2$.
:::
