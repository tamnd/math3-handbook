---
title: "Half angles: 15° and 22.5°"
---

We know the ratios of $30^\circ$ and $45^\circ$. Can we find the ratios of half of these angles? The tool is an isosceles triangle. It turns an angle of a right triangle into an angle half as large, and it keeps all the lengths exact.

## Halving an angle with an isosceles triangle

::: lemma lem:spa-half (Halving an angle)
Let $ABC$ be a triangle with the right angle at $C$ and the acute angle $A$. Extend the leg $CA$ beyond $A$ to a point $D$ with $AD = AB$. Then $\angle ADB = \frac{A}{2}$, and
$$ \tan \frac{A}{2} = \frac{BC}{AB + AC} = \frac{\sin A}{1 + \cos A} . $$
:::

::: proof
The triangle $ABD$ has $AD = AB$, so its base angles at $D$ and at $B$ are equal (@thm:cgr-base-angles). The angle $BAC$ is an exterior angle of the triangle $ABD$, so it is the sum of the two remote interior angles (@cor:pll-exterior-angle). So $A = 2 \angle ADB$, and $\angle ADB = \frac{A}{2}$.

The triangle $DCB$ has the right angle at $C$ and the angle $\frac{A}{2}$ at $D$. The side opposite this angle is $BC$, and the adjacent side is $DC = DA + AC = AB + AC$. This gives the first form of $\tan \frac{A}{2}$. Divide the top and the bottom by $AB$, and use $\frac{BC}{AB} = \sin A$ and $\frac{AC}{AB} = \cos A$. This gives the second form.
:::

The second form is the rule of @exr:rtt-half-tangent, which you proved there with the angle bisector theorem. Here is a second proof, with no bisector. @fig:spa-fifteen shows the construction for the angles $30^\circ$ and $45^\circ$.

::: figure fig:spa-fifteen {fig=s19-spa-fifteen width=1}
(a) The triangle with the angles $30^\circ$ and $60^\circ$, the leg $BC = 1$ and the hypotenuse $AB = 2$. The leg $CA$ is extended by $AD = 2$, and the angle at $D$ is $15^\circ$. (b) The same construction with the half square, the legs 1 and the hypotenuse $\sqrt2$. The angle at $D$ is $22.5^\circ$.
:::

## The angles 15° and 75°

Use @lem:spa-half with the half of an equilateral triangle, as in @fig:spa-fifteen (a). Then $BC = 1$, $AC = \sqrt3$ and $AB = AD = 2$, so $DC = 2 + \sqrt3$. The hypotenuse $DB$ of the triangle $DCB$ comes from the theorem of Pythagoras:
$$ DB^2 = 1^2 + (2 + \sqrt3)^2 = 1 + 4 + 4\sqrt3 + 3 = 8 + 4\sqrt3 . $$
This root has a simpler form. Since $(\sqrt6 + \sqrt2)^2 = 6 + 2\sqrt{12} + 2 = 8 + 4\sqrt3$, and $\sqrt6 + \sqrt2$ is positive, $DB = \sqrt6 + \sqrt2$.

::: proposition prop:spa-fifteen (The ratios of 15° and 75°)
$$ \sin 15^\circ = \frac{\sqrt6 - \sqrt2}{4}, \qquad \cos 15^\circ = \frac{\sqrt6 + \sqrt2}{4}, \qquad \tan 15^\circ = 2 - \sqrt3 . $$
The ratios of $75^\circ$ are the same numbers, with the sine and the cosine exchanged, and $\tan 75^\circ = 2 + \sqrt3$.
:::

::: proof
In the triangle $DCB$ the angle at $D$ is $15^\circ$, the opposite side is 1, the adjacent side is $2 + \sqrt3$ and the hypotenuse is $\sqrt6 + \sqrt2$. So
$$ \tan 15^\circ = \frac{1}{2 + \sqrt3} = \frac{2 - \sqrt3}{(2 + \sqrt3)(2 - \sqrt3)} = \frac{2 - \sqrt3}{4 - 3} = 2 - \sqrt3, $$
and $\sin 15^\circ = \frac{1}{\sqrt6 + \sqrt2} = \frac{\sqrt6 - \sqrt2}{6 - 2} = \frac{\sqrt6 - \sqrt2}{4}$.

For the cosine, $\cos^2 15^\circ = 1 - \sin^2 15^\circ = 1 - \frac{8 - 4\sqrt3}{16} = \frac{8 + 4\sqrt3}{16}$, and this is the square of $\frac{\sqrt6 + \sqrt2}{4}$. The cosine is positive, so $\cos 15^\circ = \frac{\sqrt6 + \sqrt2}{4}$.

The angle $75^\circ$ is the complement of $15^\circ$, so @prop:rtt-complement gives its ratios. In particular $\tan 75^\circ = \frac{1}{2 - \sqrt3} = 2 + \sqrt3$.
:::

A check with a calculator: $\frac{\sqrt6 - \sqrt2}{4} \approx \frac{2.4495 - 1.4142}{4} \approx 0.2588$, and $\sin 15^\circ \approx 0.2588$.

::: pitfall pit:spa-roots (Roots do not split over a sum)
$\sqrt{8 + 4\sqrt3}$ is not $\sqrt8 + \sqrt{4\sqrt3}$, and $\sqrt{a + b}$ is not $\sqrt a + \sqrt b$ (@prop:surd-sum). To test a claim such as $\sqrt{8 + 4\sqrt3} = \sqrt6 + \sqrt2$, square the right side and compare. Both sides must also be positive.
:::

## The angle 22.5°

The same construction with the half square gives half of $45^\circ$. In @fig:spa-fifteen (b), $BC = AC = 1$ and $AB = AD = \sqrt2$, so $DC = 1 + \sqrt2$. Then
$$ \tan 22.5^\circ = \frac{1}{1 + \sqrt2} = \frac{\sqrt2 - 1}{(\sqrt2 + 1)(\sqrt2 - 1)} = \sqrt2 - 1 \approx 0.4142 . $$ {#eq:spa-tan-22}
The hypotenuse is $DB = \sqrt{1 + (1 + \sqrt2)^2} = \sqrt{4 + 2\sqrt2}$. This root has no simpler form, and the sine and the cosine come out as roots inside roots:
$$ \sin 22.5^\circ = \frac{\sqrt{2 - \sqrt2}}{2}, \qquad \cos 22.5^\circ = \frac{\sqrt{2 + \sqrt2}}{2} . $$ {#eq:spa-sin-22}
@exr:spa-twenty-two asks you to prove them. Compare them with $\cos 45^\circ = \frac{\sqrt2}{2}$: one more halving puts one more root inside. @exr:spa-half-cos explains why.

## A regular polygon with twelve sides

::: example ex:spa-dodecagon (The regular dodecagon)
A regular polygon with 12 sides has its vertices on a circle with the radius 1 and the centre $O$. Find its side, its perimeter and its area.

Join $O$ to the 12 vertices. This cuts the polygon into 12 isosceles triangles, each with the legs 1 and the angle $\frac{360^\circ}{12} = 30^\circ$ at $O$. By @exr:rtt-chord, the side is $2 \sin 15^\circ = \frac{\sqrt6 - \sqrt2}{2} \approx 0.5176$. The perimeter is $6(\sqrt6 - \sqrt2) \approx 6.212$.

For the area of one triangle $OPQ$, take $OP$ as the base. The height from $Q$ to the line $OP$ is the leg opposite $30^\circ$ in a right triangle with the hypotenuse $OQ = 1$, so it is $\sin 30^\circ = \frac12$. The area of one triangle is $\frac12 \cdot 1 \cdot \frac12 = \frac14$, and the area of the polygon is $12 \cdot \frac14 = 3$.
:::

The circle with the radius 1 has the circumference $2\pi \approx 6.283$ and the area $\pi \approx 3.142$. The polygon with 12 sides is close to the circle, so its perimeter and its area are close to these numbers. Archimedes found bounds for $\pi$ with polygons of this kind, and he halved the angle again and again, up to 96 sides.

::: check chk:spa-half
1. Use @lem:spa-half with the triangle 3, 4, 5 to find the tangent of half of the angle opposite the side 3.
2. Find $\tan 75^\circ$ and $\tan 15^\circ$, and check that their product is 1. Why must it be 1?
3. Is $\sin 15^\circ$ half of $\sin 30^\circ$? Compare the decimals.
:::
