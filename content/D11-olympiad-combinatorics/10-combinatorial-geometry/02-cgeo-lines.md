---
title: Lines and regions
---

Lines in the plane are in general position when no two are parallel and no three pass through one point. D1 counted the regions of such lines: $n$ lines in general position cut the plane into $1 + \frac{n(n+1)}{2}$ regions (@prop:lines-regions). Some regions are bounded and the others run off to infinity. Each region is the set of points that lie on fixed sides of all the lines, so it is an intersection of open half-planes, and it is convex.

## Bounded regions

::: proposition prop:cgeo-bounded (Bounded regions)
Let $n \ge 2$. Then $n$ lines in general position cut the plane into exactly $2n$ unbounded regions and $\binom{n-1}{2}$ bounded regions.
:::

::: proof
Draw a circle so large that all $\binom{n}{2}$ crossing points of the lines lie inside it, as in @fig:cgeo-regions. Each line meets the circle in two points, and these $2n$ points are different, since two lines meet only inside the circle. They cut the circle into $2n$ arcs.

Two lines cross inside the circle, so the two ends of one line separate the two ends of the other on the circle. Hence the circle meets the ends in the order $e_1, e_2, \dots, e_n, e_1', e_2', \dots, e_n'$, where $e_i$ and $e_i'$ are the ends of the same line.

Outside the circle the lines become $2n$ rays that do not meet. They cut the outside into $2n$ pieces, one beyond each arc, and each piece lies in one region. A bounded region is a convex polygon whose corners are crossing points, so it lies inside the circle and contains no piece. An unbounded region does not fit inside the circle, so it contains at least one piece.

Two different pieces $A$ and $B$ lie in different regions. The ends of the lines split into those on the arc from $A$ to $B$ and those on the arc from $B$ to $A$, and both sets are not empty. Suppose that every line had both ends on one of the two arcs. Then a line with both ends on the first arc and a line with both ends on the second arc would not cross inside the circle. So some line has one end on each arc. This line separates $A$ from $B$.

So there are exactly $2n$ unbounded regions, one for each piece, and the number of bounded regions is
$$1 + \frac{n(n+1)}{2} - 2n = \frac{n^2 - 3n + 2}{2} = \binom{n-1}{2}.$$
:::

::: figure fig:cgeo-regions {fig=d11-cgeo-regions}
Four lines in general position. They make 11 regions, and the three bounded ones are shaded. A large circle round the six crossing points meets the lines in 8 points, and each of the 8 unbounded regions contains one arc of the circle between two such points.
:::

## Red and blue points

The next problem asks for lines that separate two colours. A set of lines is good for a set of coloured points when no line passes through a point and no region of the lines contains points of both colours.

::: example ex:cgeo-imo2013 (IMO 2013, Problem 2)
A configuration of 4027 points in the plane is called Colombian if it consists of 2013 red points and 2014 blue points, and no three of the points of the configuration are collinear. By drawing some lines, the plane is divided into several regions. An arrangement of lines is good for a Colombian configuration if the following two conditions are satisfied: no line passes through any point of the configuration, and no region contains points of both colours. Find the least value of $k$ such that for any Colombian configuration of 4027 points, there is a good arrangement of $k$ lines.

This is Problem 2 of the olympiad held in Santa Marta, Colombia [@imo2013]. The answer is $k = 2013$. We prove the statement for $n$ red and $n + 1$ blue points; the problem is the case $n = 2013$.
:::

The upper bound uses a small lemma: two lines can cut off two points of one colour.

::: lemma lem:cgeo-strip (A strip for two points)
Let $A$ and $B$ be two points of a finite set in general position. There are two lines parallel to $AB$, one on each side of it, such that $A$ and $B$ lie between them and every other point of the set lies outside the strip between them.
:::

::: proof
No other point lies on the line $AB$, so every other point has a positive distance from this line. Let $\varepsilon$ be smaller than all these distances, and take the two lines parallel to $AB$ at distance $\varepsilon$ from it.
:::

::: proposition prop:cgeo-colombian (Separating two colours)
Let $n \ge 1$. For every set of $n$ red points and $n + 1$ blue points in general position there is a good set of $n$ lines. For some such sets no good set of $n - 1$ lines exists.
:::

::: proof
First we find $n$ lines. It is enough to make sure that every red point is separated from every blue point by at least one line. If two red points $A$ and $B$ get the two lines of @lem:cgeo-strip, then $A$ and $B$ lie in the strip and every blue point lies outside it. So one of the two lines separates each of $A$ and $B$ from each blue point. The same holds with the colours exchanged.

If $n$ is even, split the red points into $\frac{n}{2}$ pairs and give each pair its strip. This uses $n$ lines. If $n$ is odd, look at the corners of the hull. There are at least three, since the $2n + 1 \ge 3$ points do not lie on one line.

- Some corner $C$ is red. Some line through $C$ has all other points on one side; move it a little towards them. Now it separates $C$ from all other points. Split the other $n - 1$ red points into pairs and give each pair its strip. This uses $1 + (n - 1) = n$ lines.
- All corners are blue. Take two neighbouring corners $B_1$ and $B_2$ of the hull. All other points lie on one side of the line $B_1 B_2$; move it a little towards them, so that it separates $B_1$ and $B_2$ from the rest. Split the other $n - 1$ blue points into pairs and give each pair its strip. Again this uses $n$ lines.

In each case every red point is separated from every blue point, so the $n$ lines are good.

Now put the $2n + 1$ points on a circle, with the colours alternating except at one place, where two blue points are neighbours. @fig:cgeo-colombian shows the case $n = 3$. Going round the circle, the colour changes $2n$ times. Let $x$ and $y$ be neighbours on the circle with different colours. Some line of a good set separates them, so it crosses the segment $xy$. The segment and the arc from $x$ to $y$ bound a region with no other point; the line enters this region through the segment and must leave it through the arc. So each of the $2n$ arcs between neighbours of different colours meets a line. A line meets the circle at most twice, so at least $n$ lines are needed.
:::

::: figure fig:cgeo-colombian {fig=d11-cgeo-colombian}
Red points are filled dots and blue points are hollow dots. Left: three red and four blue points on a circle. The colour changes six times round the circle, and each line meets at most two of the six arcs, so three lines are needed; three lines, each cutting off one red point, are enough. Right: the strip of @lem:cgeo-strip for two red points $A$ and $B$.
:::

The two halves of the proof have different shapes. The lower bound is a count: the configuration on the circle has $2n$ places that need a line, and each line serves at most two of them. The upper bound is a construction, and for odd $n$ the hull supplies a point or a pair that one line can cut off.

::: check chk:cgeo-lines
1. Into how many regions do 5 lines in general position cut the plane? How many of them are bounded?
2. Three lines pass through one point, and no two are parallel. How many regions are there, and how many are bounded?
3. Two red and three blue points lie on a circle, and the colours alternate except at one place. How many lines does a good set need?
4. In the proof of @lem:cgeo-strip, what goes wrong if $\varepsilon$ is larger than the distance from some other point to the line $AB$?
:::
