---
title: Special triangles and whole-number triangles
---

Two right triangles come up again and again: half a square and half an equilateral triangle. Their sides follow from the theorem of Pythagoras, and their angles from earlier chapters. After them, this section asks which right triangles have whole-number sides.

## Half a square and half an equilateral triangle

The two triangles are shown in @fig:pyt-special.

::: proposition prop:pyt-special (The two special triangles)
(a) In a right triangle with the angles $45^\circ$, $45^\circ$ and $90^\circ$ and the legs $s$, the hypotenuse is $s\sqrt2$.

(b) In a right triangle with the angles $30^\circ$, $60^\circ$ and $90^\circ$ and the hypotenuse $2s$, the leg opposite the angle $30^\circ$ is $s$, and the leg opposite the angle $60^\circ$ is $s\sqrt3$.
:::

::: figure fig:pyt-special {fig=s16-pyt-special width=0.85}
(a) The diagonal cuts a square with the side $s$ into two triangles with the angles $45^\circ$, $45^\circ$ and $90^\circ$. (b) The triangle $ABC$ with the angles $30^\circ$ at $A$ and $60^\circ$ at $B$, and its mirror image $ACD$. Together they make the equilateral triangle $ABD$.
:::

::: proof
(a) The two acute angles are equal, so the legs are equal (@thm:iso-converse), and both are $s$. By the theorem of Pythagoras the hypotenuse $c$ has $c^2 = s^2 + s^2 = 2s^2$, so $c = s\sqrt2$.

(b) Let the right angle be at $C$, with $\angle A = 30^\circ$ and $\angle B = 60^\circ$, and $AB = 2s$. On the ray opposite to $CB$ choose the point $D$ with $CD = CB$, as in @fig:pyt-special (b). The triangles $ACB$ and $ACD$ have the common side $AC$, the equal sides $CB = CD$ and right angles at $C$, so they are congruent by SAS. So $AD = AB$, $\angle D = \angle B = 60^\circ$ and $\angle CAD = \angle CAB = 30^\circ$. The triangle $ABD$ has the angles $60^\circ$ at $A$, $B$ and $D$, so it is equilateral (@cor:iso-equilateral), and $BD = AB = 2s$. Since $C$ is the midpoint of $BD$, $BC = s$. Finally $AC^2 = (2s)^2 - s^2 = 3s^2$, so $AC = s\sqrt3$.
:::

So the sides of the first triangle are in the ratio $1 : 1 : \sqrt2$, and those of the second in the ratio $1 : \sqrt3 : 2$. By @thm:smr-aa every triangle with these angles is similar to these ones, so the ratios hold for all of them.

::: example ex:pyt-equilateral (The height and the area of an equilateral triangle)
An equilateral triangle with the side $t$ has the height $\tfrac{\sqrt3}{2} t$. The height cuts it into two triangles with the angles $30^\circ$, $60^\circ$ and $90^\circ$ and the hypotenuse $t$ (@prop:iso-apex-line), so we use @prop:pyt-special (b) with $2s = t$. Its area is $\tfrac12 \cdot t \cdot \tfrac{\sqrt3}{2} t = \tfrac{\sqrt3}{4} t^2$. For $t = 10$ cm, the height is about 8.66 cm and the area is about 43.3 cm².
:::

::: pitfall pit:pyt-half-angle (Half the angle is not half the side)
In @prop:pyt-special (b), the leg opposite $30^\circ$ is half the hypotenuse. It does not follow that the leg opposite $15^\circ$ is a quarter of the hypotenuse, or that the leg opposite $60^\circ$ is twice the leg opposite $30^\circ$. It is $\sqrt3 \approx 1.73$ times as long. Lengths are not proportional to angles. Chapter 4 made the same point after @thm:iso-larger-side.
:::

## Pythagorean triples

The triangle with the sides 3, 4 and 5 has whole-number sides. So does the triangle with 5, 12 and 13. Three positive whole numbers $x$, $y$, $z$ with $x^2 + y^2 = z^2$ are called a Pythagorean triple. By @thm:pyt-converse, each triple gives a right triangle, and the rope of the opening works for every triple. If $(x, y, z)$ is a triple, so is $(kx, ky, kz)$ for each whole number $k \ge 1$, because $(kx)^2 + (ky)^2 = k^2 (x^2 + y^2) = (kz)^2$. So the triples $(6, 8, 10)$ and $(9, 12, 15)$ are not new. A triple whose three numbers have no common factor larger than 1 is called primitive. Euclid gives a rule that makes triples, in Book X of the *Elements* [@heath1908].

::: proposition prop:pyt-euclid-formula (Euclid's formula)
For whole numbers $m > n \ge 1$, the numbers
$$ x = m^2 - n^2, \qquad y = 2mn, \qquad z = m^2 + n^2 $$
form a Pythagorean triple.
:::

::: proof
The numbers are whole and positive, because $m > n$. We expand:
$$ x^2 + y^2 = m^4 - 2m^2n^2 + n^4 + 4m^2n^2 = m^4 + 2m^2n^2 + n^4 = (m^2 + n^2)^2 = z^2 . $$
:::

| $m$ | $n$ | $m^2 - n^2$ | $2mn$ | $m^2 + n^2$ |
| --- | --- | --- | --- | --- |
| 2 | 1 | 3 | 4 | 5 |
| 3 | 2 | 5 | 12 | 13 |
| 4 | 1 | 15 | 8 | 17 |
| 4 | 3 | 7 | 24 | 25 |
| 5 | 2 | 21 | 20 | 29 |
| 5 | 4 | 9 | 40 | 41 |
| 3 | 1 | 8 | 6 | 10 |

The last row is $2 \cdot (4, 3, 5)$, not primitive: when $m$ and $n$ are both odd, all three numbers are even. The converse of the proposition is also true. Each primitive triple with $y$ even comes from Euclid's formula with $m$ and $n$ without a common factor and not both odd. @exr:pyt-all-triples outlines the proof, which belongs to the theory of numbers more than to geometry.

::: example ex:pyt-triple-leg (A triple with a given leg)
Is there a right triangle with whole-number sides and one leg 20? Euclid's formula with $2mn = 20$, that is $mn = 10$, gives $(m, n) = (5, 2)$ or $(10, 1)$, and the triples $(21, 20, 29)$ and $(99, 20, 101)$. With $m^2 - n^2 = 20$ we get $(m, n) = (6, 4)$ and the triple $(20, 48, 52)$, which is $4 \cdot (5, 12, 13)$. The formula does not give every triple: $5 \cdot (3, 4, 5) = (15, 20, 25)$ also has the leg 20. It is 5 times the triple $(3, 4, 5)$, which the formula gives.
:::

::: check chk:pyt-special
1. A square has the diagonal 10 cm. Find its side.
2. In a triangle with the angles $30^\circ$, $60^\circ$ and $90^\circ$, the shortest side is 7 cm. Find the other two sides.
3. Find the triple from Euclid's formula with $m = 6$ and $n = 1$. Is it primitive?
:::
