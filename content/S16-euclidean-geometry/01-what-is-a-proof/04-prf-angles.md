---
title: Angles and the protractor
---

In S7 you measured angles with a protractor, in degrees from 0 to 180. The fourth axiom makes the protractor a rule of geometry, in the same way as Axiom 2 made the ruler one. First we define an angle.

::: definition def:prf-angle (Angle and its interior)
Let $A$, $O$ and $B$ be three points that are not collinear. The angle $\angle AOB$ is the figure made of the two rays $OA$ and $OB$. The point $O$ is its vertex, and the rays are its arms. A point $D$ is in the interior of $\angle AOB$ if $D$ is on the same side of the line $OA$ as $B$, and on the same side of the line $OB$ as $A$.
:::

So an angle in this book is always less than a straight angle: its arms are not on one line. The interior is the region between the arms, shaded in @fig:prf-angle (a). We write $\angle AOB$ both for the angle and for its measure in degrees, as in $\angle AOB = 62^\circ$.

::: figure fig:prf-angle {fig=s16-prf-angle width=0.95}
(a) The interior of $\angle AOB$ is shaded; $D$ is in it, so $\angle AOD + \angle DOB = \angle AOB$. (b) The rays $OA$ and $OB$ are opposite, so $\angle AOC$ and $\angle COB$ form a linear pair, and $x + y = 180^\circ$.
:::

::: definition def:prf-axiom-protractor (Axiom 4: the protractor)
(a) To each angle $\angle AOB$ belongs a number between 0 and 180, its measure in degrees.

(b) Let $OA$ be a ray on a line $\ell$, and choose one side of $\ell$. For each number $x$ with $0 < x < 180$ there is exactly one ray $OB$, with $B$ on the chosen side, such that $\angle AOB = x^\circ$.

(c) If $D$ is in the interior of $\angle AOB$, then $\angle AOD + \angle DOB = \angle AOB$.

(d) If $OA$ and $OB$ are opposite rays and $C$ is not on the line $AB$, then $\angle AOC + \angle COB = 180^\circ$.
:::

Part (b) is the protractor itself: lay it along $OA$, on one side of the line, and each number of the scale gives one ray. Part (c) is angle addition. Part (d) is the fact that the angles on a straight line add up to $180^\circ$; we give the pair of angles a name.

::: definition def:prf-linear-pair (Linear pair)
Two angles $\angle AOC$ and $\angle COB$ form a **linear pair** if $OA$ and $OB$ are opposite rays and $C$ is not on the line $AB$.
:::

By Axiom 4 (d), the two angles of a linear pair add up to $180^\circ$. As in S7, an angle of $90^\circ$ is a right angle, and two lines are perpendicular if they meet and one of the angles at their meeting point is a right angle. The next definition prepares the first theorem of @sec:prf-first-theorems.

::: definition def:prf-vertical (Vertically opposite angles)
Let two lines meet at a point $O$. Two angles at $O$ are *vertically opposite angles* if the arms of one are the rays opposite to the arms of the other.
:::

In @fig:prf-vertical (in the next section), the arm $OA$ of angle 1 is opposite to the arm $OB$ of angle 3, and $OC$ is opposite to $OD$. So the angles 1 and 3 are vertically opposite angles. This is the name that S12, Chapter 1 used. Many books call them vertical angles.

::: example ex:prf-linear-pair-algebra (An equation from a linear pair)
The angles $\angle AOC = (3x + 10)^\circ$ and $\angle COB = (2x - 5)^\circ$ form a linear pair. Find them.

By Axiom 4 (d), $(3x + 10) + (2x - 5) = 180$, so $5x + 5 = 180$ and $x = 35$. The angles are $3 \cdot 35 + 10 = 115^\circ$ and $2 \cdot 35 - 5 = 65^\circ$. Check: $115 + 65 = 180$.
:::

::: example ex:prf-angle-addition (Angle addition)
In @fig:prf-angle (a), $\angle AOB = 62^\circ$ and $D$ is in the interior with $\angle AOD = 30^\circ$. By Axiom 4 (c), $\angle DOB = 62^\circ - 30^\circ = 32^\circ$. If instead we were told that $\angle AOD = 70^\circ$, then $D$ could not be in the interior of $\angle AOB$: by Axiom 4 (c) the angle $\angle DOB$ would be $62^\circ - 70^\circ < 0$, which Axiom 4 (a) does not allow.
:::

::: check chk:prf-angles
1. Is the figure made of the rays $OA$ and $OB$ an angle in this book when $O$ is between $A$ and $B$?
2. One angle of a linear pair is $47^\circ$. Find the other.
3. $D$ is in the interior of $\angle AOB$, with $\angle AOD = 2\angle DOB$ and $\angle AOB = 81^\circ$. Find $\angle DOB$.
4. Two lines meet at $O$. How many pairs of vertically opposite angles do they make?
:::
