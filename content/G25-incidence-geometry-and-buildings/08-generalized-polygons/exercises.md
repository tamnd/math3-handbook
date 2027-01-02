---
title: Exercises
---

::: exercise exr:gpol-grid {level=1}
Let $A$ and $B$ be finite sets with $|A| = a \ge 2$ and $|B| = b \ge 2$, and take the grid $A \times B$ of @sec:gpol-definition.

1. Check the properties 1 and 2 of @prop:gpol-four for the grid.
2. Let $(x, y)$ be a point and let $A \times \{y'\}$ be a column that does not contain it. Find the way from the point to the column.
3. For which $a$ and $b$ does the grid have an order? What is the order then?
4. In this case, compare the numbers of points and lines with @prop:gpol-counts.
:::

::: exercise exr:gpol-count-39 {level=1}
A generalized quadrangle $\mathcal{G}$ has the order $(3, 9)$.

1. How many points and how many lines does $\mathcal{G}$ have?
2. Find the sizes of the layers $D_0, \dots, D_4$ from a point, and check that they add up to the numbers of part 1.
3. Do the same for the layers from a line.
4. Which quadrangle of @prop:gpol-classical has this order?
:::

::: exercise exr:gpol-dual {level=1}
Let $\mathcal{G}$ be a point-line geometry, and let $\mathcal{G}^{D}$ be its dual: the points of $\mathcal{G}^{D}$ are the lines of $\mathcal{G}$, the lines of $\mathcal{G}^{D}$ are the points of $\mathcal{G}$, and the incidence is the same.

1. Show that $\mathcal{G}$ is a weak generalized $n$-gon if and only if $\mathcal{G}^{D}$ is one.
2. Show that $\mathcal{G}$ is thick if and only if $\mathcal{G}^{D}$ is thick.
3. Let $\mathcal{G}$ have the order $(s, t)$. What is the order of $\mathcal{G}^{D}$?
:::

::: exercise exr:gpol-ordinary {level=1}
Let $n \ge 2$. Show that the ordinary $n$-gon of @sec:gpol-definition is a weak generalized $n$-gon. Find the distance between the point $0$ and each other element.
:::

::: exercise exr:gpol-moore {level=2}
Let $\Gamma$ be a finite connected graph of diameter $n \ge 1$, and let each vertex have at most $k \ge 3$ neighbours.

1. Fix a vertex $v$, and let $D_i$ be the set of the vertices at distance $i$ from $v$. Show that $|D_1| \le k$ and $|D_{i + 1}| \le (k - 1) |D_i|$ for $i \ge 1$.
2. Deduce that $\Gamma$ has at most
$$ 1 + k + k (k - 1) + \dots + k (k - 1)^{n - 1} = 1 + \frac{k \big( (k - 1)^{n} - 1 \big)}{k - 2} $$
vertices.
3. Let each vertex have exactly $k$ neighbours, and let the girth of $\Gamma$ be $2n + 1$. Show that equality holds in part 2.
4. The incidence graph of a generalized $n$-gon of order $(s, s)$ has diameter $n$ and $k = s + 1$. Compare its number of vertices with the bound of part 2 for the Fano plane, with $n = 3$ and $s = 2$.
:::

::: exercise exr:gpol-far-points {level=2}
Let $\mathcal{G}$ be a weak generalized quadrangle of order $(s, t)$ with $s$ and $t$ finite, and let $x$ be a point. Use the notation and the facts 1, 2 and 3 of @sec:gpol-higman.

1. Use @prop:gpol-counts to show that $s^2 t$ points are not collinear with $x$, and are not $x$.
2. Find the same number in a second way. Count the pairs $(y, z)$ of points with $y \sim x$, $z \sim y$, $z \ne x$ and $z$ not collinear with $x$. Count first by $y$, and then by $z$.
:::

::: exercise exr:gpol-no-23 {level=2}
Suppose that $\mathcal{G}$ is a generalized quadrangle of order $(2, 3)$. Fix a point $\infty$. As in Step 2 of the proof of @prop:gpol-doily, let $L_1, L_2, L_3, L_4$ be the lines through $\infty$, let $p_i^0$ and $p_i^1$ be the two other points of $L_i$, let $X$ be the set of the points that are not collinear with $\infty$, and give each $q \in X$ the label $f(q) \in \{0, 1\}^4$.

1. Let $q, r \in X$ with $q \sim r$. Show that $f(q)$ and $f(r)$ agree in exactly one position.
2. Let $q, r \in X$ be two points that are not collinear, and let some point $w \in X$ be collinear with both. Show that $f(q)$ and $f(r)$ agree in exactly two positions.
3. Let $q, r \in X$ be two different points that are not collinear, and let no point of $X$ be collinear with both. Show that $f(q) = f(r)$.
4. Let $q \in X$. Show that for each $i$ there is a point $r \in X$ with $r \sim q$ such that $f(q)$ and $f(r)$ agree exactly in the position $i$.
5. Use part 4 three times, with the positions $1$, $2$ and $3$, to find a point $u \in X$ whose label agrees with $f(q)$ in exactly three positions. Deduce that $\mathcal{G}$ does not exist.
:::

::: exercise exr:gpol-spread {level=2}
In the quadrangle of @sec:gpol-opening, two lines are disjoint if they have no common point.

1. Find five lines that are pairwise disjoint.
2. Show that a set of pairwise disjoint lines has at most five lines, and that five such lines contain each point exactly once.
3. How many sets of five pairwise disjoint lines are there? Use @prop:gpol-doily and the duality of @sec:gpol-classical.
:::

::: exercise exr:gpol-opposite-paths {level=2}
Let $\mathcal{G}$ be a generalized hexagon of order $(s, t)$ with $s$ and $t$ finite, and let $x$ and $y$ be two opposite points.

1. How many paths of length $6$ join $x$ and $y$?
2. Show that two different paths of this kind have only $x$ and $y$ in common, and that together they form an apartment.
3. How many apartments contain both $x$ and $y$?
4. How many points are opposite to $x$? Give the numbers for the hexagon $H(2)$ of @sec:gpol-hexagon.
:::

::: exercise exr:gpol-compute-35 {level=2 compute=true}
Write a program that builds the quadrangle of order $(3, 5)$ of @ex:gpol-three-five, or use the functions `Hyperoval` and `Conic` of examples/G25/polygon.

1. Check that the incidence graph has diameter $4$ and girth $8$.
2. For each pair $p_1, p_2$ of points that are not collinear, compute the numbers $N$, $S_1$ and $S_2$ of the proof of @thm:gpol-higman. Compare them with the formulas of the proof.
3. Which values does the number $n(z)$ take, and how often?
4. Take all sets of three points that are not collinear in pairs. How many points are collinear with all three? Compare with @exr:gpol-triads.
:::

::: exercise exr:gpol-symplectic {level=2}
Let $F$ be a field, and let $B$ be the alternating form of @sec:gpol-classical on $E = F^4$. Take as points all points of $\mathbf{P}^3(F)$, and as lines the totally isotropic lines $\langle u, v \rangle$, with $B(u, v) = 0$. Prove directly, without Chapter 7, that this geometry is a weak generalized quadrangle.

1. Let $p = \langle x \rangle$ be a point. Show that the lines through $p$ are the lines of $\mathbf{P}^3(F)$ through $p$ in the plane $x^\perp$. How many are there for $F = \mathbb{F}_q$?
2. Let $L = \langle u, v \rangle$ be a totally isotropic line, and let $p = \langle x \rangle$ be a point off $L$. Show that the map $w \mapsto B(x, w)$ on $\langle u, v \rangle$ is $0$, or has a kernel of dimension $1$.
3. Show that it is not $0$. Use the fact that a subspace $W$ with $B(W, W) = 0$ has the dimension at most $2$.
4. Deduce the property 3 of @prop:gpol-four, and then the other two properties.
:::

::: exercise exr:gpol-thin {level=2}
1. Let $\mathcal{H}$ be a weak generalized quadrangle in which each point lies on exactly two lines. Show that $\mathcal{H}$ is isomorphic to a grid $A \times B$. Start with a point $p_0$ and the two lines $A_0$ and $B_0$ through it, and show first that each other line meets exactly one of $A_0$ and $B_0$.
2. Deduce that the weak generalized quadrangles with exactly two points on each line are the duals of the grids. What is the order of such a quadrangle, if it has one?
:::

::: exercise exr:gpol-triads {level=3}
Let $\mathcal{G}$ be a generalized quadrangle of order $(s, t)$ with $s$ and $t$ finite. A triad is a set of three points that are not collinear in pairs, and a center of the triad is a point that is collinear with all three.

1. Let $t = s^2$. Show that each triad has exactly $s + 1$ centers. Use the case of equality in @eq:gpol-squares.
2. Conversely, let $p_1$ and $p_2$ be two points that are not collinear, and let all numbers $n(z)$ with $z \in Z$ in the proof of @thm:gpol-higman be equal. Show that $t = s^2$.
3. In the quadrangle $W(3, q)$ of @sec:gpol-classical, show that each triad has $1$ or $q + 1$ centers. Which triads have $q + 1$ centers?
:::

::: exercise exr:gpol-63 {level=3}
Let $F = \mathbb{F}_2$, and let $V$ be the space of the elements of trace $0$ of the split octonions over $F$ (@def:gpol-split-octonions).

1. Let $x = (a, b) \in V$. Show that $x^2 = 0$ if and only if $\det a = \det b$.
2. Count the matrices $a \in M_2(F)$ with the trace $0$ and the determinant $0$, and those with the trace $0$ and the determinant $1$.
3. Count the matrices $b \in M_2(F)$ with the determinant $0$, and those with the determinant $1$.
4. Show that $V$ has exactly $63$ elements $x \ne 0$ with $x^2 = 0$.
5. Do the same count over $\mathbb{F}_q$ for each $q$, and compare it with the number of points of $H(q)$ in @thm:gpol-hexagon.
:::

::: exercise exr:gpol-subpolygon {level=3}
Let $\mathcal{G}$ be a weak generalized $n$-gon. A subgeometry of $\mathcal{G}$ is a set of points and a set of lines of $\mathcal{G}$, with the incidence of $\mathcal{G}$.

1. Let $2 \le k < n$. Show that $\mathcal{G}$ has no subgeometry that is an ordinary $k$-gon.
2. Let a subgeometry $\mathcal{H}$ be a weak generalized $m$-gon. Show that $m \ge n$. Show by an example that $m = n + 1$ can occur.
3. Let a subgeometry $\mathcal{H}$ be a weak generalized $n$-gon. Show that the distance of two elements in the incidence graph of $\mathcal{H}$ is equal to their distance in the incidence graph of $\mathcal{G}$.
4. In the quadrangle of @sec:gpol-opening, take the nine pairs $ab$ with $a \in \{1, 2, 3\}$ and $b \in \{4, 5, 6\}$, and the splittings that consist of three of these pairs. Show that this subgeometry is a grid with $3$ rows and $3$ columns.
:::

::: exercise exr:gpol-compute-dual {level=3 compute=true}
Let $x$ and $y$ be opposite points of a generalized hexagon. Let $x^{y}$ be the set of the points $z$ that are collinear with $x$, with $z \ne x$, and that have the distance $4$ from $y$.

1. Show that $x^{y}$ has exactly one point on each line through $x$.
2. For each point $x$, and for each pair $y, y'$ of different points opposite to $x$, let $k$ be the number of the common points of $x^{y}$ and $x^{y'}$. Explain why the numbers of the pairs with each value of $k$, added over all points $x$, do not change under an isomorphism.
3. Write a program that computes these numbers for the hexagon $H(2)$ of @sec:gpol-hexagon and for its dual, or use the functions `Hexagon`, `Dual` and `Traces` of examples/G25/polygon.
4. Deduce that $H(2)$ is not isomorphic to its dual.
:::

::: exercise exr:gpol-lean-flags {level=2 lean=true}
A flag of a point-line geometry is a pair of a point and a line through it. Let each line have $s + 1$ points and let each point lie on $t + 1$ lines. Let the geometry be finite, with $p$ points and $l$ lines. Counting by the points gives $p (t + 1)$ flags, and counting by the lines gives $l (s + 1)$ flags. Prove in Lean that the two numbers are equal.

```lean
import Mathlib

open Finset in
theorem flags {P L : Type*} [Fintype P] [Fintype L] (I : P → L → Prop) [DecidableRel I]
    (s t : ℕ) (hs : ∀ l, (univ.filter (fun p => I p l)).card = s + 1)
    (ht : ∀ p, (univ.filter (fun l => I p l)).card = t + 1) :
    Fintype.card P * (t + 1) = Fintype.card L * (s + 1) := by
  sorry
```

Write both sides as sums over the points and over the lines. The lemma `Finset.sum_card_bipartiteAbove_eq_sum_card_bipartiteBelow` exchanges the two sums.
:::
