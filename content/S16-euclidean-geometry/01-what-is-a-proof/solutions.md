---
title: Solutions
---

## Check yourself

::: answer chk:prf-why
1. Yes, 16, as long as no three of the lines pass through one point inside the circle.
2. $41^2 + 41 + 41 = 41 \cdot 43 = 1763$. It is not a prime.
3. No: a measurement is not on the list of reasons. Yes: a definition is a reason.
:::

::: answer chk:prf-terms
1. Point, line, distance and angle measure.
2. Too wide. A quadrilateral with right angles at both ends of one side, and the angles $60^\circ$ and $120^\circ$ at the other two corners, has two right angles and is not a rectangle.
3. 10, one for each pair of points.
:::

::: answer chk:prf-ruler
1. $PQ = |-3 - 5| = 8$, and the midpoint has the number $\frac{-3 + 5}{2} = 1$.
2. $A$, because $BA + AC = 4 + 3 = 7 = BC$.
3. Yes: $A$ is the start of the ray $AB$. Yes: $B$ is the start of the ray $BA$.
4. Yes. $P$ is on the side of $Q$ and $R$ is not, so $P$ and $R$ are on different sides, and the segment $PR$ meets $\ell$ by Axiom 3 (b).
:::

::: answer chk:prf-angles
1. No. The arms of an angle are not on one line, and here $A$, $O$ and $B$ are collinear.
2. $180^\circ - 47^\circ = 133^\circ$.
3. By Axiom 4 (c), $2\angle DOB + \angle DOB = 81^\circ$, so $\angle DOB = 27^\circ$.
4. Two pairs.
:::

::: answer chk:prf-first-theorems
1. $\angle 1 + 3\angle 1 = 180^\circ$, so $\angle 1 = 45^\circ$ and $\angle 2 = 135^\circ$. By @thm:prf-vertical-angles, $\angle 3 = \angle 1 = 45^\circ$ and $\angle AOD = \angle 2 = 135^\circ$.
2. Given: different lines $\ell$ and $m$. To prove: they do not have two different points in common.

| Statement | Reason |
| --- | --- |
| 1. Assume $P \ne Q$ are on $\ell$ and on $m$ | assumption, for a contradiction |
| 2. $\ell$ and $m$ both contain $P$ and $Q$ | 1 |
| 3. $\ell = m$ | 2 and Axiom 1 (a) |
| 4. This contradicts the data, so the assumption is false | 3, and $\ell \ne m$ is given |

3. The two neighbours of the right angle form linear pairs with it, so each is $180^\circ - 90^\circ = 90^\circ$. The fourth angle is the vertically opposite angle to the right angle, so it is $90^\circ$ by @thm:prf-vertical-angles.
:::

::: answer chk:prf-converse
1. Hypothesis: a point is on the perpendicular to $\ell$ at $P$. Conclusion: the point is equally far from $A$ and $B$.
2. "If two lines meet, then they are perpendicular." It is false: two lines can meet at an angle of $30^\circ$.
3. "If $n$ is not even, then $n^2$ is not even", that is, if $n$ is odd, then $n^2$ is odd.
:::

## Exercises

::: solution exr:prf-name-reason
(a) A theorem, @thm:prf-lines-meet-once. (b) An axiom, Axiom 1 (a). (c) A definition, @def:prf-between. (d) An axiom, Axiom 4 (d). (e) A theorem, @prop:prf-midpoint.
:::

::: solution exr:prf-six-points-lines
Each pair of points gives exactly one line, by Axiom 1 (a). No two pairs give the same line, since otherwise three of the points would be collinear, as in @ex:prf-four-points. There are $\frac{6 \cdot 5}{2} = 15$ pairs, so 15 lines. If three of the points are collinear, their 3 pairs give one line instead of three, so there are $15 - 3 + 1 = 13$ lines.
:::

::: solution exr:prf-ruler-numbers
(a) $PQ = |-4 - 3| = 7$, $QR = |3 - 1| = 2$ and $PR = |-4 - 1| = 5$.

(b) $R$, because its number 1 is between $-4$ and $3$. Check: $PR + RQ = 5 + 2 = 7 = PQ$.

(c) $\frac{-4 + 3}{2} = -\frac{1}{2}$.
:::

::: solution exr:prf-three-lines
$B$ is in the interior of $\angle AOC$, so $\angle AOC = 40^\circ + 75^\circ = 115^\circ$ by Axiom 4 (c). The rays $OA$ and $OD$ are opposite, so $\angle AOC$ and $\angle COD$ form a linear pair, and $\angle COD = 180^\circ - 115^\circ = 65^\circ$. Next, $\angle DOE = \angle AOB = 40^\circ$, $\angle EOF = \angle BOC = 75^\circ$ and $\angle FOA = \angle COD = 65^\circ$, each time by @thm:prf-vertical-angles, since $OD$, $OE$ and $OF$ are opposite to $OA$, $OB$ and $OC$. Check: the six angles add up to $360^\circ$.
:::

::: solution exr:prf-linear-pair-x
$(4x - 12) + (x + 7) = 180$, so $5x - 5 = 180$ and $x = 37$. The angles are $136^\circ$ and $44^\circ$.
:::

::: solution exr:prf-converses
All four statements are true, and all four converses are false.

(a) "If a triangle is isosceles, then it is equilateral." A triangle with the sides 5, 5 and 3 is isosceles and not equilateral.

(b) "If two angles are equal, then they are right angles." Two angles of $40^\circ$.

(c) "If a number is divisible by 3, then it is divisible by 6." The number 9.

(d) "If $M$ is between $A$ and $B$, then $M$ is the midpoint of $AB$." On a ruler with $A$ at 0 and $B$ at 4, the point $M$ at 1.
:::

::: solution exr:prf-definitions
(a) "Figure" is too wide. Two perpendicular lines make four right angles, and they are not a rectangle. Better: a rectangle is a quadrilateral with four right angles.

(b) Lines go on without end, so "in the figure" depends on the drawing. Better: two lines are parallel if they have no point in common (in the plane).

(c) Too wide. Each point on the perpendicular to $AB$ through its midpoint has $AM = MB$. Better: the midpoint of $AB$ is the point $M$ between $A$ and $B$ with $AM = MB$.
:::

::: solution exr:prf-vertical-x
Vertically opposite angles are equal, so $5x - 20 = 3x + 30$ and $x = 25$. These two angles are $105^\circ$. The other two form linear pairs with them, so they are $75^\circ$ each.
:::

::: solution exr:prf-midpoint-formula
By @prop:prf-between-numbers, a point with the number $m$ is between $A$ and $B$ exactly when $a < m < b$. For such $m$, $AM = m - a$ and $MB = b - m$. So $AM = MB$ means $m - a = b - m$, that is $m = \frac{a + b}{2}$. This number lies between $a$ and $b$, so it is the number of the midpoint.
:::

::: solution exr:prf-collinear-test
(a) Assume, for a contradiction, that the points are collinear. By @cor:prf-one-between one of them is between the other two, so one distance is the sum of the other two. But $3 + 5 = 8 \ne 7$, $3 + 7 = 10 \ne 5$ and $5 + 7 = 12 \ne 3$. So the points are not collinear.

(b) $PQ + QR = 2 + 6 = 8 = PR$, so $Q$ is between $P$ and $R$.
:::

::: solution exr:prf-right-angle-four
| Statement | Reason |
| --- | --- |
| 1. $\angle AOC = 90^\circ$ | Given |
| 2. $OA$, $OB$ are opposite rays; $OC$, $OD$ are opposite rays | Given, @def:prf-segment-ray |
| 3. $\angle AOC + \angle COB = 180^\circ$ | 2, Axiom 4 (d) |
| 4. $\angle COB = 90^\circ$ | 1 and 3 |
| 5. $\angle BOD = \angle AOC = 90^\circ$ | 2, @thm:prf-vertical-angles, and 1 |
| 6. $\angle DOA = \angle COB = 90^\circ$ | 2, @thm:prf-vertical-angles, and 4 |
:::

::: solution exr:prf-bisectors-perpendicular
$P$ is in the interior of $\angle AOC$, so $\angle AOC = \angle AOP + \angle POC = 2\angle POC$ by Axiom 4 (c). In the same way, $\angle COB = 2\angle COQ$. The angles $\angle AOC$ and $\angle COB$ form a linear pair, so $2\angle POC + 2\angle COQ = 180^\circ$ and $\angle POC + \angle COQ = 90^\circ$. Since $C$ is in the interior of $\angle POQ$, Axiom 4 (c) gives $\angle POQ = \angle POC + \angle COQ = 90^\circ$.
:::

::: solution exr:prf-find-error
Step 1 is faulty. It states the conclusion of the theorem, and its reason is wrong too: that $N$ is a midpoint gives $AN = \frac{1}{2}AM$, not $\frac{1}{4}AB$. This is circular reasoning, as in @pit:prf-circular. Remove step 1, and steps 2 to 4 are a correct proof.
:::

::: solution exr:prf-pattern-fails
No. $2^{11} - 1 = 2047 = 23 \cdot 89$, which is not a prime, although 11 is a prime. Four cases do not prove a statement about all primes.
:::

::: solution exr:prf-sides-same-opposite
There are only two sides. $C$ is not on the side of $B$, and $A$ is on the side of $B$, so $A$ and $C$ are on different sides. By Axiom 3 (b), the segment $AC$ meets $\ell$.
:::

::: hint exr:prf-regions-formula
Draw the lines one at a time. A new line that crosses $k$ lines already drawn is cut into $k + 1$ pieces. What does each piece do to the regions?
:::

::: solution exr:prf-regions-formula
Start with the circle and no lines: 1 region. Draw the lines one at a time. A new line that crosses $k$ of the lines already drawn, at $k$ different points, is cut into $k + 1$ pieces, and each piece cuts one region into two. So the line adds $k + 1$ regions: 1 for the line and 1 for each crossing. In the end each line has added 1, and each crossing point has added 1. A crossing point inside the circle comes from two lines with four different end points. Any 4 of the $n$ points give exactly one crossing: the crossing of the two diagonals of the quadrilateral that they make. So there are $\binom{n}{4}$ crossings, and the number of regions is $1 + \binom{n}{2} + \binom{n}{4}$. For $n = 1, \dots, 6$ this gives $1$, $1 + 1 = 2$, $1 + 3 = 4$, $1 + 6 + 1 = 8$, $1 + 10 + 5 = 16$ and $1 + 15 + 15 = 31$. For $n = 7$ it gives $1 + 21 + 35 = 57$.
:::

::: hint exr:prf-segment-in-ray
Put a ruler on the line with $A$ at 0 and $B$ at $b > 0$, and find the numbers of the points of each ray.
:::

::: solution exr:prf-segment-in-ray
Put a ruler on the line $AB$ with $A$ at 0 and $B$ at $b > 0$ (Axiom 2 (c)). By @prop:prf-between-numbers, the segment $AB$ is the set of points with numbers in $[0, b]$. A point $C$ has $B$ between $A$ and $C$ exactly when $c > b$, so the ray $AB$ is the set of numbers $\ge 0$. A point $C$ has $A$ between $B$ and $C$ exactly when $c < 0$, so the ray $BA$ is the set of numbers $\le b$. The points on both rays have numbers $\ge 0$ and $\le b$: they are the points of the segment $AB$.
:::

::: hint exr:prf-four-point-model
In (b), list the lines through the point. A line through the point misses the given line when its second point is not on the given line.
:::

::: solution exr:prf-four-point-model
(a) Each pair of points is a line, so through two different points there is exactly one line. Each line has 2 points. No line has 3 points, so $A$, $B$ and $C$ are not on one line.

(b) Take a point, say $A$, and a line not through it, say $\{B, C\}$. The lines through $A$ are $\{A, B\}$, $\{A, C\}$ and $\{A, D\}$. The first two meet $\{B, C\}$, and $\{A, D\}$ does not. So exactly one line through $A$ misses the given line. The same holds for every choice: the given line has 2 of the 3 other points, and the third gives the only line that misses it. This small world even has the property of the parallel axiom of Chapter 3, although it has only 4 points. Axiom 2 rules it out.
:::

::: hint exr:prf-bisector-unique
For existence, use Axiom 4 (b) with the number $\frac{1}{2}\angle AOB$. For uniqueness, show that any bisector makes the angle $\frac{1}{2}\angle AOB$ with $OA$.
:::

::: solution exr:prf-bisector-unique
There is a bisector. By Axiom 4 (b), there is a ray $OD$ with $D$ on the side of $OA$ that contains $B$ and $\angle AOD = \frac{1}{2}\angle AOB$. Since $\angle AOD < \angle AOB$, the point $D$ is in the interior of $\angle AOB$, by the fact given. By Axiom 4 (c), $\angle DOB = \angle AOB - \angle AOD = \frac{1}{2}\angle AOB = \angle AOD$.

There is only one. Let $OE$ be a bisector. Then $E$ is in the interior, so $\angle AOE + \angle EOB = \angle AOB$ by Axiom 4 (c), and the two parts are equal, so $\angle AOE = \frac{1}{2}\angle AOB$. Also $E$ is on the side of $OA$ that contains $B$. By the uniqueness in Axiom 4 (b), the rays $OE$ and $OD$ are the same.
:::

::: hint exr:prf-pasch
Where are $A$ and $B$ with respect to $\ell$? Then look at the side of $\ell$ that contains $C$.
:::

::: solution exr:prf-pasch
The line $\ell$ meets the segment $AB$ at a point that is not $A$ or $B$. If $A$ and $B$ were on the same side of $\ell$, then $AB$ would not meet $\ell$, by Axiom 3 (a). So $A$ and $B$ are on different sides. The point $C$ is not on $\ell$, so it is on one of the two sides. If $C$ is on the side of $A$, then $C$ and $B$ are on different sides, and the segment $BC$ meets $\ell$ by Axiom 3 (b). If $C$ is on the side of $B$, then $A$ and $C$ are on different sides, and the segment $AC$ meets $\ell$.
:::
