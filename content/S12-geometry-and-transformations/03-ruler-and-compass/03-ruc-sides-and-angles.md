---
title: Sides and angles
---

Three sides fix a triangle. But a plan often gives angles too. In this section you copy an angle, and then you build triangles from sides and angles.

## Copying an angle

You have an angle with the vertex $O$, and a ray that starts at a point $P$. You want an angle of the same size at $P$, with the ray as one arm. @fig:ruc-copy-angle shows the construction.

::: figure fig:ruc-copy-angle {fig=s12-ruc-copy-angle width=0.85}
(a) An arc about O cuts the arms of the given angle at A and B. (b) The same arc about P cuts the ray at A'. An arc about A' with the radius AB cuts the first arc at B'. The ray from P through B' makes the copy.
:::

::: example ex:ruc-copy-angle (Copy an angle)
Step 1. Draw an arc with the centre $O$ that cuts both arms of the given angle. Call the crossings $A$ and $B$.

Step 2. Keep the opening. Draw the same arc with the centre $P$, so that it cuts the ray. Call the crossing $A'$.

Step 3. Open the compasses to the length $AB$. Put the point on $A'$, and cut the arc of Step 2. Call the crossing $B'$.

Step 4. Draw the ray from $P$ through $B'$. The angle $A'PB'$ is the copy.
:::

Why does it work? Look at the two triangles $OAB$ and $PA'B'$. The sides $OA$, $OB$, $PA'$ and $PB'$ all have the radius of the first arc. The sides $AB$ and $A'B'$ have the length of Step 3. So the two triangles have the same three sides.

In @sec:ruc-three-sides you saw that three sides fix a triangle. Chapter 5 proves that two triangles with the same three sides also have the same angles (@thm:cng-sss). So the angle at $P$ is equal to the angle at $O$. Until then, check your copy with a protractor.

::: proposition prop:ruc-copy-angle (The copy has the same size)
In the construction of @ex:ruc-copy-angle, the angle $A'PB'$ is equal to the angle $AOB$.
:::

## Two sides and the angle between them

Suppose you know two sides of a triangle and the angle where they meet. For example, $AB = 5$ cm, $AC = 4$ cm, and the angle at $A$ is $50^\circ$. The angle at $A$ lies between the two given sides. @fig:ruc-sas-asa (a) shows the triangle.

::: figure fig:ruc-sas-asa {fig=s12-ruc-sas-asa width=0.95}
(a) Two sides of 5 cm and 4 cm with the angle of 50 degrees between them. (b) A side of 6 cm with the angles of 40 and 70 degrees at its ends. In each case there is one triangle.
:::

::: example ex:ruc-sas (Two sides and the angle between them)
Step 1. Draw $AB = 5$ cm.

Step 2. Make an angle of $50^\circ$ at $A$ with $AB$ as one arm. Copy a given angle as in @ex:ruc-copy-angle, or use a protractor if the angle is given as a number.

Step 3. On the new arm, copy the length 4 cm from $A$. Call the end $C$.

Step 4. Draw $BC$.
:::

Each step has only one result, apart from the side of $AB$ on which you draw the angle. So there is one triangle, up to a flip. The third side $BC$ comes out at about 3.9 cm.

## A side and two angles

Now suppose you know one side and the angles at both of its ends. For example, $AB = 6$ cm, the angle at $A$ is $40^\circ$ and the angle at $B$ is $70^\circ$. Draw $AB$. Copy the angle of $40^\circ$ at $A$ and the angle of $70^\circ$ at $B$, both on the same side of $AB$. The two new arms cross at $C$, as in @fig:ruc-sas-asa (b).

The arms cross only if the two angles together are less than $180^\circ$. By Chapter 2 the third angle is $180^\circ - 40^\circ - 70^\circ = 70^\circ$. If the two given angles add up to $180^\circ$ or more, the arms do not meet on that side, and there is no triangle.

::: example ex:ruc-asa (A side and two angles)
Build a triangle with $AB = 6$ cm, an angle of $40^\circ$ at $A$ and an angle of $70^\circ$ at $B$. Measure $AC$.

The arms cross at $C$. The angles at $B$ and $C$ are both $70^\circ$, and a ruler gives $AC = 6$ cm, the length of $AB$. Chapter 5 proves that two equal angles always give two equal sides (@thm:cng-base-angles-converse).
:::

## Two sides and an angle not between them

The last case looks like the case of two sides and an angle, but it behaves differently. Suppose the angle at $A$ is $30^\circ$, $AB = 6$ cm, and $BC$ has a given length. The angle at $A$ is not between the sides $AB$ and $BC$.

Draw the angle of $30^\circ$ at $A$, and copy $AB = 6$ cm onto one arm. The point $C$ must be on the other arm, and its distance from $B$ must be the given length. So $C$ is a crossing of the other arm with a circle about $B$. @fig:ruc-ssa shows what can happen.

::: figure fig:ruc-ssa {fig=s12-ruc-ssa width=0.95}
The angle at A is 30 degrees and AB = 6 cm. (a) When BC = 4 cm, the circle about B cuts the arm twice, at C and C'. (b) When BC = 3 cm, it touches the arm once, at a right angle. (c) When BC = 2 cm, it does not reach the arm.
:::

- If $BC = 4$ cm, the circle cuts the arm twice. The triangles $ABC$ and $ABC'$ both have the angle $30^\circ$ at $A$, $AB = 6$ cm and a third side of 4 cm. But they have different shapes: the angle at $C$ is obtuse, and the angle at $C'$ is acute.
- If $BC = 3$ cm, the circle touches the arm once, and the angle at $C$ is a right angle. There is one triangle.
- If $BC = 2$ cm, the circle does not reach the arm. There is no triangle.
- If $BC$ is 6 cm or more, the circle cuts the arm once, beyond the foot of the right angle. Its other crossing with the line is at $A$ or behind $A$, so it is not a corner of a triangle. There is one triangle.

::: pitfall pit:ruc-ssa (Two sides and another angle do not fix a triangle)
A learner says: "I know two sides and an angle, so I know the triangle." That is true only when the angle lies between the two sides. When the angle lies opposite one of the given sides, there can be two triangles, one triangle or none. Always draw the circle, and count the crossings on the arm.
:::

The table sums up the four cases of this chapter.

| Given parts | How many triangles |
| --- | --- |
| three sides | one, if the longest is less than the sum of the others; else none |
| two sides and the angle between them | one |
| a side and the angles at its ends | one, if the two angles add up to less than $180^\circ$; else none |
| two sides and an angle not between them | two, one or none |

Here "one" means one shape and size. You may still draw it on either side of the first segment.

::: check chk:ruc-sides-angles
1. In the copy of an angle, which two triangles have the same three sides?
2. Can you build a triangle with a side of 5 cm and angles of $100^\circ$ and $85^\circ$ at its ends? Why?
3. The angle at $A$ is $30^\circ$ and $AB = 6$ cm. How many triangles $ABC$ have $BC = 5$ cm?
:::
