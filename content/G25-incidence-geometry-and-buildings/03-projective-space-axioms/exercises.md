---
title: Exercises
---

::: exercise exr:vebl-four-space {level=1}
How many points and how many lines has $\mathbf{P}^4(\mathbb{F}_2)$? How many lines go through one point? Answer the same questions for $\mathbf{P}^4(\mathbb{F}_3)$.
:::

::: exercise exr:vebl-skew {level=1}
In $\mathbf{P}^3(\mathbb{F}_3)$ let $k$ be the line through $[1 : 0 : 1 : 0]$ and $[0 : 1 : 0 : 1]$.

1. Does $k$ meet the line through $[1 : 1 : 0 : 0]$ and $[0 : 0 : 1 : 1]$?
2. Let $m$ be the line through $[1 : 1 : 0 : 0]$ and $[0 : 0 : 1 : 2]$. Show that $k$ and $m$ do not meet.
3. Find the line through $O = [0 : 0 : 0 : 1]$ that meets both $k$ and $m$.
:::

::: exercise exr:vebl-affine-three {level=1}
Take the points and the lines of the affine space $\mathbb{F}_2^3$. Each line has two points.

1. Which of the axioms V1, V2 and V3 hold?
2. Now add one new point for each direction, and put it on each line with this direction. The new points of the directions in one plane form a new line. How many points and lines are there now?
:::

::: exercise exr:vebl-join-dimension {level=1}
1. A line and a plane of $\mathbf{P}^5(\mathbb{R})$ meet in one point. What is the dimension of the subspace that they generate?
2. Which dimensions can the meet of two subspaces of dimension $3$ in $\mathbf{P}^5(\mathbb{R})$ have?
3. A space contains two planes without a common point. What can you say about its dimension?
:::

::: exercise exr:vebl-even-girls {level=1}
Look at the table of @sec:vebl-opening.

1. Which rows contain only girls with even numbers? On which days do they come?
2. Show that the seven even numbers with these rows are a Fano plane, and give its equation in $\mathbf{P}^3(\mathbb{F}_2)$.
3. Do the same for the girls $1$ to $7$.
:::

::: exercise exr:vebl-count-central {level=1}
Show that $\mathbf{P}^3(\mathbb{F}_q)$ has $(q^3 + q^2 + q + 1)(q^2 + q + 1)(q - 1)$ elations and $(q^3 + q^2 + q + 1) q^3 (q - 2)$ homologies. Give the numbers for $q = 2, 3, 4$.
:::

::: exercise exr:vebl-pasch {level=2}
Let a set of points with lines satisfy V1. Suppose that each line that meets two sides $PQ$ and $PR$ of a triangle $PQR$ in points different from $P$ also meets the side $QR$. Show that V2 holds. So V2 can be replaced by the statement of @lem:vebl-triangle.
:::

::: exercise exr:vebl-meet-of-hyperplanes {level=2}
Let $\mathcal{P}$ have the finite dimension $d$, and let $U$ be a subspace of dimension $k < d$. Show that $U$ is the meet of $d - k$ hyperplanes, and that it is not the meet of fewer hyperplanes.
:::

::: exercise exr:vebl-two-point-lines {level=2}
Let a set of points with lines satisfy V1 and V2, and let each line have at least two points. For points $A$ and $B$ we write $A \sim B$ if $A = B$ or if the line $AB$ has at least three points.

1. Show that $\sim$ is an equivalence relation.
2. Show that each class is a synthetic projective space, and that the line through two points of different classes has only these two points.
3. Conversely, take any disjoint synthetic projective spaces. Add the line $\{A, B\}$ for any two points $A$ and $B$ of different spaces. Show that V1 and V2 hold.
:::

::: exercise exr:vebl-dual-space {level=2}
Let $D$ be a division ring and $n \ge 1$. Take the hyperplanes of $\mathbf{P}^n(D)$ as new points. For each subspace $W$ of dimension $n - 2$ take the set of the hyperplanes that contain $W$ as a new line. Show that this is a synthetic projective space, and that it is isomorphic to $\mathbf{P}^n(D^{\mathrm{op}})$.
:::

::: exercise exr:vebl-four-planes {level=2}
Let $\mathcal{P}$ be a synthetic projective space of finite dimension $d$ in which some line has exactly $q + 1$ points, where $q \ge 2$ is a finite number. Do not use @thm:vebl-veblen-young.

1. Show that all lines have $q + 1$ points.
2. Show that $\mathcal{P}$ has $1 + q + q^2 + \dots + q^d$ points.
3. Let $d = 3$, and let $A_1, A_2, A_3, A_4$ be a basis. Let $H_i$ be the plane through the three points $A_j$ with $j \ne i$. How many points are in none of these four planes, and how many are in exactly one, two or three of them? Compare the numbers for $q = 2$ with @fig:vebl-fifteen.
:::

::: exercise exr:vebl-converse {level=2}
Let $\mathcal{P}$ be a synthetic projective space.

1. Let $k$, $l$ and $m$ be three different lines, and let any two of them meet. Show that they are in one plane, or that they have a common point.
2. Let $PQR$ and $P'Q'R'$ be triangles in two different planes. Let $PQ$ meet $P'Q'$, let $PR$ meet $P'R'$, and let $QR$ meet $Q'R'$. Suppose that $PP'$, $QQ'$ and $RR'$ are three different lines. Show that they go through one point. This is the converse of the theorem of Desargues for the tent.
:::

::: exercise exr:vebl-complex-spread {level=2}
The field $\mathbb{F}_9$ consists of the elements $a + bi$ with $a, b \in \mathbb{F}_3$ and $i^2 = -1$. Write $(a, b, c, d)$ for the vector $(a + bi, c + di)$ of $\mathbb{F}_9^2$.

1. Show that the spread of $\mathbf{P}^3(\mathbb{F}_3)$ that comes from $\mathbb{F}_9^2$ consists of the line $x_1 = x_2 = 0$ and of the nine lines through $[1 : 0 : c : d]$ and $[0 : 1 : -d : c]$ with $c, d \in \mathbb{F}_3$.
2. Which of these lines contains the point $[1 : 1 : 1 : 0]$?
3. Show that the same formulas with $c, d \in \mathbb{R}$ give a spread of lines of $\mathbf{P}^3(\mathbb{R})$. Are two of its lines ever in one plane?
:::

::: exercise exr:vebl-spread-count {level=2 compute=true}
Use `Spreads` and `Packings` of examples/G25/spaces.

1. Count the spreads of $\mathbf{P}^3(\mathbb{F}_2)$ that contain one given line, two given disjoint lines, and three given lines of which any two are disjoint. Does the answer depend on the lines?
2. In how many packings is a given spread?
3. Explain by counting pairs why your numbers fit with the $56$ spreads and the $240$ packings.
:::

::: exercise exr:vebl-not-a-space {level=2}
On day 1 the fifteen girls walk in the rows
$$ \{1, 8, 15\}, \quad \{2, 3, 5\}, \quad \{4, 9, 13\}, \quad \{6, 12, 14\}, \quad \{7, 10, 11\} . $$
On each new day each number $i$ from $1$ to $7$ is replaced by the next one, and $7$ is followed by $1$. The numbers from $8$ to $14$ do the same, and $14$ is followed by $8$. Girl $15$ keeps her place. So day 2 begins with the rows $\{2, 9, 15\}$ and $\{3, 4, 6\}$.

1. Show that this is a solution of the puzzle.
2. Find the rows with $1, 2$ and with $8, 14$, and then those with $1, 8$ and with $2, 14$. What do they say about V2?
3. Is there a way to number the points of $\mathbf{P}^3(\mathbb{F}_2)$ such that these $35$ rows are the lines?
:::

::: exercise exr:vebl-lean-line {level=2 lean=true}
Mathlib writes `Projectivization K V` for the set of the points of $\mathbf{P}(V)$, where the scalars act on the left. The point of a vector $v \ne 0$ is `mk K v hv`, with a proof `hv` of $v \ne 0$. For a set of points, `Subspace.span` is the smallest subspace that contains it. Prove in Lean that the points of the line through $[u]$ and $[v]$ come from the vectors $au + bv$.

```lean
import Mathlib

open Projectivization

theorem mem_line_iff {K V : Type*} [DivisionRing K] [AddCommGroup V] [Module K V]
    (u v w : V) (hu : u ≠ 0) (hv : v ≠ 0) (hw : w ≠ 0) :
    mk K w hw ∈ Subspace.span {mk K u hu, mk K v hv} ↔
      ∃ a b : K, a • u + b • v = w := by
  sorry
```

First show that the span is the projective subspace of `Submodule.span K {u, v}`. The lemmas `Submodule.mk_mem_projectivization_iff` and `Submodule.mem_span_pair` then finish the proof.
:::

::: exercise exr:vebl-partial-spread {level=3}
A set of disjoint lines of a space is called a partial spread.

1. Show that a partial spread of $\mathbf{P}^2(\mathbb{F}_q)$ has at most one line.
2. The space $\mathbf{P}^4(\mathbb{F}_2)$ has $31$ points, so a partial spread has at most ten lines. Show that ten lines are not possible. For this, let ten disjoint lines leave out the point $P$, and count the points of a hyperplane that does not contain $P$.
3. Find a partial spread of $\mathbf{P}^4(\mathbb{F}_2)$ with nine lines. The field $\mathbb{F}_8$ helps.
:::

::: exercise exr:vebl-three-points {level=3}
Let $\mathcal{P}$ be a synthetic projective space in which each line has exactly three points. The dimension can be anything. Let $V$ consist of the points and of one more symbol $0$. We define a sum on $V$. Let $0 + A = A + 0 = A$ and $A + A = 0$. For two points $A \ne B$ let $A + B$ be the third point of the line $AB$.

1. Show that $(A + B) + C = A + (B + C)$ for all $A, B, C \in V$. Where do you need V2?
2. Show that $V$ is a vector space over $\mathbb{F}_2$, and that $\mathcal{P} = \mathbf{P}(V)$.

So for lines with three points the theorem of Veblen and Young has a proof of half a page.
:::

::: exercise exr:vebl-infinite {level=3}
Let $\mathcal{P}$ be a synthetic projective space of any dimension, finite or infinite.

1. Let $U$ be a subspace and $P$ a point that is not in $U$. Show that there is a hyperplane that contains $U$ and does not contain $P$.
2. Show that each subspace $U \ne \mathcal{P}$ is an intersection of hyperplanes.
3. In the space of @ex:vebl-polynomials let $H_t$ be the set of the points $[p]$ with $p(t) = 0$, for $t \in \mathbb{R}$. Show that each $H_t$ is a hyperplane, and that no point is in all of them. Show that any finite number of them have a common subspace of infinite dimension.
:::

## Talk about it

- Desargues is an axiom for planes and a theorem for spaces. What does a plane lack that a space has?
- The axiom V2 speaks about two lines in one plane, but the word "plane" does not appear in it. How would you explain the axiom to a friend with four pencils?
- A line with seven points is a synthetic projective space, but no space of dimension three has lines with seven points. Where in the chapter does the number of points on a line become a prime power?
- *Teach it.* Build the tent of @fig:vebl-tent from three sticks, and mark two triangles on them with string. Let your listeners find the points $X$, $Y$ and $Z$ with a ruler before you say why they are on one line.
- Project: Write a program that looks for solutions of the puzzle of the fifteen girls, and test V2 for each solution. How often do you find $\mathbf{P}^3(\mathbb{F}_2)$?
