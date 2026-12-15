---
title: Triangles by their angles
---

In Section 2 you sorted triangles by their sides. Now you sort them by their angles. Use your right angle tester from Chapter 1, or a protractor.

## Three kinds of triangle

Look at the largest angle of a triangle. It decides the kind of the triangle.

- A **right triangle** has one [[right-angle|right angle]].
- An **acute triangle** has three [[acute-angle|acute angles]].
- An **obtuse triangle** has one [[obtuse-angle|obtuse angle]].

@fig:shp-by-angles shows one triangle of each kind. The small square marks the right angle. The arcs mark the acute angles in (b) and the obtuse angle in (c).

::: figure fig:shp-by-angles {fig=s7-shp-by-angles width=0.75}
Triangles sorted by their angles: a right triangle, an acute triangle and an obtuse triangle.
:::

In a right triangle, the two sides that make the right angle are [[perpendicular]]. The corner of a page cut along a straight line from one edge to the other gives a right triangle. So does a set square.

## Only one large angle

The meanings above say "one right angle" and "one obtuse angle". Could a triangle have two right angles, or a right angle and an obtuse angle? Try it. Draw a side AB. At A and at B, draw the other two sides so that they make right angles with AB. @fig:shp-two-right (a) shows what happens.

::: figure fig:shp-two-right {fig=s7-shp-two-right width=0.65}
(a) With right angles at A and at B, the two sides go up side by side and never meet. (b) With obtuse angles at A and at B, they lean away from each other.
:::

The two sides are both perpendicular to AB, so they are [[parallel]], and they never meet. There is no third corner, so there is no triangle. In (b) the sides lean apart, and they meet even less.

::: proposition prop:shp-one-large (At most one large angle)
A triangle has at most one angle that is a right angle or an obtuse angle. Its other two angles are acute.
:::

::: proof (Why it works)
A right angle is $90^\circ$, and an obtuse angle is more than $90^\circ$. Say that a triangle had two angles of $90^\circ$ or more. Together these two angles would make $90 + 90 = 180$ degrees or more. But all three angles of a triangle make exactly $180^\circ$ (@prop:prot-triangle-sum). Then nothing would be left for the third angle, and a triangle has three angles. So at most one angle is $90^\circ$ or more, and the other two are less than $90^\circ$: they are acute.
:::

So every triangle has at least two acute angles. To sort a triangle by its angles, you only need to look at its largest angle. If it is acute, all three angles are acute.

::: example ex:shp-third-angle (Find the kind from two angles)
A triangle has angles of $50^\circ$ and $60^\circ$. The third angle is $180 - 50 - 60 = 70$ degrees. The largest angle is $70^\circ$, so the triangle is acute. A triangle with angles of $35^\circ$ and $55^\circ$ has a third angle of $180 - 35 - 55 = 90$ degrees, so it is a right triangle. A triangle with angles of $20^\circ$ and $40^\circ$ has a third angle of $120^\circ$, so it is obtuse.
:::

## Sort two ways at once

Every triangle has a kind by its sides and a kind by its angles. We can put the two together in a table with three rows and three columns, as in @fig:shp-sort-table.

::: figure fig:shp-sort-table {fig=s7-shp-sort-table width=0.7}
Triangles sorted by sides (the rows) and by angles (the columns). Two boxes stay empty.
:::

Seven of the nine boxes hold a triangle. The two boxes with a cross stay empty. Each angle of an equilateral triangle is $60^\circ$ (@prop:shp-equi-angles), so an equilateral triangle is always acute. It is never a right triangle and never an obtuse triangle.

::: example ex:shp-set-squares (Two set squares)
A box of school tools often has two set squares. Both are right triangles. In the first one, the two sides at the right angle are equal. So it is an isosceles right triangle. Its two base angles are equal by @prop:shp-iso-base, and they add up to $90^\circ$, so each is $45^\circ$. The second set square has angles of $30^\circ$, $60^\circ$ and $90^\circ$. Its three angles are different. If two of its sides were equal, two of its angles would be equal by @prop:shp-iso-base. So no two sides are equal, and it is a scalene right triangle.
:::

::: check chk:shp-angles
1. A triangle has angles of $45^\circ$ and $45^\circ$. Find the third angle. Sort the triangle by its angles and by its sides.
2. Can a triangle have angles of $100^\circ$ and $85^\circ$? Say why.
3. Can an isosceles triangle be obtuse? Draw one or say why not.
:::
