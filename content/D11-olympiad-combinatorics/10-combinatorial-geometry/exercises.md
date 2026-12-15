---
title: Exercises
---

::: exercise exr:cgeo-corners-count {level=1}
(a) Show that the convex hull of three or more points in general position has at least three corners. (b) For each $m$ from 3 to 8, find 8 points in general position whose hull has exactly $m$ corners.
:::

::: exercise exr:cgeo-chain-run {level=1}
Run @alg:cgeo-hull on the six points $(0, 0)$, $(2, 3)$, $(3, 1)$, $(5, 4)$, $(6, 0)$, $(1, 6)$. Write down each removal, with the point that causes it, and the hull that comes out.
:::

::: exercise exr:cgeo-regions-six {level=1}
Six lines are in general position. How many regions do they make, how many of them are bounded, and how many are unbounded? Check that a seventh line in general position adds 7 regions, and find how many of these are bounded.
:::

::: exercise exr:cgeo-pick-check {level=1}
The L-shaped lattice polygon has the corners $(0, 0)$, $(5, 0)$, $(5, 2)$, $(2, 2)$, $(2, 5)$ and $(0, 5)$. Count $B$ and $I$, and check @eq:cgeo-pick against the area that you get from two rectangles.
:::

::: exercise exr:cgeo-visible-count {level=1}
How many of the 36 points $(a, b)$ with $1 \le a, b \le 6$ are visible from the origin? List the hidden points with $a = 6$, and for each one name the visible point that hides it.
:::

::: exercise exr:cgeo-comb-small {level=1}
(a) Show that one guard can watch every polygon with 4 or 5 corners. (b) Draw a polygon with 6 corners that needs two guards, and explain why one is not enough.
:::

::: exercise exr:cgeo-convex-count {level=2}
Let $n \ge 5$ points be in general position. Show that at least $\binom{n}{5} / (n - 4)$ of their 4-point subsets are in convex position. (Use @prop:php-klein for each set of five points, and count how often a set of four is counted.)
:::

::: exercise exr:cgeo-two-colour-regions {level=2}
Finitely many lines are drawn in the plane, in any position. Show that the regions can be coloured with two colours so that two regions with a common side of positive length get different colours. (Give each line a direction, and count the lines that have a point of the region on their left.)
:::

::: exercise exr:cgeo-halving-count {level=2}
Let $n$ be even, and let $n$ points be in general position. A halving line is a line through two of the points with $(n - 2)/2$ points on each side. Show that every point lies on a halving line, and deduce that there are at least $n/2$ halving lines.
:::

::: exercise exr:cgeo-windmill-hull {level=2}
Let $P$ be a corner of the hull of $S$. Start a windmill with a line through $P$ that has all other points of $S$ on its right. (a) Show that the line has no point on its left at all times when it passes through only one point. (b) Show that the pivots are exactly the corners of the hull. (c) Deduce that this start fails when some point of $S$ lies inside the hull.
:::

::: exercise exr:cgeo-angles {level=2}
Show that every polygon has at least three corners at which its angle is less than $180°$. Give two proofs: one with the angle sum after @thm:cgeo-triangulation, and one with the convex hull of the corners.
:::

::: exercise exr:cgeo-two-ears {level=2}
An ear of a triangulation is a triangle with two of its sides on the boundary of the polygon. Show that every triangulation of a polygon with $n \ge 4$ corners has at least two ears. (Count the sides of the polygon, and see how many each triangle can hold.)
:::

::: exercise exr:cgeo-pick-equilateral {level=2}
Show that no equilateral triangle has all three corners at lattice points. (Compare the area from @eq:cgeo-pick with the area $\frac{\sqrt{3}}{4} s^2$, where $s^2$ is an integer.)
:::

::: exercise exr:cgeo-isosceles-small {level=2}
Use the language of @prop:cgeo-isosceles for the regular octagon, $m = 4$. (a) Which triples of arcs give iso-good triangles? (b) Find a dissection with 4 iso-good triangles that uses a triangle with arcs $3, 3, 2$. (c) Find a dissection with 4 iso-good triangles that uses none.
:::

::: exercise exr:cgeo-pick-cases {level=2}
Finish Step 3 of the proof of @thm:cgeo-pick. (a) Show that some corner of a lattice triangle $T$ is a corner of the smallest rectangle with sides on the grid lines that holds $T$. (b) List the ways in which $T$ can sit in this rectangle. In each case write the rectangle as $T$ together with right triangles with legs on the grid lines and at most one smaller rectangle. (c) Deduce Pick's formula for $T$ in each case.
:::

::: exercise exr:cgeo-windmill-code {level=2 compute=true}
Use the function `Windmill` of examples/D11/hull. Take 100 random sets of 8 points in general position. For each set and each count $k$ from 0 to 7, start the windmill with $k$ points on the left, and record whether all 8 points are pivots within one full turn. Which values of $k$ work for every set? Explain the answer with @lem:cgeo-turn.
:::

::: exercise exr:cgeo-hull-code {level=2 compute=true}
Use the function `Hull` of examples/D11/hull. Take $n$ random points with coordinates in $\{0, 1, \dots, 10^6\}$ for $n = 10, 100, 1000, 10\,000, 100\,000$, and find the average number of corners over 20 sets for each $n$. How does the average change when $n$ grows ten times?
:::

::: exercise exr:cgeo-chain-proof {level=3}
Prove that @alg:cgeo-hull is correct for points in general position. Use induction on the number of points read. Show that the lower chain, after the $j$-th point, lists the corners of the lower part of the hull of the first $j$ points, and do the same for the upper chain.
:::

::: exercise exr:cgeo-lattice-pentagon {level=3}
Show that every convex lattice pentagon has a lattice point inside it.
:::

::: exercise exr:cgeo-circle-three {level=3}
Let $2n + 3$ points be given, no three on a line and no four on a circle. Show that some circle through three of the points has exactly $n$ of the points inside it and $n$ outside it.
:::

::: exercise exr:cgeo-lines-triangles {level=3}
Let $n \ge 3$ lines be in general position. Show that every line is a side of at least one region that is a triangle, and deduce that at least $n/3$ regions are triangles.
:::

::: exercise exr:cgeo-pentagon-nine {level=4 source=kalbfleisch1970}
Show that every set of 9 points in general position contains 5 points in convex position, and find 8 points in general position with no 5 in convex position. E. Makai proved the first statement; J. D. Kalbfleisch, J. G. Kalbfleisch and R. G. Stanton published a proof in 1970.
:::

::: exercise exr:cgeo-reeve {level=4 source=reeve1957}
For an integer $r \ge 1$, let $T_r$ be the tetrahedron with corners $(0, 0, 0)$, $(1, 0, 0)$, $(0, 1, 0)$ and $(1, 1, r)$. Show that $T_r$ has no lattice points other than its corners and that its volume is $r/6$. Deduce that the volume of a lattice polyhedron is not a function of its numbers of lattice points inside and on the boundary. These tetrahedra are due to J. E. Reeve.
:::

## Talk about it

- Several proofs of this chapter count the points on the two sides of a line and watch the count while the line moves. Discuss with a friend which proofs these are, and what plays the role of the line in Pick's theorem.
- Teach the art gallery theorem to a friend with a paper polygon. Let your friend triangulate it and colour the corners, and then put coins on the corners of the smallest colour class as guards.
- A small project: extend the program examples/D11/hull to draw the windmill as text, step by step, and to count how many times each point is a pivot during ten full turns.
