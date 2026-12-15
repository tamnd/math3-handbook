---
title: Measuring with similar triangles
---

Similar triangles measure lengths that we cannot reach with a tape: the height of a tree, the width of a river, the distance to a ship. In each case we find a small triangle that we can measure and a large triangle with the same angles.

## Heights from shadows

Go back to Thales and @fig:smr-opening. We assume three things about the real world: the rays of the sun are parallel, the ground is flat, and the height of the pyramid and the stick stand at right angles to the ground. Then each of the two triangles has a right angle at the ground. The ray at the top of the pyramid and the ray at the top of the stick are parallel, and the ground cuts both, so they make equal corresponding angles with the ground (@thm:pll-parallel-alternate). By @thm:smr-aa the two triangles are similar, and the matching sides give
$$ \frac{H}{L} = \frac{h}{\ell} , \qquad H = \frac{h}{\ell} \cdot L . $$

::: example ex:smr-tree
A metre stick throws a shadow of 1.25 m. At the same time a tree throws a shadow of 14 m. Its height is $H = \tfrac{1}{1.25} \cdot 14 = 11.2$ m.
:::

::: example ex:smr-pyramid
The Great Pyramid has a square base with sides of about 230 m. Suppose that a stick of 1 m throws a shadow of 1.5 m. At the same time the shadow of the pyramid reaches 104 m beyond the middle of one side of the base, in the direction away from the sun. The shadow $L$ in the formula starts at the foot of the height, the centre of the base, so $L = 115 + 104 = 219$ m. Then $H = \tfrac{1}{1.5} \cdot 219 = 146$ m, close to the height that historians give for the pyramid when it was new.
:::

The pyramid shows why the matching matters: the shadow that we can see starts at the edge of the base, but the side of the triangle starts at the foot of the height.

## The width of a river

You stand on the bank of a river and want its width, from a stake $A$ on your bank to a tree $T$ straight across. @fig:smr-river shows a method that needs only a tape and a way to set out right angles.

::: figure fig:smr-river {fig=s16-smr-river width=0.68}
The stake $A$ is opposite the tree $T$. You walk along the bank from $A$ to $B$ and on to $C$, then away from the river at a right angle until $D$, $B$ and $T$ are on one line. The triangles $TAB$ and $DCB$ are similar.
:::

1. From $A$, walk along the bank at a right angle to $AT$, put a stake at $B$, and walk on to $C$.
2. At $C$, turn at a right angle away from the river and walk until the stake $B$ hides the tree. Call this point $D$.
3. Measure $AB$, $BC$ and $CD$.

The triangles $TAB$ and $DCB$ have right angles at $A$ and $C$, and the angles at $B$ are vertically opposite angles, so they are equal (@thm:prf-vertical-angles). By @thm:smr-aa, $\triangle TAB \sim \triangle DCB$, and
$$ \frac{AT}{CD} = \frac{AB}{CB} , \qquad AT = \frac{AB}{CB} \cdot CD . $$

::: example ex:smr-river-numbers
With $AB = 24$ m, $BC = 12$ m and $CD = 11$ m, the width is $AT = \tfrac{24}{12} \cdot 11 = 22$ m. If you walk as far beyond $B$ as from $A$ to $B$, so that $BC = AB$, the triangles are congruent and $AT = CD$: you measure the river on dry land.
:::

## The angle bisector theorem

The bisector of an angle of a triangle cuts the opposite side. The pieces are in the ratio of the two sides at the angle.

::: theorem thm:smr-angle-bisector (The angle bisector theorem)
In a triangle $ABC$, let the bisector of the angle $A$ meet $BC$ at $D$. Then
$$ \frac{BD}{DC} = \frac{AB}{AC} . $$
:::

::: proof
Draw the line through $C$ parallel to $AD$ (@fig:smr-bisector). It meets the line $BA$: if it did not, then $AB$ and $AD$ would be two lines through $A$ parallel to it, against the axiom of parallel lines (@def:pll-axiom-parallel). Call the point $E$. The point $A$ is between $B$ and $E$. Indeed, the line $CE$ does not meet the line $AD$, so all its points, $E$ among them, are on the side of $AD$ where $C$ is. The point $B$ is on the other side, because the segment $BC$ meets the line $AD$ at $D$. So the segment $BE$ meets the line $AD$ (@def:prf-axiom-plane), and the only common point of the lines $BE$ and $AD$ is $A$.

The angles $\angle AEC$ and $\angle BAD$ are corresponding angles at the parallels $EC$ and $AD$ cut by the line $BE$, so they are equal. The angles $\angle ACE$ and $\angle DAC$ are alternate angles at the same parallels cut by $AC$, so they are equal too (@thm:pll-parallel-alternate). As $\angle BAD = \angle DAC$, we get $\angle AEC = \angle ACE$. A triangle with two equal angles has the opposite sides equal (@thm:iso-converse), so $AE = AC$.

Now in the triangle $BEC$ the line $AD$ is parallel to the side $EC$, with $A$ on $BE$ and $D$ on $BC$. By @thm:smr-intercept, $BD / DC = BA / AE$, and $AE = AC$ gives $BD / DC = AB / AC$.
:::

::: figure fig:smr-bisector {fig=s16-smr-bisector width=0.57}
$AD$ bisects the angle $A$, and $CE$ is parallel to $AD$, with $E$ on the line $BA$ beyond $A$. The triangle $ACE$ is isosceles with $AE = AC$.
:::

The order of $B$, $A$ and $E$ matters: the intercept theorem needs $A$ on the side $BE$ of the triangle $BEC$. @exr:smr-bisector-converse asks for the converse of the theorem, and @exr:smr-external-bisector for the bisector of the angle outside the triangle.

::: example ex:smr-bisector-numbers
In a triangle with $AB = 6$, $AC = 9$ and $BC = 10$, the bisector from $A$ cuts $BC$ in the ratio $6 : 9 = 2 : 3$. So $BD = \tfrac{2}{5} \cdot 10 = 4$ and $DC = 6$. The longer piece $DC$ is next to the longer side $AC$.
:::

::: check chk:smr-uses
1. A post of 2 m throws a shadow of 3.2 m. A building throws a shadow of 40 m at the same time. How high is it?
2. In @fig:smr-river, $AB = 30$ m, $BC = 10$ m and $CD = 8$ m. How wide is the river?
3. In a triangle with $AB = 5$, $AC = 7$ and $BC = 9$, the bisector from $A$ meets $BC$ at $D$. Find $BD$.
4. Which three facts about the real world does the method of shadows assume?
:::
