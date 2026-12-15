---
title: The orthocentre and the paper folds
---

Now we return to the paper triangle of the opening. First we name the lines that the folds make.

::: definition def:ctr-altitude (Altitude of a triangle)
An **altitude of a triangle** is the line through a vertex perpendicular to the line of the opposite side.
:::

By @thm:pll-perpendicular-exists each vertex has exactly one altitude. Its foot on the opposite line is the foot of the perpendicular from the vertex, as in Chapter 4. In S7 the height of a triangle was a length, the distance from a vertex to the line of the opposite side. The altitude is the line, and the height is the length of its piece from the vertex to the foot.

## The folds are the altitudes

Fold the paper through the corner $A$ so that the side $BC$ falls along itself, and let the crease meet the line $BC$ at $P$. The fold lays the part of the line $BC$ on one side of the crease onto the part on the other side. So it lays the angle between the crease and the ray $PB$ onto the angle between the crease and the ray $PC$, and these two angles are equal. They form a linear pair, so their sum is $180^\circ$, and each of them is $90^\circ$. The crease is the line through $A$ perpendicular to $BC$: it is the altitude from $A$.

So the question of the front matter asks: are the three altitudes of a triangle concurrent? The method of @rem:ctr-method does not work at once, because we know no property that describes the points of an altitude, in the way that equal distances describe a perpendicular bisector. Instead we make the altitudes into perpendicular bisectors of a larger triangle (@fig:ctr-orthocentre).

::: theorem thm:ctr-orthocentre (The altitudes are concurrent)
The three altitudes of a triangle $ABC$ meet at one point $H$.
:::

::: figure fig:ctr-orthocentre {fig=s16-ctr-orthocentre width=0.64}
The lines through $A$, $B$, $C$ parallel to the opposite sides form the triangle $A'B'C'$. The points $A$, $B$, $C$ are the midpoints of its sides, so the altitudes of $ABC$, dashed, are the perpendicular bisectors of $A'B'C'$. They meet at $H$.
:::

::: proof
Through each vertex of $ABC$ draw the line parallel to the opposite side; by the parallel axiom (@def:pll-axiom-parallel) there is exactly one. Call these lines $a'$ through $A$, $b'$ through $B$ and $c'$ through $C$. The lines $b'$ and $c'$ meet. If they were parallel, then $CA \parallel b' \parallel c' \parallel AB$, and by @cor:pll-transitive the lines $CA$ and $AB$ would be parallel, but they meet at $A$. Let $A'$ be the point where $b'$ and $c'$ meet. In the same way, $c'$ and $a'$ meet at $B'$, and $a'$ and $b'$ meet at $C'$.

The quadrilateral $ABA'C$ has $AB \parallel CA'$ and $AC \parallel BA'$, so it is a parallelogram. Its opposite sides are equal (@thm:pgm-properties), so $BA' = AC$. In the same way $ACBC'$ is a parallelogram, and $BC' = AC$. So the points $A'$ and $C'$ of the line $b'$ are both at the distance $AC$ from $B$. They are different points. The diagonals $AA'$ and $BC$ of the parallelogram $ABA'C$ cross (@lem:pgm-convex and @lem:pgm-diagonals), so the line $AA'$ is not parallel to $BC$. So $A'$ is not on the line $a'$, which contains $C'$. So $B$ is the midpoint of $A'C'$. In the same way, $C$ is the midpoint of $A'B'$ and $A$ is the midpoint of $B'C'$. The points $A'$, $B'$, $C'$ are not collinear, because the lines $A'B'$ and $A'C'$ are $c'$ and $b'$, which are different lines.

The altitude from $B$ is perpendicular to $CA$. The line $A'C'$, which is $b'$, is parallel to $CA$, so the altitude from $B$ is perpendicular to $A'C'$ as well (@cor:pll-perp-to-parallel). It passes through the midpoint $B$ of $A'C'$, so it is the perpendicular bisector of $A'C'$. In the same way, the altitudes from $A$ and from $C$ are the perpendicular bisectors of $B'C'$ and of $A'B'$. By @thm:ctr-circumcentre, applied to the triangle $A'B'C'$, these three lines meet at one point.
:::

::: definition def:ctr-orthocentre (Orthocentre)
The point $H$ where the three altitudes meet is the **orthocentre** of the triangle.
:::

The Greek word *orthos* means straight or upright, as in a right angle. The proof shows more than the theorem: the orthocentre of $ABC$ is the circumcentre of the larger triangle $A'B'C'$. This answers the question of the opening. The three folds are the three altitudes, and they meet at the orthocentre.

## Where is the orthocentre?

For an acute triangle the orthocentre lies inside, as in @fig:ctr-opening (a). For a right triangle with the right angle at $C$, the legs $CA$ and $CB$ are two of the altitudes, so $H = C$. For a triangle with an obtuse angle at $C$, the orthocentre lies outside, beyond $C$, as in @fig:ctr-opening (b). There the feet of the altitudes from $A$ and from $B$ lie on the extensions of the sides, and the folds of the paper meet only when we extend them across the table (@exr:ctr-obtuse-h).

::: pitfall pit:ctr-altitude-segments (The altitude is a line, not a segment)
In S7 the altitude was drawn as the segment from a vertex to the foot. For an obtuse triangle these three segments have no common point: two of them lie outside the triangle and stop at their feet. The theorem is about the lines. If you replace the lines by segments, the statement becomes false.
:::

::: example ex:ctr-isosceles-centres (An isosceles triangle)
Let $AB = AC$, and let $D$ be the midpoint of $BC$. By @cor:cgr-isosceles-half the line $AD$ is perpendicular to $BC$ and bisects $\angle A$. So the line $AD$ is at the same time the median from $A$, the altitude from $A$, the bisector of $\angle A$ and the perpendicular bisector of $BC$. The four centres $O$, $I$, $G$ and $H$ all lie on this line. For an equilateral triangle the same holds for each vertex, and the four centres are one point.
:::

::: check chk:ctr-orthocentre
1. A triangle has a right angle at $B$. Where is its orthocentre?
2. In the proof of @thm:ctr-orthocentre, which theorem gives $BA' = AC$?
3. Why does the method of @rem:ctr-method not work at once for the altitudes?
4. An isosceles triangle has $AB = AC = 5$ cm and $BC = 6$ cm. How far is its centroid from $BC$?
:::
