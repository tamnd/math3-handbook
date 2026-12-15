---
title: Distance and other uses
---

The theorem of Pythagoras turns questions about lengths into arithmetic. This section uses it for the distance between two points with coordinates, for the diagonal of a box and for a few practical lengths.

## The distance between two points

In S10, Chapter 11, you put points in a plane with two perpendicular axes, and each point $P$ got the coordinates $(x, y)$. On a horizontal line the distance between two points is the difference of their $x$-coordinates, taken as positive, and on a vertical line the difference of their $y$-coordinates. Chapter 12 builds the axes from our axioms. Here we take these facts from the earlier volumes. @fig:pyt-distance shows how the theorem of Pythagoras turns them into a formula.

::: corollary cor:pyt-distance (The distance between two points)
The distance between the points $P = (x_1, y_1)$ and $Q = (x_2, y_2)$ is
$$ PQ = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2} . $$ {#eq:pyt-distance}
:::

::: figure fig:pyt-distance {fig=s16-pyt-distance width=0.6}
The points $P$ and $Q$ and the point $R = (x_2, y_1)$. The segment $PR$ is horizontal, the segment $RQ$ is vertical, and $PQ$ is the hypotenuse of the right triangle $PRQ$.
:::

::: proof
Let $R = (x_2, y_1)$, as in @fig:pyt-distance. The point $R$ is on the horizontal line through $P$ and on the vertical line through $Q$, so $PR = |x_2 - x_1|$ and $RQ = |y_2 - y_1|$. If both are positive, the triangle $PRQ$ has a right angle at $R$, because the horizontal and the vertical lines are perpendicular. By the theorem of Pythagoras,
$$ PQ^2 = PR^2 + RQ^2 = (x_2 - x_1)^2 + (y_2 - y_1)^2 , $$
and $PQ$ is the positive square root. If $x_1 = x_2$, the points lie on one vertical line, $PQ = |y_2 - y_1|$, and the formula gives the same number, since $\sqrt{t^2} = |t|$. The case $y_1 = y_2$ is the same.
:::

::: example ex:pyt-distance-points (A right triangle on a grid)
Take $K = (1, 1)$, $L = (4, 5)$ and $M = (8, 2)$. By @eq:pyt-distance,
$$ KL = \sqrt{3^2 + 4^2} = 5, \quad LM = \sqrt{4^2 + 3^2} = 5, \quad KM = \sqrt{7^2 + 1^2} = \sqrt{50} . $$
Since $5^2 + 5^2 = 50$, the triangle $KLM$ has a right angle at $L$ (@thm:pyt-converse), and it is isosceles. So its angles are $45^\circ$, $45^\circ$ and $90^\circ$. We found the right angle from the coordinates, without a protractor.
:::

A circle with the centre $(x_0, y_0)$ and the radius $r$ is the set of points at the distance $r$ from the centre. By @eq:pyt-distance, these are the points $(x, y)$ with $(x - x_0)^2 + (y - y_0)^2 = r^2$. Chapter 12 uses this equation for proofs with coordinates.

## The diagonal of a box

A box has the edges $a$, $b$ and $c$, with right angles at each corner. Its space diagonal goes from one corner through the inside of the box to the opposite corner (@fig:pyt-box).

::: figure fig:pyt-box {fig=s16-pyt-box width=0.5}
A box with the edges $a$, $b$ and $c$. The diagonal $PR$ of the floor has $PR^2 = a^2 + b^2$, and the space diagonal $PS$ has $PS^2 = PR^2 + c^2$.
:::

::: proposition prop:pyt-box (The diagonal of a box)
A box with the edges $a$, $b$ and $c$ has the space diagonal $d = \sqrt{a^2 + b^2 + c^2}$.
:::

::: proof
Let $PR$ be the diagonal of the floor, a rectangle with the sides $a$ and $b$. The theorem of Pythagoras in the floor gives $PR^2 = a^2 + b^2$. The vertical edge $RS$ is perpendicular to the floor, so it is perpendicular to the line $PR$, which lies in the floor. In the right triangle $PRS$, $PS^2 = PR^2 + RS^2 = a^2 + b^2 + c^2$.
:::

The proof uses a fact of space: an edge perpendicular to the floor is perpendicular to each line in the floor through its foot. Our axioms describe a plane only, so here we take this fact about boxes from S7, Chapter 10. In S23, vectors in space give the same formula as $\sqrt{x^2 + y^2 + z^2}$ for the length of the vector $(x, y, z)$.

::: example ex:pyt-box-rod (A rod in a box)
Can a rod 1.3 m long lie inside a box 1.2 m by 0.4 m by 0.3 m? The space diagonal has $d^2 = 1.44 + 0.16 + 0.09 = 1.69$, so $d = 1.3$ m. The rod fits exactly along the space diagonal, but along no edge and along no diagonal of a face: the longest face diagonal is $\sqrt{1.44 + 0.16} \approx 1.26$ m.
:::

## Some lengths in practice

::: example ex:pyt-door (A table top through a door)
A round table top has the diameter 2.6 m. Can it pass through a door 1 m wide and 2.4 m high, if we tilt it? The diagonal of the door has the length $\sqrt{1^2 + 2.4^2} = \sqrt{6.76} = 2.6$ m. So a thin table top fits along the diagonal, with no space to spare. The numbers are the triple $(5, 12, 13)$ divided by 5.
:::

::: example ex:pyt-horizon (How far you see)
You stand on a tower at the height $h$ above the sea, and you look at the horizon point $T$. Let $O$ be the centre of the Earth and $R \approx 6370$ km its radius. The line of sight $ET$ from your eye $E$ touches the Earth at $T$, and Chapter 8 proves that it is perpendicular to the radius $OT$. In the right triangle $OTE$,
$$ ET^2 = (R + h)^2 - R^2 = 2Rh + h^2 . $$
For $h = 0.05$ km, a tower 50 m high, $ET^2 = 637 + 0.0025$, so $ET \approx 25$ km. Since $h^2$ is tiny next to $2Rh$, the distance is nearly $\sqrt{2Rh}$, and it grows like the square root of the height. Four times as high, you see twice as far.
:::

::: check chk:pyt-distance
1. Find the distance between $(-2, 3)$ and $(4, -5)$.
2. Is the triangle with the vertices $(0, 0)$, $(5, 0)$ and $(1, 2)$ right? Where?
3. Find the space diagonal of a cube with the edge 1 m.
:::
