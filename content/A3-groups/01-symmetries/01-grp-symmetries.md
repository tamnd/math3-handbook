---
title: Symmetries of a figure
---

A square looks the same after a quarter turn, and the same after a flip across a diagonal. This section counts such moves for a square, a triangle and a snowflake. It then puts the moves of the triangle in a table, and the table shows the rules that the next section turns into the axioms of a group.

## Moves that keep a figure in place

Cut a square out of paper and lay it in a square hole of the same size. In how many ways can you pick it up and put it back so that it fills the hole again? You can turn it by $0$, $90$, $180$ or $270$ degrees. You can also turn it over, and then four more positions appear. To tell the positions apart, write the numbers 1 to 4 at the corners. The hole has four fixed places, and a move sends the corner at each place to another place.

::: definition def:grp-symmetry (Symmetry of a figure)
Let $F$ be a set of points in the plane. A **symmetry** of $F$ is a bijection $g$ of the plane onto itself that keeps all distances, $|g(P) - g(Q)| = |P - Q|$ for all points $P$ and $Q$, and that maps $F$ onto $F$.
:::

::: lean def:grp-symmetry
:::

The bijections of the plane are the functions with an inverse in the sense of F1 (@thm:bijective-iff-inverse). A symmetry moves the whole plane, not only the figure. A turn of the square by $90$ degrees about its centre is a symmetry, and so is the reflection in one of its diagonals. A shift of the plane moves the square off itself, so it is not a symmetry of the square.

The figure at the start of the chapter, @fig:grp-opening, draws the eight symmetries of the square. We call the turn by $90$ degrees counterclockwise $r$, and the reflection in the diagonal through the place 1 $s$. Read the names below the squares as instructions: $rs$ means first $s$, then $r$. This order is the order of the composition $f \circ g$ of functions in F1 (@def:composition), where $g$ acts first.

Why are there exactly eight? A symmetry keeps distances, so it also keeps the segments of the plane. Indeed a point $M$ lies on the segment from $A$ to $B$ exactly when $|A - M| + |M - B| = |A - B|$, and this equation only uses distances. A corner of the square is a point of the square that lies inside no segment of the square. So a symmetry maps corners to corners. Two corners are neighbours when their distance is the side length, and not the diagonal, so a symmetry also maps neighbours to neighbours.

Now count. The corner 1 can go to any of the four places. Its neighbour 2 must then go to one of the two neighbours of that place. After these two choices the image of the corner 3 is fixed too: it is the other neighbour of the image of 2. @sec:grp-dihedral shows that three corners, which do not lie on a line, fix the whole symmetry. So there are at most $4 \cdot 2 = 8$ symmetries, and @fig:grp-opening shows eight of them.

## Composing two symmetries

If $g$ and $h$ are symmetries of $F$, so is their composite $gh = g \circ h$. It is a bijection by F1 (@cor:fun-comp-bijective), it keeps distances since $g$ and $h$ do, and it maps $F$ onto $F$. The inverse $g^{-1}$ of a symmetry is a symmetry too. The identity map $e$ of the plane is a symmetry of every figure.

Compose two symmetries of an equilateral triangle. Number its places 1, 2, 3 counterclockwise from the top. Let $r$ be the turn by $120$ degrees counterclockwise, and let $s$ be the reflection in the vertical axis through the place 1. @fig:grp-compose-symmetries does $r$ and then $s$. The result keeps the corner at the place 2 where it is and swaps the other two. So $sr$ is the reflection in the axis through the place 2.

::: figure fig:grp-compose-symmetries {fig=a3-grp-compose-symmetries width=0.95}
A turn followed by a reflection is a reflection. Top row: the turn $r$ by $120$ degrees, then the reflection $s$ in the fixed vertical axis. Bottom row: the reflection in the axis through the place 2 gives the same triangle in one step, so $sr$ is that reflection. It equals $r^2 s$.
:::

The other order gives a different symmetry. First $s$ swaps the places 2 and 3; then $r$ turns. The corner that started at 3 sits at the place 2 after $s$, and $r$ moves it to the place 3. The corner 1 goes to the place 2, and the corner 2 to the place 1. So $rs$ fixes the corner 3 and is the reflection in the axis through the place 3. Thus $rs \neq sr$: the order of the moves matters.

::: example ex:grp-triangle-six (The six symmetries of a triangle)
The argument for the square works for the triangle. Each corner is a neighbour of each other corner, so the corner 1 has three places to go, and then the corner 2 has two. That gives at most $3 \cdot 2 = 6$ symmetries. Six appear: the turns $e$, $r$, $r^2$ by $0$, $120$ and $240$ degrees, and the three reflections $s$, $rs$, $r^2 s$, one in each axis through a corner.
:::

## The table of the triangle

Every product of two of the six symmetries is again one of the six. A table lists all 36 products at once. @fig:grp-triangle-table puts the product $ab$ in the row of $a$ and the column of $b$, with $b$ done first.

::: figure fig:grp-triangle-table {fig=a3-grp-triangle-table width=0.6}
The table of the six symmetries of an equilateral triangle. The row $a$ and the column $b$ hold $ab$, first $b$ and then $a$. Turns are in blue and reflections in orange. Each row and each column holds each symmetry once, and the table is not symmetric about its diagonal. The row $s$ and the column $r$ hold $r^2 s$, and the row $r$ and the column $s$ hold $rs$.
:::

The table shows four rules, and each one holds for the symmetries of every figure.

1. Each product of two symmetries is a symmetry.
2. The order of doing three moves in a row does not depend on how we group them: $(ab)c = a(bc)$. Both sides are the composite of the three maps, and composition of functions is associative (@prop:fun-comp-assoc).
3. The identity $e$ changes nothing: its row and its column repeat the headings.
4. Each symmetry has an undo: each row holds $e$ once, and the column of that $e$ is the inverse.

The table also shows what is not a rule. The product $ab$ need not equal $ba$, as $rs$ and $sr$ showed. A turn followed by a turn is a turn, a reflection followed by a reflection is a turn, and a turn and a reflection give a reflection. That is the block pattern in @fig:grp-triangle-table.

## A snowflake

A snowflake grows with six equal arms. @fig:grp-snowflake draws an ideal one. Its symmetries are the six turns by $0, 60, 120, 180, 240$ and $300$ degrees, and the six reflections in the axes that the figure dashes: three along the arms and three halfway between them. That makes twelve. The count works as before: the tip of one arm can go to six places, and then the snowflake can lie face up or face down.

::: figure fig:grp-snowflake {fig=a3-grp-snowflake width=0.45}
An ideal snowflake and its six axes of reflection: three along the arms (blue) and three between the arms (orange). The turn by $60$ degrees maps the snowflake onto itself, so its six turns and six reflections give twelve symmetries.
:::

The square, the triangle and the snowflake give three sets of moves with the same four rules. @sec:grp-dihedral treats all regular polygons at once. The next section takes the four rules as the definition of a group.

::: check chk:grp-symmetries
1. How many symmetries does a rectangle that is not a square have? Describe them.
2. In the notation of @fig:grp-opening, which symmetry is $s r$? Use the figure, and remember that $s$ acts after $r$.
3. Does the letter Z, drawn in the plane, have a symmetry other than $e$?
:::
