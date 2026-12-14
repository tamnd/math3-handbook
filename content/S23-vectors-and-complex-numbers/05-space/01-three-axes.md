---
title: Three axes
---

Look at a corner of a room, where two walls meet the floor. Three edges leave the corner: two along the floor and one up. Each point of the room is reached from the corner by three moves along these edges: some metres along the first, some along the second, and some up. So three numbers fix a point in space, as two numbers fix a point in the plane.

## Points and boxes

Choose a point $O$, the origin, and three lines through $O$ that are perpendicular in pairs. These are the $x$-axis, the $y$-axis and the $z$-axis. On each axis we mark a unit of length and a positive direction. Let $\mathbf{e}_1$, $\mathbf{e}_2$ and $\mathbf{e}_3$ be the vectors of length 1 along the positive directions of the three axes. Many books write $\mathbf{i}$, $\mathbf{j}$ and $\mathbf{k}$ for them; we keep the letter $i$ for the complex numbers of Chapter 6.

The three axes can be arranged in two ways, which are mirror images of each other (@fig:space-axes).

::: definition def:right-handed-system (Right-handed system)
The axes form a **right-handed system** when the following holds. Seen from the tip of $\mathbf{e}_3$, the quarter turn that takes $\mathbf{e}_1$ to $\mathbf{e}_2$ is counterclockwise.
:::

::: lean def:right-handed-system
:::

There is a rule for the hand. Curl the fingers of your right hand from $\mathbf{e}_1$ toward $\mathbf{e}_2$. In a right-handed system, your thumb then points along $\mathbf{e}_3$. In this book we always use a right-handed system, with the $z$-axis up and the $x$-axis toward the reader, as in @fig:space-axes (a).

::: figure fig:space-axes {fig=s23-space-axes width=0.75}
(a) A right-handed system: seen from above, the turn from $\mathbf{e}_1$ to $\mathbf{e}_2$ is counterclockwise. (b) A left-handed system: the names $x$ and $y$ are exchanged, and the turn is clockwise.
:::

A point $P$ has the coordinates $(x, y, z)$ when we reach it from $O$ by $x$ units along $\mathbf{e}_1$, then $y$ units along $\mathbf{e}_2$, then $z$ units along $\mathbf{e}_3$. So its position vector is
$$ \mathbf{p} = \overrightarrow{OP} = x\mathbf{e}_1 + y\mathbf{e}_2 + z\mathbf{e}_3 = \begin{bmatrix} x \\ y \\ z \end{bmatrix}. $$ {#eq:space-components}
The three numbers are the [[component|components]] of $\mathbf{p}$. In the text we write $(x, y, z)$, as in the plane.

::: example ex:space-point-box
To reach $P = (3, 4, 2)$, go 3 units along the $x$-axis, then 4 units parallel to the $y$-axis, then 2 units up (@fig:space-box). The three moves are $3\mathbf{e}_1$, $4\mathbf{e}_2$ and $2\mathbf{e}_3$, and their sum is $\mathbf{p}$. The [box]{.idx sub="through a point"} with the opposite corners $O$ and $P$ and with edges along the axes has the edges 3, 4 and 2. A drawing of this box shows where $P$ is, which a single dot on a flat page cannot do.
:::

::: figure fig:space-box {fig=s23-space-box width=0.95}
The point $P = (3, 4, 2)$, reached in three steps. (a) 3 units along the $x$-axis. (b) Then 4 units parallel to the $y$-axis. (c) Then 2 units up; the box with the opposite corners $O$ and $P$ shows all three numbers.
:::

The points with $z = 0$ form the floor of @fig:space-box, the $xy$-plane. In the same way, the points with $x = 0$ form the $yz$-plane, and the points with $y = 0$ form the $xz$-plane. A point with a negative coordinate lies on the other side of one of these planes.

Sums and multiples work component by component, as in the plane: $(1, 2, 3) + (4, 0, -1) = (5, 2, 2)$ and $3(1, 2, 3) = (3, 6, 9)$. The proofs of Chapter 2 carry over with a third line. The vector from $A$ to $B$ is again $\overrightarrow{AB} = \mathbf{b} - \mathbf{a}$.

## Length in space

::: theorem thm:space-length (Length in space)
The vector $\mathbf{v} = (x, y, z)$ has the length
$$ \lVert \mathbf{v} \rVert = \sqrt{x^2 + y^2 + z^2}. $$ {#eq:space-length}
So the distance between the points $A = (a_1, a_2, a_3)$ and $B = (b_1, b_2, b_3)$ is $\sqrt{(b_1 - a_1)^2 + (b_2 - a_2)^2 + (b_3 - a_3)^2}$.
:::

::: proof
The plan: we use Pythagoras' theorem twice, once on the floor and once in a wall that stands up (@fig:space-diagonal).

Let $P = (x, y, z)$, so that $\overrightarrow{OP} = \mathbf{v}$, and let $Q = (x, y, 0)$ be the point below or above $P$ on the floor. In the $xy$-plane, the length formula of Chapter 2 gives $OQ^2 = x^2 + y^2$. The segment $QP$ is parallel to the $z$-axis and has the length $|z|$. It is perpendicular to the floor, so it is perpendicular to $OQ$, and the triangle $OQP$ has a right angle at $Q$. By Pythagoras, $OP^2 = OQ^2 + QP^2 = x^2 + y^2 + z^2$. For the distance, apply this to $\overrightarrow{AB} = \mathbf{b} - \mathbf{a}$.
:::

::: lean thm:space-length
:::

The box above shows the theorem as the proof assistant Lean states it, in the library of this book. You do not need it to read on.

::: figure fig:space-diagonal {fig=s23-space-diagonal width=0.85}
Pythagoras twice for $P = (3, 4, 2)$. (a) On the floor, $OQ = \sqrt{3^2 + 4^2} = 5$. (b) The triangle $OQP$ stands up, with a right angle at $Q$, so $OP = \sqrt{5^2 + 2^2} = \sqrt{29}$.
:::

::: example ex:space-string
Put the origin at a corner of the room of @fig:space-opening, with the $x$-axis 3 m along the depth, the $y$-axis 6 m along the width, and the $z$-axis 2 m up. The string goes from $P = (3, 0, 0)$ to $Q = (0, 6, 2)$. Then $\overrightarrow{PQ} = (-3, 6, 2)$, and by @thm:space-length the string is $\sqrt{9 + 36 + 4} = \sqrt{49} = 7$ m long.
:::

::: pitfall pit:space-left-handed (Do not exchange two axes)
If you draw the $x$-axis and the $y$-axis in exchanged places, you get a left-handed system, as in @fig:space-axes (b). Lengths and dot products come out the same in both systems. But the [[cross-product>]] of A1 Linear Algebra follows the rule of the right hand only in a right-handed system. Check your drawing with the right hand before you compute.
:::

::: check chk:three-axes
1. Describe the box with the opposite corners $O$ and $(2, 5, 1)$. Which corner of it lies on the $y$-axis?
2. Find the length of $(2, -3, 6)$ and the distance between $(1, 0, 2)$ and $(3, 4, 6)$.
3. Is the system with the $x$-axis up, the $y$-axis toward the reader and the $z$-axis to the right right-handed?
:::
