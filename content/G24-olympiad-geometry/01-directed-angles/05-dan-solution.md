---
title: From the figure to the written solution
---

Directed angles make one proof work for every picture, but you still need pictures to find the proof. This section follows one problem from the first sketch to the written solution, and it ends with a list of the points that may coincide.

::: example ex:dan-bcd (One shape for every line)
Two circles $\Gamma_1$ and $\Gamma_2$ meet at $A$ and $B$. A line $a \ne AB$ through $A$ meets $\Gamma_1$ again at $C$ and $\Gamma_2$ again at $D$, with $C = A$ when $a$ touches $\Gamma_1$ and $D = A$ when $a$ touches $\Gamma_2$. Prove that all the triangles $BCD$ obtained in this way have the same angles and the same orientation.
:::

## Draw, then draw again

First draw a large and exact figure with compasses and a ruler, in general position: circles of different sizes, and no line that looks perpendicular or parallel by accident. Measure the angles of $BCD$, then turn the line $a$ and measure again. The angles at $C$ and $D$ do not change. This is the guess.

Now draw two more forms: one with $A$ outside the segment $CD$, and one with $a$ tangent to $\Gamma_1$, so that $C = A$. A proof that works only for the first figure is not a proof.

The angle at $C$ stands on the chord $AB$ of $\Gamma_1$, and the angle at $D$ on the chord $AB$ of $\Gamma_2$. So @thm:dan-concyclic fixes both, and @prop:dan-tangent covers the tangent form. The orientation needs one more idea, because directed angles do not see it.

## The written solution

A written solution does three things in order. It names the points that may coincide and settles each case. It gives a chain of directed angles with a reason for each step. Last, if the problem asks for ordinary angles or an orientation, it turns the directed result back into them.

::: proof
*Coinciding points.* The points $C$ and $D$ are different. Indeed, a common point of the circles other than $A$ is $B$, which is not on $a$. And $C = D = A$ would make $a$ tangent to both circles at $A$. Then both centres lie on the perpendicular to $a$ at $A$ (@thm:cir-tangent-radius (b)) and on the perpendicular bisector of $AB$. These two lines are different, since only the first passes through $A$. So the circles have the same centre and pass through the same point $A$. Then they are equal, which is false. The point $B$ is not on $a$, so $B$, $C$, $D$ are not collinear.

*The chain.* Fix a point $Y_1$ of $\Gamma_1$ and a point $Y_2$ of $\Gamma_2$, both other than $A$ and $B$. If $C \ne A$, then $C$ is not on $AB$, and @thm:dan-concyclic gives $\measuredangle BCD = \measuredangle BCA \equiv \measuredangle BY_1A$. If $C = A$, then @prop:dan-tangent gives $\measuredangle(a, AB) \equiv \measuredangle AY_1B$, so $\measuredangle BCD = \measuredangle(AB, a) \equiv \measuredangle BY_1A$ again. In the same way $\measuredangle CDB = \measuredangle(a, DB) \equiv \measuredangle AY_2B$ in both cases. By @prop:dan-triangle-sum, $\measuredangle DBC \equiv -\measuredangle BY_1A - \measuredangle AY_2B$. So the three directed angles of $BCD$ do not depend on $a$.

*Back to ordinary angles.* Take two of the triangles, $BCD$ and $BC'D'$. The triples $B, C, D$ and $C, D, B$ and $D, B, C$ run in one sense (@lem:dan-orientation). So @prop:dan-signed gives $\measuredangle BCD \equiv s\angle BCD$, $\measuredangle CDB \equiv s\angle CDB$ and $\measuredangle DBC \equiv s\angle DBC$ with one sign $s$. In the same way there is a sign $s'$ for $BC'D'$. If $s' = -s$, each angle of $BC'D'$ is $180^\circ$ minus the corresponding angle of $BCD$. Then the angles of $BC'D'$ add up to $540^\circ - 180^\circ = 360^\circ$, against @thm:asum-triangle-sum. So $s' = s$, and the two triangles run in the same sense. An angle between $0^\circ$ and $180^\circ$ is fixed by its value modulo $180^\circ$, so each ordinary angle of $BC'D'$ equals the corresponding angle of $BCD$.
:::

## Points that may coincide

A solution with directed angles is complete only when it says what happens in the special positions. Check this list on every problem.

1. A line through a point of a circle may touch the circle. Then the "second point" is the point itself, and @prop:dan-tangent replaces @thm:dan-concyclic.
2. Two lines that should meet may be parallel. Say so, and treat the case or show that it does not occur.
3. @thm:dan-concyclic needs $X$ and $Y$ off the line $AB$. Show that they are off it, for example with @cor:cir-line-twice. If three points of a chain are collinear, use @cor:dan-collinear instead.
4. A directed angle $\measuredangle ABC$ needs $A \ne B$ and $C \ne B$. Name each point that could fall on a vertex, and say why it does not.

::: check chk:dan-solution
1. For which line $a$ in @ex:dan-bcd is $C = A$?
2. A triangle $BCD$ has $\measuredangle BCD \equiv 40^\circ$ and $\measuredangle CDB \equiv 60^\circ$, and $B$, $C$, $D$ run clockwise. Find its ordinary angles. What changes if they run counterclockwise?
3. In the chain of @ex:dan-bcd, why is $C$ not on the line $AB$ when $C \ne A$?
:::
