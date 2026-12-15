---
title: Distances in a box
---

The rooms, boxes and cases around us are not flat. In this section the Pythagorean theorem goes from the plane into space, in two steps.

## The diagonal of a box

A [[cuboid|box]] has 8 corners. Two corners that are not on one face are opposite corners. A **space diagonal** of a box is the segment that joins two opposite corners. It goes through the inside of the box. A box has four space diagonals. In @exr:pyth-box of Chapter 9 you already found the length of one of them, for one box. Now we do it for every box. @fig:dist-box shows a box with the edges $a$, $b$ and $c$.

::: figure fig:dist-box {fig=s12-dist-box width=0.5}
A box with the edges $a$, $b$ and $c$. The diagonal $AE$ of the floor and the vertical edge $EG$ make a right angle at $E$. The space diagonal $AG$ is the hypotenuse of the triangle $AEG$.
:::

::: theorem thm:dist-space-diagonal (The space diagonal of a box)
A box with the edges $a$, $b$ and $c$ has the space diagonal
$$
d = \sqrt{a^2 + b^2 + c^2} .
$$
:::

::: proof
The box has the floor $a$ by $b$ and the height $c$. Step 1: the floor is a rectangle, and $AE$ is its diagonal. The diagonal cuts the floor into two right triangles with the legs $a$ and $b$, so $AE^2 = a^2 + b^2$ by @thm:pyth-theorem.

Step 2: the edge $EG$ is vertical, so it is perpendicular to every line on the floor through $E$, also to $AE$. So the triangle $AEG$ has a right angle at $E$, with the legs $AE$ and $EG = c$. By @thm:pyth-theorem again,
$$
AG^2 = AE^2 + c^2 = a^2 + b^2 + c^2 .
$$
So $AG = \sqrt{a^2 + b^2 + c^2}$. The other three space diagonals have the same length by the same steps.
:::

::: example ex:dist-pencil (The longest pencil)
A pencil case is 8 cm long, 4 cm wide and 1 cm high. How long can a thin pencil be, if it must fit in the case?

Solution. The longest segment in the box is a space diagonal. Its length is
$$
\sqrt{8^2 + 4^2 + 1^2} = \sqrt{64 + 16 + 1} = \sqrt{81} = 9 \text{ cm}.
$$
A thin pencil up to 9 cm long fits. The diagonal of the bottom is only $\sqrt{80} \approx 8.94$ cm, so the pencil must lean.
:::

::: example ex:dist-room (A rope in a room)
A room is 5 m long, 4 m wide and 2.5 m high. A rope goes straight from a corner of the floor to the opposite corner of the ceiling. How long is the rope?

Solution. The rope is a space diagonal, so its length is
$$
\sqrt{5^2 + 4^2 + 2.5^2} = \sqrt{25 + 16 + 6.25} = \sqrt{47.25} \approx 6.87 \text{ m}.
$$
:::

A cube with the side $s$ has the space diagonal $\sqrt{s^2 + s^2 + s^2} = \sqrt{3s^2} = s\sqrt{3}$. For example, a cube with the side 10 cm has the space diagonal $10\sqrt{3} \approx 17.3$ cm.

::: pitfall pit:dist-face-diagonal (A face diagonal is not a space diagonal)
A learner finds the diagonal of a box 8 cm by 4 cm by 1 cm as $\sqrt{8^2 + 4^2} \approx 8.94$ cm. This is the diagonal of one face. It uses two edges. The space diagonal uses all three edges, and it is longer.
:::

## Points with three coordinates

To give the place of a point in space, we use three axes through the origin $O$, each at a right angle to the other two. A point has three coordinates $(x, y, z)$: the first two give the place on the floor, and the third gives the height. @fig:dist-space shows the point $P(2, 3, 6)$ as the corner of a box with the edges 2, 3 and 6 along the axes.

::: figure fig:dist-space {fig=s12-dist-space width=0.4}
The axes $x$, $y$ and $z$ along three edges of a box. The corner $P$ has the coordinates $(2, 3, 6)$, and the space diagonal $OP$ has the length 7.
:::

The segment $OP$ is a space diagonal of this box, so @thm:dist-space-diagonal gives
$$
OP = \sqrt{2^2 + 3^2 + 6^2} = \sqrt{4 + 9 + 36} = \sqrt{49} = 7 .
$$
In the same way, the point $P(x, y, z)$ has the distance $\sqrt{x^2 + y^2 + z^2}$ from the origin. This is @prop:dist-origin with one more square. The distance between two points in space has three squares too: subtract the coordinates in pairs, square, add and take the root.

::: check chk:dist-space
1. Find the space diagonal of a box with the edges 2 cm, 6 cm and 9 cm.
2. Find the space diagonal of a cube with the side 4 cm. Give an exact answer.
3. Find the distance from the origin to the point $(2, -10, 11)$.
:::
