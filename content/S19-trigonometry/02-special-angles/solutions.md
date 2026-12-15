---
title: Solutions
---

## Check yourself

::: answer chk:spa-values
1. See the table in Section 1. In the half square both legs are 1 and the hypotenuse is $\sqrt2$. In the half of an equilateral triangle the legs are 1 and $\sqrt3$ and the hypotenuse is 2.
2. $\sin A = \frac{1}{\sqrt2} = \frac{\sqrt2}{2}$, so $A = 45^\circ$. $\tan B = \frac{\sqrt3}{3} = \tan 30^\circ$, so $B = 30^\circ$.
3. $\cos 30^\circ = \frac{\sqrt3}{2} \approx 0.866$ is larger than $\sin 30^\circ = \frac12$. With @prop:rtt-increasing: $\cos 30^\circ = \sin 60^\circ$, and $\sin 60^\circ > \sin 30^\circ$.
:::

::: answer chk:spa-exact
1. $\frac34 + \frac12 - 1 = \frac14$.
2. $\dfrac{2(\sqrt3 + 1)}{(\sqrt3 - 1)(\sqrt3 + 1)} = \dfrac{2(\sqrt3 + 1)}{2} = \sqrt3 + 1$.
3. Both legs are $8 \cdot \frac{\sqrt2}{2} = 4\sqrt2$, and the area is $\frac12 (4\sqrt2)^2 = 16$.
4. The left side is $\cos 60^\circ = \frac12$. The right side is $\sqrt3 - 1 \approx 0.732$. They differ, so the formula is false.
:::

::: answer chk:spa-half
1. The angle $A$ opposite 3 has $\sin A = \frac35$ and $\cos A = \frac45$. So $\tan \frac{A}{2} = \frac{3/5}{1 + 4/5} = \frac{3}{9} = \frac13$.
2. $(2 + \sqrt3)(2 - \sqrt3) = 4 - 3 = 1$. It must be 1 because $\tan(90^\circ - A) = \frac{1}{\tan A}$ (@prop:rtt-complement).
3. No. $\sin 15^\circ \approx 0.2588$, and half of $\sin 30^\circ$ is $0.25$. They are close but not equal. The sine is not proportional to the angle.
:::

::: answer chk:spa-golden
1. The base angles are equal (@thm:cgr-base-angles), and the three angles add up to $180^\circ$. So each base angle is $\frac{180^\circ - 36^\circ}{2} = 72^\circ$.
2. $\cos^2 36^\circ = \frac{(\sqrt5 + 1)^2}{16} = \frac{6 + 2\sqrt5}{16} = \frac{3 + \sqrt5}{8}$. Also $\frac{1 + \cos 72^\circ}{2} = \frac12 \left(1 + \frac{\sqrt5 - 1}{4}\right) = \frac{3 + \sqrt5}{8}$. They agree.
3. $10 \cdot \frac{1 + \sqrt5}{2} \approx 16.18$ cm, so about 16.2 cm.
:::

## Exercises

::: solution exr:spa-evaluate
(a) $2 \cdot \frac12 + 1 = 2$. (b) $\frac34 - \frac14 = \frac12$. (c) $\sqrt3 \cdot \frac{\sqrt3}{3} = 1$. (d) $\frac{\sqrt2}{2} \cdot \frac{\sqrt2}{2} = \frac12$.
:::

::: solution exr:spa-find-angle
(a) $\sin A = \frac{\sqrt3}{2}$, so $A = 60^\circ$. (b) $A = 45^\circ$. (c) $\cos A = \frac12$, so $A = 60^\circ$. (d) $\tan^2 A = \frac13$ and $\tan A > 0$, so $\tan A = \frac{1}{\sqrt3}$ and $A = 30^\circ$. Each answer is the only one, by @cor:rtt-one-angle.
:::

::: solution exr:spa-sides
(a) The legs are $12 \sin 30^\circ = 6$ and $12 \cos 30^\circ = 6\sqrt3$.

(b) The opposite leg is $5 \tan 60^\circ = 5\sqrt3$, and the hypotenuse is $\frac{5}{\cos 60^\circ} = 10$.

(c) The other leg is also 7, since the triangle is half of a square. The hypotenuse is $7\sqrt2$.
:::

::: solution exr:spa-rationalize
(a) $\frac{1}{\sqrt3} = \frac{\sqrt3}{3}$. (b) $\frac{2}{\sqrt2} = \sqrt2$. (c) $1 - \frac{\sqrt3}{3} = \frac{3 - \sqrt3}{3}$, so the number is $\frac{3}{3 - \sqrt3} = \frac{3(3 + \sqrt3)}{9 - 3} = \frac{3 + \sqrt3}{2}$.
:::

::: solution exr:spa-equilateral
The height cuts the triangle into two right triangles with the hypotenuse $a$ and the angle $60^\circ$ at the base. The height is the side opposite $60^\circ$, so it is $a \sin 60^\circ = \frac{\sqrt3}{2} a$. The area is $\frac12 \cdot a \cdot \frac{\sqrt3}{2} a = \frac{\sqrt3}{4} a^2$. For $a = 6$: the height is $3\sqrt3 \approx 5.20$ and the area is $9\sqrt3 \approx 15.59$.
:::

::: solution exr:spa-check-table
For $30^\circ$: $\frac14 + \frac34 = 1$, and $\frac{1/2}{\sqrt3/2} = \frac{1}{\sqrt3} = \frac{\sqrt3}{3}$. For $45^\circ$: $\frac24 + \frac24 = 1$, and $\frac{\sqrt2/2}{\sqrt2/2} = 1$. For $60^\circ$: $\frac34 + \frac14 = 1$, and $\frac{\sqrt3/2}{1/2} = \sqrt3$.
:::

::: solution exr:spa-ladder
The foot is $6 \cos 60^\circ = 3$ m from the wall. The ladder reaches $6 \sin 60^\circ = 3\sqrt3 \approx 5.20$ m.
:::

::: solution exr:spa-rhombus
The short diagonal cuts the rhombus into two triangles with two sides 4 and the angle $60^\circ$ between them. Their other angles are also $60^\circ$, so they are equilateral, and the short diagonal is 4. The long diagonal is two heights of these triangles, $2 \cdot 4 \sin 60^\circ = 4\sqrt3$. The area is the area of two equilateral triangles with the side 4. By @exr:spa-equilateral, it is $2 \cdot \frac{\sqrt3}{4} \cdot 16 = 8\sqrt3$.
:::

::: solution exr:spa-trapezoid
Drop the heights from the ends of the short side. They cut off two right triangles, each with the leg $\frac{10 - 4}{2} = 3$ on the long side and the angle $60^\circ$. The slanted side is $\frac{3}{\cos 60^\circ} = 6$, and the height is $3 \tan 60^\circ = 3\sqrt3$. The area is $\frac{10 + 4}{2} \cdot 3\sqrt3 = 21\sqrt3$.
:::

::: solution exr:spa-test-formula
(a) For $A = 30^\circ$: $\cos 60^\circ = \frac12$ and $\cos^2 30^\circ - \sin^2 30^\circ = \frac34 - \frac14 = \frac12$. The formula passes the test, and Chapter 10 proves it.

(b) For $A = 30^\circ$: $\tan 60^\circ = \sqrt3 \approx 1.732$, but $2 \tan 30^\circ \approx 1.155$. False.

(c) For $A = 45^\circ$: $\frac{\sqrt2}{2} + \frac{\sqrt2}{2} = \sqrt2 \ne 1$. False.
:::

::: solution exr:spa-seventy-five
By @prop:spa-fifteen, $\sin 75^\circ = \cos 15^\circ = \frac{\sqrt6 + \sqrt2}{4}$ and $\cos 75^\circ = \sin 15^\circ = \frac{\sqrt6 - \sqrt2}{4}$. So the expression is
$$ \frac{(\sqrt6 + \sqrt2)^2 + (\sqrt6 - \sqrt2)^2}{16} = \frac{(8 + 4\sqrt3) + (8 - 4\sqrt3)}{16} = 1 . $$
Chapter 9 shows that this is $\sin(75^\circ + 15^\circ)$.
:::

::: solution exr:spa-octagon
The octagon is made of 8 isosceles triangles with the legs 1 and the angle $45^\circ$ at the centre. By @exr:rtt-chord the side is $2 \sin 22.5^\circ = \sqrt{2 - \sqrt2} \approx 0.765$, with @eq:spa-sin-22. Take one leg as the base of a triangle. Its height is $\sin 45^\circ = \frac{\sqrt2}{2}$, so the area of a triangle is $\frac{\sqrt2}{4}$. The area of the octagon is $8 \cdot \frac{\sqrt2}{4} = 2\sqrt2 \approx 2.828$. This is less than $\pi \approx 3.142$, and less than the area 3 of the polygon with 12 sides.
:::

::: solution exr:spa-order
$\cos 15^\circ$ is between 0 and 1, and $\tan 15^\circ = \frac{\sin 15^\circ}{\cos 15^\circ}$. Division by a number less than 1 makes a positive number larger, so $\sin 15^\circ < \tan 15^\circ$. Next, $\tan 15^\circ = 2 - \sqrt3 < 2 - 1.7 = 0.3$, and $\cos 15^\circ > \cos 30^\circ = \frac{\sqrt3}{2} > 0.8$ by @prop:rtt-increasing. Last, $\cos 15^\circ < 1 < 2 + \sqrt3 = \tan 75^\circ$.
:::

::: solution exr:spa-product
$\sin 18^\circ \cdot \cos 36^\circ = \frac{\sqrt5 - 1}{4} \cdot \frac{\sqrt5 + 1}{4} = \frac{5 - 1}{16} = \frac14$, by @cor:spa-golden-values.
:::

::: hint exr:spa-twenty-two
Find $\sin^2 22.5^\circ = \frac{1}{4 + 2\sqrt2}$ from the triangle $DCB$ of @fig:spa-fifteen (b), and rationalize. Then use $\cos^2 = 1 - \sin^2$.
:::

::: solution exr:spa-twenty-two
In the triangle $DCB$ of @fig:spa-fifteen (b), the side opposite $22.5^\circ$ is 1 and the hypotenuse is $\sqrt{4 + 2\sqrt2}$. So
$$ \sin^2 22.5^\circ = \frac{1}{4 + 2\sqrt2} = \frac{4 - 2\sqrt2}{16 - 8} = \frac{2 - \sqrt2}{4} . $$
Then $\cos^2 22.5^\circ = 1 - \frac{2 - \sqrt2}{4} = \frac{2 + \sqrt2}{4}$. Both ratios are positive, so we take the positive roots: $\sin 22.5^\circ = \frac{\sqrt{2 - \sqrt2}}{2}$ and $\cos 22.5^\circ = \frac{\sqrt{2 + \sqrt2}}{2}$.
:::

::: hint exr:spa-half-cos
With $AB = 1$, the legs are $BC = \sin A$ and $AC = \cos A$, and $DC = 1 + \cos A$. Use $\sin^2 A = 1 - \cos^2 A = (1 - \cos A)(1 + \cos A)$.
:::

::: solution exr:spa-half-cos
(a) $DB^2 = BC^2 + DC^2 = \sin^2 A + (1 + \cos A)^2 = \sin^2 A + \cos^2 A + 1 + 2 \cos A = 2 + 2 \cos A$.

(b) In the triangle $DCB$, $\cos \frac{A}{2} = \frac{DC}{DB}$, so
$$ \cos^2 \frac{A}{2} = \frac{(1 + \cos A)^2}{2(1 + \cos A)} = \frac{1 + \cos A}{2} . $$
In the same way, $\sin^2 \frac{A}{2} = \frac{BC^2}{DB^2} = \frac{(1 - \cos A)(1 + \cos A)}{2(1 + \cos A)} = \frac{1 - \cos A}{2}$. The ratios are positive, so we take the positive roots.

(c) With $A = 22.5^\circ$ and @eq:spa-sin-22,
$$ \cos 11.25^\circ = \sqrt{\frac{1 + \frac12\sqrt{2 + \sqrt2}}{2}} = \frac{\sqrt{2 + \sqrt{2 + \sqrt2}}}{2} . $$
If $\cos A = \frac{\sqrt{u}}{2}$, then (b) gives $\cos \frac{A}{2} = \sqrt{\frac{2 + \sqrt u}{4}} = \frac{\sqrt{2 + \sqrt u}}{2}$. So each halving puts the old root inside a new root.
:::

::: hint exr:spa-star
Each angle of the pentagon is $108^\circ$, and $\angle ABE = \angle BCA = 36^\circ$ as in @ex:spa-pentagon. Find the angles of the triangle $BCP$.
:::

::: solution exr:spa-star
(a) The triangle $ABE$ is isosceles with the apex angle $108^\circ$ at $A$, so $\angle ABE = 36^\circ$. Then $\angle PBC = 108^\circ - 36^\circ = 72^\circ$. In the same way $\angle BCP = \angle BCA = 36^\circ$. So $\angle BPC = 180^\circ - 72^\circ - 36^\circ = 72^\circ$. The angles at $B$ and at $P$ are equal, so $CP = CB = 1$ (@thm:iso-converse).

(b) By @ex:spa-pentagon, $AC = \frac{1 + \sqrt5}{2}$. So $AP = AC - CP = \frac{\sqrt5 - 1}{2} \approx 0.618$.

(c) The diagonal $BD$ meets $AC$ at a point $Q$. The reflection in the line through $B$ and the centre of the pentagon exchanges $A$ and $C$, and the diagonals $BE$ and $BD$. So $AQ = CP = 1$, and $Q$ lies between $P$ and $C$. The side of the small pentagon is
$$ PQ = AC - AP - QC = \frac{1 + \sqrt5}{2} - 2 \cdot \frac{\sqrt5 - 1}{2} = \frac{3 - \sqrt5}{2} \approx 0.382 . $$
:::

::: hint exr:spa-double
Put $c = \frac{\sqrt5 + 1}{4}$ into the equation and expand. For (b), use the value of $c^2$ from @chk:spa-golden.
:::

::: solution exr:spa-double
(a) $c^2 = \frac{6 + 2\sqrt5}{16}$, so $4c^2 = \frac{3 + \sqrt5}{2}$ and $2c = \frac{\sqrt5 + 1}{2}$. Then $4c^2 - 2c - 1 = \frac{3 + \sqrt5 - \sqrt5 - 1}{2} - 1 = 0$.

(b) $2c^2 - 1 = \frac{3 + \sqrt5}{4} - 1 = \frac{\sqrt5 - 1}{4} = \cos 72^\circ$, by @cor:spa-golden-values.
:::

::: hint exr:spa-irrational
Suppose that $\sin 15^\circ = r$ with $r$ rational. Multiply by 4 and square both sides.
:::

::: solution exr:spa-irrational
Suppose that $\sin 15^\circ = r$ is rational. Then $\sqrt6 - \sqrt2 = 4r$. Square both sides: $8 - 2\sqrt{12} = 16r^2$, that is, $8 - 4\sqrt3 = 16r^2$. So $\sqrt3 = \frac{8 - 16r^2}{4} = 2 - 4r^2$, which is rational. This is false, so $\sin 15^\circ$ is irrational.
:::

::: hint exr:spa-euclid
Join the centre to two neighbouring vertices of each polygon. The angles at the centre are $72^\circ$, $60^\circ$ and $36^\circ$. Use @exr:rtt-chord and @thm:spa-golden.
:::

::: solution exr:spa-euclid
(a) For the hexagon, the angle at the centre is $60^\circ$. The triangle with the legs 1 and the angle $60^\circ$ between them is equilateral, as in @ex:spa-hexagon, so $h = 1$. For the decagon, the angle at the centre is $36^\circ$. The triangle is a golden triangle with the legs 1, so $t = \frac{\sqrt5 - 1}{2}$ by @thm:spa-golden.

(b) For the pentagon, the angle at the centre is $72^\circ$. By @exr:rtt-chord, $p = 2 \sin 36^\circ$. With $\sin^2 36^\circ = \frac{10 - 2\sqrt5}{16}$ from Section 4, $p^2 = \frac{10 - 2\sqrt5}{4}$.

(c) $h^2 + t^2 = 1 + \frac{6 - 2\sqrt5}{4} = \frac{10 - 2\sqrt5}{4} = p^2$. By the converse of the theorem of Pythagoras (@thm:pyt-converse), a triangle with the sides $h$, $t$ and $p$ has a right angle opposite $p$. This is Proposition 10 of Book XIII of Euclid's Elements, where it serves to build the regular icosahedron.
:::
