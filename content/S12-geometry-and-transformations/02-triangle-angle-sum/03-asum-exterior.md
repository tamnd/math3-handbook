---
title: The exterior angle
---

Draw a triangle $ABC$ and extend the side $BC$ beyond $C$. A new angle appears at $C$, outside the triangle. In this section we find its size from the angles at $A$ and $B$, and then we solve the puzzle of the star.

## The exterior angle of a triangle

::: definition def:asum-exterior (Exterior angle)
Let $ABC$ be a triangle, and let $D$ be a point on the line $BC$ beyond $C$. The angle $\angle ACD$ between the side $CA$ and the extension $CD$ is an **exterior angle** of the triangle at $C$. The angles at $A$ and at $B$ are the two interior angles opposite to it.
:::

The exterior angle at $C$ and the angle of the triangle at $C$ lie side by side on the line $BD$. So they are supplementary. At each vertex there are two exterior angles, one on each side, because we can extend either side. They are vertically opposite, so they are equal by @thm:apl-vertically-opposite.

::: theorem thm:asum-exterior (The exterior angle theorem)
An exterior angle of a triangle is equal to the sum of the two interior angles opposite to it.
:::

::: proof
Let the angles of the triangle be $a$, $b$ and $c$, and let $d$ be the exterior angle at $C$, as in @fig:asum-exterior (a). The angles $c$ and $d$ fill a straight angle, so $c + d = 180^\circ$. By @thm:asum-triangle-sum, $a + b + c = 180^\circ$. So $c + d = a + b + c$, and $d = a + b$.
:::

::: figure fig:asum-exterior {fig=s12-asum-exterior width=0.9}
(a) The exterior angle $d$ at $C$ is equal to $a + b$. (b) Euclid's proof: the line $CE$ is parallel to $BA$. The angle $a$ appears again at $C$ as an alternate angle, and the angle $b$ as a corresponding angle.
:::

Euclid proves this theorem and the angle sum together, in Book I, Proposition 32 [@joyce1996c]. He draws the line $CE$ parallel to $BA$ inside the exterior angle, as in @fig:asum-exterior (b). The transversal $AC$ gives $\angle ACE = a$, as alternate angles. The transversal $BD$ gives $\angle ECD = b$, as corresponding angles. So $d = a + b$ at once, and then $a + b + c = d + c = 180^\circ$.

::: corollary cor:asum-exterior-larger (The exterior angle is larger)
An exterior angle of a triangle is larger than each of the two interior angles opposite to it.
:::

::: proof
The exterior angle is $a + b$. The angles $a$ and $b$ are both more than $0^\circ$, so $a + b$ is more than $a$ and more than $b$.
:::

::: example ex:asum-exterior-eq (Equations with an exterior angle)
(a) The exterior angle at $C$ is $130^\circ$, and the two opposite interior angles are $x$ and $x + 20^\circ$. By @thm:asum-exterior, $x + (x + 20) = 130$. So $2x = 110$ and $x = 55$. The angles are $55^\circ$ and $75^\circ$. The angle of the triangle at $C$ is $180^\circ - 130^\circ = 50^\circ$. Check: $55 + 75 + 50 = 180$.

(b) An exterior angle of an isosceles triangle at the vertex between the equal sides is $110^\circ$. The two base angles are equal and add up to $110^\circ$, so each is $55^\circ$.
:::

::: pitfall pit:asum-wrong-pair (The wrong interior angle)
The exterior angle at $C$ is the sum of the angles at $A$ and $B$, not of the angle at $C$ and another angle. The angle at $C$ is next to the exterior angle, and it is its supplement. Before you add, put a finger on the exterior angle, and add the two angles that are far from it.
:::

## The puzzle of the star

We now come back to the star of @fig:asum-opening.

::: proposition prop:asum-star (The tips of a star)
Draw a star with five points in one stroke, so that each of its five lines crosses two others. Then the angles at its five tips add up to $180^\circ$.
:::

::: proof
Name the tips $A$, $B$, $C$, $D$ and $E$ round the star, as in @fig:asum-star. The pen goes from $A$ to $C$, to $E$, to $B$, to $D$ and back to $A$. Let the angles at the tips be $a$, $b$, $c$, $d$ and $e$. The line $EB$ crosses the line $AD$ at $X$ and the line $AC$ at $Y$.

Look at the triangle $DXB$. Its angles at $D$ and $B$ are the tips $d$ and $b$. The angle $\angle AXY$ lies between the extension $XA$ of the side $DX$ and the side $XB$. So it is an exterior angle of this triangle, and $\angle AXY = b + d$ by @thm:asum-exterior.

In the same way, $\angle AYX$ is an exterior angle of the triangle $CYE$, with the tips $c$ and $e$ opposite to it. So $\angle AYX = c + e$.

Now the triangle $AXY$ has the angles $a$, $b + d$ and $c + e$. By @thm:asum-triangle-sum, $a + b + c + d + e = 180^\circ$.
:::

::: figure fig:asum-star {fig=s12-asum-star width=0.55}
In the shaded triangle $AXY$, the angle $x$ is an exterior angle of the triangle $DXB$, so $x = b + d$. The angle $y$ is an exterior angle of the triangle $CYE$, so $y = c + e$.
:::

So Ben cannot draw a star with tips that add up to $200^\circ$. Mai's measurements gave $180^\circ$, and now we know why. A measurement that gives $181^\circ$ has an error of one degree.

::: check chk:asum-exterior
1. The two interior angles opposite to an exterior angle are $48^\circ$ and $67^\circ$. Find the exterior angle and the third angle of the triangle.
2. An exterior angle of a triangle is $90^\circ$. What kind of triangle is it?
3. Can an exterior angle of a triangle be $20^\circ$, if one interior angle opposite to it is $35^\circ$? Which result tells you?
4. Four tips of a star with five points are $40^\circ$, $32^\circ$, $28^\circ$ and $45^\circ$. Find the fifth tip.
:::
