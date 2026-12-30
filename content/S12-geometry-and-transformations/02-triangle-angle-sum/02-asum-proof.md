---
title: The proof
---

In this section we prove the angle sum for every triangle, with a reason for each step. Then we draw five short results from it.

## The angle sum of a triangle

A triangle $ABC$ has three angles: $\angle CAB$ at $A$, $\angle ABC$ at $B$ and $\angle BCA$ at $C$. When no other angle at a vertex is in the figure, we write $\angle A$, $\angle B$ and $\angle C$ for them.

::: definition def:asum-angle-sum (Angle sum of a triangle)
The **angle sum of a triangle** is the sum of the sizes of its three angles.
:::

::: theorem thm:asum-triangle-sum (The angle sum of a triangle)
In every triangle $ABC$,
$$\angle A + \angle B + \angle C = 180^\circ.$$
:::

::: proof
Let the angles of the triangle be $a$ at $A$, $b$ at $B$ and $c$ at $C$, as in @fig:asum-proof. The point $C$ is not on the line $AB$. So by @thm:apl-one-parallel there is exactly one line $l$ through $C$ that is parallel to $AB$. Choose a point $D$ of $l$ on the side of $C$ toward $A$, and a point $E$ of $l$ on the side of $C$ toward $B$.

The line $AC$ is a transversal of the parallel lines $l$ and $AB$. The angles $\angle DCA$ and $\angle CAB$ lie between the parallel lines, on different sides of $AC$. So they are alternate angles, and $\angle DCA = a$ by @thm:apl-alternate.

In the same way, $BC$ is a transversal of $l$ and $AB$, and the angles $\angle ECB$ and $\angle CBA$ are alternate. So $\angle ECB = b$.

At $C$, the three angles $\angle DCA$, $\angle ACB$ and $\angle BCE$ lie side by side on the line $l$, and together they fill the straight angle $\angle DCE$. So by @prop:prot-on-a-line,
$$a + c + b = 180^\circ.$$
We used no sizes of this triangle, so the proof holds for every triangle.
:::

::: figure fig:asum-proof {fig=s12-asum-proof width=0.65}
The line $l$ through $C$ is parallel to $AB$. The angle $a$ at $A$ is alternate to the angle $a$ at $C$, and the angle $b$ at $B$ is alternate to the angle $b$ at $C$. At $C$ the angles $a$, $c$ and $b$ fill a straight angle.
:::

The line $l$ is not part of the triangle. We drew it to make the proof work. It is an auxiliary line, as the line $k$ in @ex:apl-zigzag. Many proofs in geometry start with a good auxiliary line.

Look at what the proof used: the parallel through a point, the equal alternate angles, and the angles on a straight line. The first two are proved in Chapter 1, and the third in S7. The proof that alternate angles are equal needs the basic fact of parallel lines. So the angle sum depends on the basic fact. This is why it fails on a ball, where no lines are parallel.

## Five results from the angle sum

A result that follows from a theorem in a few lines is a corollary.

::: corollary cor:asum-third-angle (The third angle)
If two angles of a triangle are $x$ and $y$, the third angle is $180^\circ - x - y$. So if two angles of one triangle are equal to two angles of a second triangle, the third angles are equal too.
:::

::: proof
The three angles add up to $180^\circ$, so the third angle is $180^\circ - x - y$. In both triangles this number is the same.
:::

Chapter 6 uses the second sentence for triangles of the same shape.

::: corollary cor:asum-right-triangle (The angles of a right triangle)
In a right triangle, the two angles that are not right angles are acute, and they are complementary.
:::

::: proof
The two other angles add up to $180^\circ - 90^\circ = 90^\circ$. So they are [[complementary-angles|complementary]], and each of them is less than $90^\circ$.
:::

::: corollary cor:asum-one-large (At most one large angle)
A triangle has at most one angle that is a right angle or an obtuse angle. Its other two angles are acute.
:::

::: proof
Suppose that two angles of a triangle are each $90^\circ$ or more. These two add up to $180^\circ$ or more. Then the third angle is $0^\circ$ or less, and a triangle has no such angle. So at most one angle is $90^\circ$ or more, and the other two are less than $90^\circ$.
:::

::: corollary cor:asum-sixty (Three equal angles)
If the three angles of a triangle are equal, each of them is $60^\circ$. In particular, each angle of an equilateral triangle is $60^\circ$.
:::

::: proof
Three equal angles $x$ add up to $3x = 180^\circ$, so $x = 60^\circ$. In S7, the fold of an isosceles triangle showed that its base angles are equal (@prop:shp-iso-base). An equilateral triangle is isosceles in two ways, so its three angles are equal.
:::

The fold in S7 is a picture, not a proof. Chapter 5 proves that the base angles of an isosceles triangle are equal with congruent triangles (@thm:cng-base-angles). After that, the second sentence of @cor:asum-sixty rests only on proofs.

::: corollary cor:asum-one-perpendicular (One perpendicular from a point)
Let $l$ be a line and $P$ a point that is not on $l$. Then only one line through $P$ is perpendicular to $l$.
:::

::: proof
Suppose that two different lines through $P$ are perpendicular to $l$, and meet $l$ at $A$ and $B$, as in @fig:asum-one-perp. Then $A$ and $B$ are different points, because the two lines meet only at $P$, and $P$ is not on $l$. So $PAB$ is a triangle with a right angle at $A$ and a right angle at $B$. This is not possible by @cor:asum-one-large. So there is only one perpendicular.
:::

::: figure fig:asum-one-perp {fig=s12-asum-one-perp width=0.5}
If two lines through $P$ were perpendicular to $l$, the triangle $PAB$ would have two right angles. The picture shows a case that cannot happen.
:::

Chapter 1 proved the same fact in @prop:apl-one-perpendicular-through, with parallel lines. The new proof is shorter, but it is not more basic: the angle sum also rests on the basic fact of parallel lines.

## Angles from equations

::: example ex:asum-equations (Unknown angles in a triangle)
Find the angles of each triangle.

(a) The angles are $x$, $2x$ and $3x$. By @thm:asum-triangle-sum, $x + 2x + 3x = 180$, so $6x = 180$ and $x = 30$. The angles are $30^\circ$, $60^\circ$ and $90^\circ$. This is the shape of one of the set squares in a school box.

(b) The angles are $(x + 10)^\circ$, $(2x - 5)^\circ$ and $(x + 15)^\circ$. Then $(x + 10) + (2x - 5) + (x + 15) = 180$, so $4x + 20 = 180$, $4x = 160$ and $x = 40$. The angles are $50^\circ$, $75^\circ$ and $55^\circ$. Check: $50 + 75 + 55 = 180$.

(c) An isosceles triangle has the angle $40^\circ$ between its equal sides. Its two base angles are equal, say $y$. Then $40 + 2y = 180$, so $2y = 140$ and $y = 70$. The base angles are $70^\circ$.
:::

::: pitfall pit:asum-big-triangle (A larger triangle has larger angles)
Kim says: "My triangle has sides twice as long as Ben's triangle, so its angles add up to $360^\circ$." The proof of @thm:asum-triangle-sum used no lengths. A large triangle and a small triangle both have the angle sum $180^\circ$. When the sides of a triangle double, its angles stay the same.
:::

::: check chk:asum-proof
1. Two angles of a triangle are $38^\circ$ and $97^\circ$. Find the third angle.
2. Can a triangle have the angles $91^\circ$, $90^\circ$ and $-1^\circ$? Which corollary tells you at once?
3. One acute angle of a right triangle is $27^\circ$. Find the other.
4. The angles of a triangle are $(3x)^\circ$, $(x + 20)^\circ$ and $(2x - 20)^\circ$. Find $x$ and the three angles.
5. In the proof of @thm:asum-triangle-sum, which angles are alternate for the transversal $BC$?
:::
