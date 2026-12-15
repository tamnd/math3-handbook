---
title: Polygons and triangulations
---

A polygon is a closed path of segments, its sides, such that two sides meet only when they are neighbours, and then only at their common corner. By the Jordan curve theorem for polygons (@thm:col-jordan), a polygon has an inside and an outside. A diagonal of a polygon is a segment between two corners that lies inside the polygon, except for its two ends. Convex polygons are the easy case: there every segment between two corners that are not neighbours is a diagonal. In general many of these segments leave the polygon.

## Every polygon has a diagonal

::: lemma lem:cgeo-diagonal (A diagonal exists)
Every polygon with $n \ge 4$ corners has a diagonal.
:::

::: proof
Let $v$ be the corner with the least $x$-coordinate, and the least $y$-coordinate among those. The whole polygon lies on the right of the vertical line through $v$ or on it, so the angle of the polygon at $v$ is less than $180°$. Let $u$ and $w$ be the neighbours of $v$. Near $v$, the triangle $uvw$ lies inside the polygon.

If no corner other than $u$, $v$, $w$ lies in the triangle $uvw$, then no side can enter the triangle without ending in it, and $uw$ is a diagonal. Otherwise, among the corners in the triangle take a corner $x$ that is as far as possible from the line $uw$. The line through $x$ parallel to $uw$ cuts off a smaller triangle at $v$, and no corner lies strictly inside it. A side that met the segment $vx$ at a point other than $x$ would have to enter this small triangle through the parallel line and end at a corner strictly inside it. No such corner exists. So $vx$ meets no side, it starts into the inside at $v$, and it is a diagonal.
:::

@fig:cgeo-diagonal shows both cases. Note that $uw$ fails to be a diagonal in the second case, so the choice of $x$ matters.

::: figure fig:cgeo-diagonal {fig=d11-cgeo-diagonal}
In both polygons $v$ is the leftmost corner and $u$, $w$ are its neighbours. Left: the triangle $uvw$ holds no other corner, and $uw$ is a diagonal. Right: four corners lie in the triangle $uvw$, and the segment $uw$ leaves the polygon. The corner $x$ is the farthest from the line $uw$, and $vx$ is a diagonal.
:::

A triangulation of a polygon is a set of diagonals, no two of which meet except at their ends, that cut the polygon into triangles.

::: theorem thm:cgeo-triangulation (Triangulations)
Every polygon with $n \ge 3$ corners has a triangulation. Every triangulation of it uses $n - 3$ diagonals and has $n - 2$ triangles.
:::

::: proof
We use induction on $n$. A triangle needs no diagonal. For $n \ge 4$, a diagonal from @lem:cgeo-diagonal cuts the polygon into two polygons with $n_1$ and $n_2$ corners, where $n_1, n_2 < n$ and $n_1 + n_2 = n + 2$, since the two ends of the diagonal belong to both. Triangulate both parts by the induction hypothesis.

For the counts, take any triangulation with $n \ge 4$; it has at least one diagonal, and this diagonal splits it into triangulations of the two parts. By induction the number of diagonals is $(n_1 - 3) + (n_2 - 3) + 1 = n - 3$, and the number of triangles is $(n_1 - 2) + (n_2 - 2) = n - 2$.
:::

The angles of the $n - 2$ triangles fill the angles of the polygon, so the angles of a polygon with $n$ corners add up to $(n - 2) \cdot 180°$.

## Three colours and the art gallery

In 1973 V. Klee asked how many guards are needed to watch an art gallery whose floor is a polygon with $n$ corners. A guard stands at a point and sees every point that the segment from the guard reaches without leaving the polygon. Chvátal answered the question two years later [@chvatal1975], and Fisk found the proof below [@fisk1978].

::: lemma lem:cgeo-three-colours (Three colours for a triangulation)
The corners of a triangulated polygon can be coloured with three colours so that every triangle has one corner of each colour.
:::

::: proof
We use induction on the number of corners. For a triangle, give its corners three colours. Otherwise take a diagonal of the triangulation. It splits the polygon into two triangulated polygons with fewer corners. Colour each part by the induction hypothesis. In each part the two ends of the diagonal have different colours, since they lie in a common triangle. Rename the colours of the second part so that the two ends get the same colours as in the first part. Then the colourings agree on the shared corners, and every triangle has three colours.
:::

::: theorem thm:cgeo-art-gallery (The art gallery theorem)
Every polygon with $n \ge 3$ corners can be watched by $\lfloor n/3 \rfloor$ guards. For every $n \ge 3$ some polygon with $n$ corners needs $\lfloor n/3 \rfloor$ guards.
:::

::: proof
Triangulate the polygon by @thm:cgeo-triangulation, and colour its corners by @lem:cgeo-three-colours. The three colour classes have $n$ corners together, so the smallest class has at most $\lfloor n/3 \rfloor$ corners. Put a guard at each corner of this class. Every triangle has a corner of this colour, and a guard at a corner of a triangle sees the whole triangle, since the triangle is convex. The triangles cover the polygon, so the guards see all of it.

For the second statement let $k = \lfloor n/3 \rfloor$ and take the comb of @fig:cgeo-gallery with $k$ teeth and $3k$ corners. Its base is a thin strip. A point that sees the tip of a tooth lies in that tooth or in the part of the strip close below it. For a thin enough strip these parts are disjoint for different teeth. So each tooth needs its own guard. For $n = 3k + 1$ or $3k + 2$, bend the bottom side of the comb a little at one or two points to get $n$ corners.
:::

::: figure fig:cgeo-gallery {fig=d11-cgeo-gallery}
Left: a polygon with 11 corners, cut into 9 triangles by 8 diagonals. The corners carry three colours, and every triangle has one corner of each colour. The smallest colour class has 3 corners, circled, and guards there watch the whole polygon. Right: a comb with 4 teeth and 12 corners, which needs 4 guards.
:::

The proof is a pigeonhole argument on a colouring, as in Chapter 5 and Chapter 8: three classes share $n$ corners, so one class has at most a third of them. The colouring does the geometric work.

## The 2006-gon

::: example ex:cgeo-imo2006 (IMO 2006, Problem 2)
Let $P$ be a regular 2006-gon. A diagonal of $P$ is called good if its endpoints divide the boundary of $P$ into two parts, each composed of an odd number of sides of $P$. The sides of $P$ are also called good. Suppose $P$ has been dissected into triangles by 2003 diagonals, no two of which have a common point in the interior of $P$. Find the maximum number of isosceles triangles having two good sides that could appear in such a configuration.

This is Problem 2 of the olympiad held in Ljubljana [@imo2006]. The answer is 1003. We solve the problem for a regular polygon with $2m$ corners, where the answer is $m$.
:::

The corners of a regular $2m$-gon lie on a circle. Let a triangle of the dissection have corners at corners of the polygon. Its three sides cut the boundary, and for each side we count the polygon sides on the part of the boundary that does not contain the third corner. Call these three numbers the arcs $a$, $b$, $c$ of the triangle; then $a + b + c = 2m$.

A side with arc $a$ splits the boundary into parts with $a$ and $2m - a$ sides, which have the same parity. So the side is good exactly when $a$ is odd. Two sides of the triangle are equal exactly when their arcs are equal, since the chords of a circle are equal when their arcs are equal, and $a = 2m - b$ would force $c = 0$. As $a + b + c$ is even, either no arc or exactly two arcs are odd. So a triangle is isosceles with two good sides, which we call iso-good, exactly when two of its arcs are equal and odd. Then the third arc is even.

::: lemma lem:cgeo-iso-region (The bound for one region)
Let $AB$ be a side or a diagonal of the dissection, and let $L$ be one of the two parts of the boundary between $A$ and $B$, with $s$ sides, where $s \le m$. Then at most $s/2$ iso-good triangles of the dissection lie in the region between $AB$ and $L$.
:::

::: proof
We use induction on $s$. If $s = 1$, then $AB$ is a side and the region holds no triangle. Let $s \ge 2$. The triangle of the dissection on $AB$ inside the region has its third corner $C$ on $L$. Let $a$ and $b$ be the numbers of sides of $L$ from $A$ to $C$ and from $C$ to $B$, so $a + b = s$ and $a, b \ge 1$. The other triangles in the region lie in the regions of $AC$ and of $CB$, and by the induction hypothesis these hold at most $\lfloor a/2 \rfloor$ and $\lfloor b/2 \rfloor$ iso-good triangles.

The arcs of $ABC$ are $a$, $b$ and $2m - s$, and $2m - s \ge m \ge s > a, b$. If $ABC$ is iso-good, its two equal odd arcs must be $a$ and $b$. Then the total is at most $\frac{a-1}{2} + \frac{b-1}{2} + 1 = \frac{s}{2}$. If $ABC$ is not iso-good, the total is at most $\frac{a}{2} + \frac{b}{2} = \frac{s}{2}$.
:::

::: proposition prop:cgeo-isosceles (The 2006-gon)
In every dissection of a regular $2m$-gon into triangles by $2m - 3$ diagonals that do not cross, at most $m$ triangles are iso-good, and some dissection has exactly $m$.
:::

::: proof
Let $O$ be the centre of the polygon. If $O$ lies on a diagonal of the dissection, this diagonal splits the boundary into two parts with $m$ sides each, and @lem:cgeo-iso-region gives at most $\frac{m}{2} + \frac{m}{2} = m$ iso-good triangles.

Otherwise $O$ lies inside a triangle $ABC$ of the dissection with arcs $a$, $b$, $c$. A triangle in a circle contains the centre only when each of its arcs is less than half of the circle, so $a, b, c < m$. The lemma applies to the three regions beyond the sides of $ABC$. If $ABC$ is iso-good, say with $a = b$ odd and $c$ even, the total is at most $\frac{a-1}{2} + \frac{b-1}{2} + \frac{c}{2} + 1 = m$. If not, it is at most $\frac{a + b + c}{2} = m$.

For the example, number the corners $P_0, P_1, \dots, P_{2m-1}$ round the polygon. The $m$ diagonals $P_{2i} P_{2i+2}$, with indices modulo $2m$, cut off the $m$ triangles $P_{2i} P_{2i+1} P_{2i+2}$ with arcs 1, 1 and $2m - 2$; each is iso-good. What remains is the $m$-gon $P_0 P_2 \dots P_{2m-2}$, which $m - 3$ more diagonals triangulate. This uses $2m - 3$ diagonals in all, as the problem demands, and @fig:cgeo-2006 shows it for $m = 6$.
:::

::: figure fig:cgeo-2006 {fig=d11-cgeo-2006}
Left: a regular 12-gon dissected by 9 diagonals. The six shaded triangles are iso-good, so the bound $m = 6$ is reached. Right: the step of @lem:cgeo-iso-region. The diagonal $AB$ cuts off a part with 6 sides, and the triangle $ABC$ has arcs $a = b = 3$ on this part, so $AC = CB$ and both are good.
:::

The figure script also checks the bound by computer: for $m = 2, \dots, 9$ a dynamic program over all dissections of the regular $2m$-gon finds the largest number of iso-good triangles, and it is $m$ each time.

::: check chk:cgeo-triangulations
1. A triangulation of a polygon with 10 corners has how many diagonals and how many triangles?
2. How many triangulations does a convex pentagon have?
3. A convex hexagon $v_1 \dots v_6$ is triangulated by the diagonals $v_1 v_3$, $v_1 v_4$ and $v_1 v_5$. Colour it by @lem:cgeo-three-colours. How large are the three classes, and where should the guard stand?
4. In a regular 12-gon, which of the triangles with arcs $3, 3, 6$, with arcs $2, 2, 8$ and with arcs $1, 5, 6$ are iso-good?
:::
