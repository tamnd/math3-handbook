---
title: Solutions
---

## Check yourself

::: answer chk:cgeo-hull
1. The corners are $(0, 0)$, $(4, 0)$, $(4, 4)$ and $(0, 4)$. The point $(1, 2)$ lies in the triangle with corners $(0, 0)$, $(0, 4)$, $(4, 4)$, and the point $(3, 2)$ lies in the triangle with corners $(0, 0)$, $(4, 0)$, $(4, 4)$.
2. The point $(2, 1)$ removes $(1, 2)$, since $\operatorname{cross}((0, 0), (1, 2), (2, 1)) = -3$. The point $(3, 3)$ is added after a left turn. Then $(4, 0)$ removes $(3, 3)$ and after it $(2, 1)$, and the lower chain is $(0, 0)$, $(4, 0)$.
3. Three corners: yes, for a triangle with two points inside it. Two corners: no. The hull of points that do not lie on one line is a polygon, and it has at least three corners.
:::

::: answer chk:cgeo-lines
1. $1 + \frac{5 \cdot 6}{2} = 16$ regions, of which $\binom{4}{2} = 6$ are bounded.
2. Six regions, like the slices of a cake, and none of them is bounded.
3. Two lines. The colour changes four times round the circle, and one line meets at most two of the four arcs, so one line is not enough. The construction of @prop:cgeo-colombian with $n = 2$ uses two lines.
4. Then a point of the other colour can lie inside the strip, between the two lines. Such a point is not separated from $A$ and $B$ by either line.
:::

::: answer chk:cgeo-rotating
1. $k = \lfloor 5/2 \rfloor = 2$. The line passes through one point, so $6 - 1 - 2 = 3$ points lie on its right.
2. Directly before the change, the line through $P$ has the height $\varepsilon t < 0$ at $x = t$, so $Q = (t, 0)$ lies above it, on its left. Directly after the change, the line through $Q$ with direction $(1, -\varepsilon)$ has the height $-\varepsilon (0 - t) = \varepsilon t < 0$ at $x = 0$, so $P$ lies above it, on its left as well.
3. The walk starts at 0, ends at $-1$, and moves by one at each step. So it takes the value $-1$ at some step, and there is a first such step.
4. At a special direction the line can pass through two points, at a change of pivot. Then the count on its left need not be $k$, and @lem:cgeo-parallel does not apply, since it speaks of directions that are not special.
:::

::: answer chk:cgeo-triangulations
1. $10 - 3 = 7$ diagonals and $10 - 2 = 8$ triangles.
2. Five: one for each corner, from which the two diagonals start.
3. Colour $v_1$ with the first colour, then $v_2, v_3, v_4, v_5, v_6$ in turn with the second, third, second, third and second colour. The classes have 1, 3 and 2 corners. One guard at $v_1$ sees the whole hexagon.
4. Arcs $3, 3, 6$: yes, two equal odd arcs. Arcs $2, 2, 8$: no, there is no odd arc, so no side is good. Arcs $1, 5, 6$: no, the two good sides have different lengths.
:::

::: answer chk:cgeo-lattice
1. The legs hold 5 and 7 lattice points, and the long side from $(4, 0)$ to $(0, 6)$ has $\gcd(4, 6) + 1 = 3$. The corners are counted twice, so $B = 5 + 7 + 3 - 3 = 12$. The area is 12, so $I = 12 - 6 + 1 = 7$.
2. No, since $\gcd(12, 18) = 6$. The segment holds $6 + 1 = 7$ lattice points: $(2k, 3k)$ for $k = 0, \dots, 6$.
3. The sides have the vectors $(1, 2)$, $(-2, 1)$, $(-1, -2)$ and $(2, -1)$. Each has length $\sqrt{5}$, so the area is 5. Each vector has coprime coordinates, so $B = 4$, and $I = 5 - 2 + 1 = 4$.
4. The two ends of the segment lie on the boundary of $P$, so they count in $B$ and not in $I$. Only the other $k - 2$ points of the segment lie inside $P$.
:::

## Exercises

::: solution exr:cgeo-corners-count
(a) The points do not all lie on one line. A hull with at most two corners would be a point or a segment, and all points would lie on it. So the hull has at least three corners.

(b) Take $m$ corners of a regular $m$-gon, and put the other $8 - m$ points close to the centre, in general position. For $m = 8$ all eight points are corners of a regular octagon. For $m < 8$ the points near the centre lie in a triangle of three corners, so by @prop:cgeo-corner they are not corners.
:::

::: solution exr:cgeo-chain-run
The sorted list is $(0, 0)$, $(1, 6)$, $(2, 3)$, $(3, 1)$, $(5, 4)$, $(6, 0)$. In the lower chain $(2, 3)$ removes $(1, 6)$, then $(3, 1)$ removes $(2, 3)$, and $(6, 0)$ removes $(5, 4)$ and then $(3, 1)$. The lower chain is $(0, 0)$, $(6, 0)$. In the upper chain, read from right to left, $(5, 4)$ and then $(3, 1)$ are added. The point $(2, 3)$ removes $(3, 1)$, and $(1, 6)$ removes $(2, 3)$. Last, $(0, 0)$ is added and dropped again. The hull is $(0, 0)$, $(6, 0)$, $(5, 4)$, $(1, 6)$.
:::

::: solution exr:cgeo-regions-six
By @prop:lines-regions there are $1 + \frac{6 \cdot 7}{2} = 22$ regions. By @prop:cgeo-bounded, $\binom{5}{2} = 10$ are bounded and $2 \cdot 6 = 12$ are unbounded. Seven lines make $1 + 28 = 29$ regions, which is 7 more. Of these 29, $\binom{6}{2} = 15$ are bounded and 14 unbounded, so 5 of the 7 new regions are bounded.
:::

::: solution exr:cgeo-pick-check
All sides lie on grid lines, so each side of length $\ell$ adds $\ell$ boundary points. The sides have the lengths 5, 2, 3, 3, 2, 5, so $B = 20$. The points inside are $(1, 1)$, $(2, 1)$, $(3, 1)$, $(4, 1)$, $(1, 2)$, $(1, 3)$, $(1, 4)$, so $I = 7$. Then $I + B/2 - 1 = 7 + 10 - 1 = 16$. The polygon is a $5 \times 2$ rectangle and a $2 \times 3$ rectangle on top of it, with area $10 + 6 = 16$.
:::

::: solution exr:cgeo-visible-count
By @prop:cgeo-visible we count the pairs with $\gcd(a, b) = 1$. For $a = 1, \dots, 6$ the numbers of such $b$ are $6, 3, 4, 3, 5, 2$, so 23 points are visible. With $a = 6$ the hidden points are $(6, 2)$, hidden by $(3, 1)$, then $(6, 3)$, hidden by $(2, 1)$, then $(6, 4)$, hidden by $(3, 2)$, and $(6, 6)$, hidden by $(1, 1)$.
:::

::: solution exr:cgeo-comb-small
(a) By @thm:cgeo-art-gallery, $\lfloor 4/3 \rfloor = \lfloor 5/3 \rfloor = 1$ guard is enough. In the proof, the guard stands at a corner of the smallest colour class, and that corner lies in every triangle.

(b) Take the comb of @fig:cgeo-gallery with two teeth: the corners $(0, 0)$, $(4, 0)$, $(4, 3)$, $(3, 0.2)$, $(1, 0.2)$, $(0, 3)$. A point that sees the tip $(0, 3)$ lies in the left tooth or close below it, and a point that sees the tip $(4, 3)$ lies in the right tooth or close below it. The base is so thin that these two parts do not meet, so one guard cannot see both tips.
:::

::: solution exr:cgeo-convex-count
By @prop:php-klein each of the $\binom{n}{5}$ sets of five points contains at least one set of four in convex position. A fixed set of four lies in exactly $n - 4$ sets of five, one for each fifth point. So when we list one convex set of four for each set of five, each convex set of four appears at most $n - 4$ times. Hence there are at least $\binom{n}{5}/(n - 4)$ of them.
:::

::: solution exr:cgeo-two-colour-regions
Give each line a direction. For a region $R$, let $c(R)$ be the number of lines that have $R$ on their left; this is well defined, since a region lies on one side of each line. Colour $R$ with the first colour when $c(R)$ is even and with the second when it is odd. Two regions with a common side of positive length lie on different sides of the line that holds this side. They lie on the same side of every other line, since no other line crosses the inside of the common side. So their values of $c$ differ by one, and their colours differ.
:::

::: solution exr:cgeo-halving-count
Take a point $q$, and a direction that is not special. Let $j$ points lie on the left of the line through $q$. As in the proof of @lem:cgeo-turn, turn the direction by $180°$. The count on the left goes from $j$ to $n - 1 - j$ in steps of one. The two numbers $\frac{n-2}{2}$ and $\frac{n}{2}$ lie between $j$ and $n - 1 - j$, so at some moment the count changes between them. At that moment the line passes through $q$ and a second point $r$, and the other $n - 2$ points split as $\frac{n-2}{2}$ and $\frac{n-2}{2}$. So the line $qr$ is a halving line through $q$.

Every one of the $n$ points lies on a halving line, and each halving line passes through exactly two points. So there are at least $n/2$ halving lines.
:::

::: solution exr:cgeo-windmill-hull
(a) The start has the count 0 on the left, and by @lem:cgeo-swap the count stays 0 when the line passes through only one point.

(b) Whenever the line passes through its pivot only, all other points lie strictly on its right, so the pivot is a corner. Conversely, let $q$ be a corner. Some line through $q$ has all other points strictly on one side; give it the direction that puts them on its right, and turn it a little so that its direction is not special. As in the proof of @prop:cgeo-windmill, the windmill reaches this direction once in each full turn. At that moment the line has the count 0 and this direction, so by the uniqueness in @lem:cgeo-parallel it is the line through $q$, and $q$ is the pivot.

(c) A point inside the hull is not a corner, so by (b) it is never a pivot.
:::

::: solution exr:cgeo-angles
First proof. Suppose that at most two corners have angles less than $180°$. The other $n - 2$ or more corners have angles of at least $180°$, and the angles at the two corners are positive. So the sum is more than $(n - 2) \cdot 180°$. This contradicts the angle sum $(n - 2) \cdot 180°$ that follows from @thm:cgeo-triangulation.

Second proof. The convex hull of the corners has at least three corners (@exr:cgeo-corners-count). Let $c$ be one of them, and let $\ell$ be a line through $c$ with all other corners strictly on one side. Then the whole polygon lies on that side of $\ell$, and near $c$ it lies between its two sides at $c$. So its angle at $c$ is less than $180°$.
:::

::: solution exr:cgeo-two-ears
A triangulation has $n - 2$ triangles, and each of the $n$ sides of the polygon is a side of exactly one triangle. A triangle with all three sides on the boundary would be the whole polygon, so for $n \ge 4$ each triangle holds at most two sides of the polygon. If at most one triangle held two sides, the triangles would hold at most $2 + (n - 3) = n - 1$ sides of the polygon, less than $n$. So at least two triangles hold two sides, and these are ears.
:::

::: solution exr:cgeo-pick-equilateral
Suppose that a lattice triangle is equilateral with side $s$. The side joins two lattice points, so $s^2 = a^2 + b^2$ for integers $a$, $b$, and $s^2$ is a positive integer. By @eq:cgeo-pick the area $I + B/2 - 1$ is rational. But the area of the equilateral triangle is $\frac{\sqrt{3}}{4} s^2$, and $\sqrt{3}$ is irrational. This is a contradiction.
:::

::: solution exr:cgeo-isosceles-small
Number the corners $0, \dots, 7$.

(a) The arcs add up to 8, and an iso-good triangle has two equal odd arcs. So the arcs are $1, 1, 6$ or $3, 3, 2$.

(b) Take the triangle $0, 3, 6$ with arcs $3, 3, 2$. Add the diagonals $0 2$ and $3 5$. The triangles $0 1 2$, $3 4 5$ and $6 7 0$ have arcs $1, 1, 6$. With $0 3 6$ this gives 4 iso-good triangles, and the dissection uses the 5 diagonals $0 3$, $3 6$, $6 0$, $0 2$, $3 5$.

(c) Cut off the four triangles $0 1 2$, $2 3 4$, $4 5 6$, $6 7 0$ by the diagonals $0 2$, $2 4$, $4 6$, $6 0$, and cut the square $0 2 4 6$ by the diagonal $0 4$. The four triangles at the boundary are iso-good, and the two in the square have arcs $2, 2, 4$. A computer search over all 132 dissections of the octagon finds 36 with four iso-good triangles and none with more.
:::

::: solution exr:cgeo-pick-cases
(a) Each of the four sides of the rectangle contains a corner of $T$, since the rectangle is the smallest. Three corners meet four sides, so some corner of $T$ lies on two sides. These two sides are not opposite, since $T$ has positive width and height, so the corner is a corner of the rectangle.

(b) Let $A$ be a corner of $T$ at a corner of the rectangle. There are three cases.

- The other two corners $B$, $C$ lie on the two sides of the rectangle that do not contain $A$, and neither is a corner of the rectangle. Then the rectangle is $T$ together with three right triangles, as in @fig:cgeo-pick.
- A second corner $B$ of $T$ is a neighbouring corner of the rectangle, so $AB$ is a side of the rectangle. Then $C$ lies on the opposite side, and the rectangle is $T$ together with at most two right triangles.
- A second corner $B$ is the opposite corner of the rectangle, so $AB$ is a diagonal. Then $C$ lies inside the rectangle or on its boundary, on one side of $AB$. The half of the rectangle on the other side of $AB$ is one right triangle. The half on the side of $C$ is $T$ together with two right triangles and the small rectangle that has $C$ and a corner of the big rectangle as opposite corners.

(c) The rectangles and the right triangles satisfy Pick's formula by Steps 2 and 3. In each case we glue the pieces to $T$ one at a time, along segments between lattice points. By Step 1, when two of the three polygons satisfy the formula, so does the third, so at each step the formula passes from the larger polygon to $T$ together with fewer pieces. At the end it holds for $T$.
:::

::: solution exr:cgeo-windmill-code
The counts 3 and 4 work for every set. In a run with 100 sets, the counts 2 and 5 failed for one set. The counts 1 and 6 worked for about a third of the sets, and the counts 0 and 7 worked for none. With 8 points, $k = 3$ is the count of @prop:cgeo-windmill. For $k = 4$ the same proof works: in the proof of @lem:cgeo-turn the count takes every value between $j$ and $7 - j$, and both 3 and 4 lie between these two numbers. So every point $q$ has a direction with 4 points on the left of the line through $q$, and the rest of the proof does not change. The same argument shows that a count $k$ works for a set exactly when every point has a line through it with $k$ points on its left. For $k \le 2$ or $k \ge 5$ a point near the middle of the set may have no such line, and then it is never a pivot. For $k = 0$ and $k = 7$, @exr:cgeo-windmill-hull shows that only the corners of the hull are pivots, so these counts work only when all 8 points are corners.
:::

::: solution exr:cgeo-hull-code
A run with the random seed 1 gave the averages 6.0, 12.3, 18.7, 23.7 and 30.9 corners. Each tenfold growth of $n$ adds about 6 corners, so the average grows like a multiple of $\ln n$. The multiple is close to $8/3$, since $\frac{8}{3} \ln 10 \approx 6.1$. Most of the points lie inside the hull, and the corners are a small fraction of them.
:::

::: hint exr:cgeo-chain-proof
For the lower chain, use induction on $j$. The point read last has the largest $x$, so it is a corner of the lower part. A point $q$ of the old chain stays a corner of the lower part exactly when the new point $r$ lies above the line through $q$ and its next point on the chain. Show that the points removed by the rule are exactly those that stop being corners, and that they form an end segment of the chain. For the upper chain use the same argument with the picture turned by $180°$.
:::

::: hint exr:cgeo-lattice-pentagon
Suppose that a convex lattice pentagon has no lattice point inside, and take one of least area; the areas are multiples of $\frac{1}{2}$ by @eq:cgeo-pick, so a least one exists. By the pigeonhole principle two corners have coordinates of the same parities, so their midpoint $M$ is a lattice point. If the two corners are not neighbours, $M$ lies inside the pentagon. If they are neighbours $A$ and $B$, replace $A$ by $M$, and show that the new pentagon is convex, has a smaller area, and has no lattice point inside.
:::

::: hint exr:cgeo-circle-three
Take two neighbouring corners $A$ and $B$ of the hull, so that all other points lie on one side of the line $AB$. For each other point $C$ look at the angle $ACB$. Show that these $2n + 1$ angles are different, and that $D$ lies inside the circle through $A$, $B$, $C$ exactly when the angle $ADB$ is larger than the angle $ACB$. Take $C$ with the middle angle.
:::

::: hint exr:cgeo-lines-triangles
Fix a line $\ell$. Among the crossing points of two other lines, take a point $P$ closest to $\ell$. The two lines through $P$ cut a triangle off together with $\ell$. Show that a line that entered this triangle would create a crossing point closer to $\ell$. For the count, note that each triangle has three sides.
:::
