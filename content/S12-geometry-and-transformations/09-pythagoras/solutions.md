---
title: Solutions
---

::: answer chk:pyth-squares
1. The hypotenuse is $PR$, opposite the right angle at $Q$. The legs are $PQ$ and $QR$.
2. The square around it has the side $1 + 3 = 4$ and the area 16. The four triangles each have the area $\frac{1}{2} \cdot 1 \cdot 3 = 1.5$, together 6. So the tilted square has the area $16 - 6 = 10$, and $10 = 1^2 + 3^2$.
3. The area is $1 + 1 = 2$, so the hypotenuse is $\sqrt{2}$. This agrees with @prop:irr-diagonal: the hypotenuse is the diagonal of a square with the side 1.
:::

::: answer chk:pyth-proof
1. The big square has the area $(2 + 5)^2 = 49$. The four triangles have the area $4 \cdot \frac{1}{2} \cdot 2 \cdot 5 = 20$. The inner square has the area $49 - 20 = 29$, and $29 = 2^2 + 5^2$.
2. A rhombus has four sides of the same length, but its area is less than $c^2$ when its angles are not right angles. The proof needs the area $c^2$, so it needs the right angles too.
3. $\sqrt{12^2 + 5^2} = \sqrt{144 + 25} = \sqrt{169} = 13$ cm.
:::

::: answer chk:pyth-finding
1. $\sqrt{49 + 576} = \sqrt{625} = 25$.
2. $\sqrt{169 - 144} = \sqrt{25} = 5$.
3. $\sqrt{1 + 9} = \sqrt{10} \approx 3.16$.
4. The side 13 is the longest side, so it is the hypotenuse. The squares of the legs 5 and 12 add up to the square of 13: $25 + 144 = 169$. The learner put the hypotenuse in the place of a leg, and $25 + 169 = 194$ is not 144.
:::

::: answer chk:pyth-converse
1. Yes. $9^2 + 40^2 = 81 + 1600 = 1681 = 41^2$, so by @thm:pyth-converse the angle opposite the side 41 is a right angle.
2. The longest side is 6. Since $4^2 + 5^2 = 41$ is more than $6^2 = 36$, the angle opposite the side 6 is acute. The other two angles are acute too, so the triangle is acute.
3. The learner is right that there is no right angle. But $13 < 16$, so the angle opposite the side 4 is obtuse by @thm:pyth-angle-test. The triangle is obtuse, not acute.
:::

::: answer chk:pyth-triples
1. Yes. $20^2 + 21^2 = 400 + 441 = 841 = 29^2$.
2. $b = \frac{169 - 1}{2} = 84$ and $c = 85$. Check: $169 + 7056 = 7225 = 85^2$.
3. The legs 1 and 3, because $1 + 9 = 10$. The spiral needs 9 triangles to get to $\sqrt{10}$, and this way needs only one. It saves 8 triangles.
4. No. By @prop:pyth-shortest, the shortest way from the tap to the fence is the perpendicular, 6 m. Every point of the fence is at least 6 m from the tap, and 6 m is more than 5 m.
:::

::: solution exr:pyth-name-sides
1. The hypotenuse is $KL$. The legs are $KM$ and $LM$.
2. The angle at $Z$ is $180^\circ - 35^\circ - 55^\circ = 90^\circ$. So the hypotenuse is $XY$, and the legs are $XZ$ and $YZ$.
3. The hypotenuse is $EF$. The legs are $DE$ and $DF$.
:::

::: solution exr:pyth-hypotenuse
1. $\sqrt{36 + 64} = \sqrt{100} = 10$.
2. $\sqrt{81 + 144} = \sqrt{225} = 15$.
3. $\sqrt{2} \approx 1.41$.
4. $\sqrt{4 + 25} = \sqrt{29} \approx 5.39$.
5. $\sqrt{0.09 + 0.16} = \sqrt{0.25} = 0.5$.
:::

::: solution exr:pyth-leg
1. $\sqrt{169 - 25} = \sqrt{144} = 12$.
2. $\sqrt{625 - 49} = \sqrt{576} = 24$.
3. $\sqrt{36 - 9} = \sqrt{27} \approx 5.20$.
4. $\sqrt{1 - 0.36} = \sqrt{0.64} = 0.8$.
:::

::: solution exr:pyth-sum-error
The first learner added the lengths. The theorem adds the squares, not the lengths (@pit:pyth-sum). Also $c < 5 + 12$ by the triangle inequality, so 17 cannot be right. The second learner subtracted, as if 12 were the hypotenuse. But the legs are 5 and 12, and the hypotenuse is the longest side. The correct answer is $c = \sqrt{25 + 144} = \sqrt{169} = 13$.
:::

::: solution exr:pyth-right-test
1. Yes: $64 + 225 = 289 = 17^2$. The right angle is between the sides 8 and 15.
2. No: $49 + 64 = 113$, and $11^2 = 121$.
3. Yes: $144 + 256 = 400 = 20^2$. The right angle is between the sides 12 and 16. This is 3, 4, 5 multiplied by 4.
4. Yes: $4 + 9 = 13 = (\sqrt{13})^2$. The right angle is between the sides 2 and 3.
5. No: $100 + 576 = 676 = 26^2$, and $25^2 = 625$. The triangle is acute.
:::

::: solution exr:pyth-kind
1. Acute: $25 + 49 = 74 > 64$.
2. Obtuse: $36 + 49 = 85 < 100$.
3. Right: $121 + 3600 = 3721 = 61^2$.
:::

::: solution exr:pyth-rectangles
1. $\sqrt{400 + 441} = \sqrt{841} = 29$ cm.
2. $7\sqrt{2} \approx 9.90$ m.
3. The diagonal of the door is $\sqrt{4 + 0.81} = \sqrt{4.81}$ m. Since $2.19^2 = 4.7961 < 4.81$, the diagonal is more than 2.19 m. So the board of 2.1 m goes through.
:::

::: solution exr:pyth-walk
The two parts of the walk are the legs of a right triangle. The straight line is $\sqrt{49 + 576} = \sqrt{625} = 25$ km. The walk is $7 + 24 = 31$ km, so the straight line is 6 km shorter.
:::

::: solution exr:pyth-grid
1. $\sqrt{9 + 1} = \sqrt{10} \approx 3.16$.
2. $\sqrt{4 + 4} = \sqrt{8} = 2\sqrt{2} \approx 2.83$.
3. $\sqrt{16 + 9} = 5$.
4. $\sqrt{144 + 25} = 13$.

The lengths in 3 and 4 are whole numbers.
:::

::: solution exr:pyth-isosceles
Call the triangle $ABC$ with $AB = AC = 10$ and $BC = 12$, and let $H$ be the foot of the height from $A$, with $AH = h$.

1. The triangles $AHB$ and $AHC$ have a right angle at $H$ and the hypotenuse 10. So $BH^2 = 100 - h^2 = CH^2$, and $BH = CH$ by @thm:sqr-one-root. The only point of the line $BC$ at the same distance from $B$ and from $C$ is the midpoint. So $BH = CH = 6$.
2. $h^2 = 100 - 36 = 64$, so $h = 8$. The area is $\frac{1}{2} \cdot 12 \cdot 8 = 48$.
:::

::: solution exr:pyth-equilateral
1. The foot of the height cuts the side into two halves of 1. So the height is $\sqrt{4 - 1} = \sqrt{3} \approx 1.73$.
2. The area is $\frac{1}{2} \cdot 2 \cdot \sqrt{3} = \sqrt{3} \approx 1.73$.
3. The height $h$ is a leg of a right triangle with the hypotenuse $s$ and the other leg $\frac{s}{2}$. So $h^2 = s^2 - \frac{s^2}{4} = \frac{3s^2}{4}$, and $h = \frac{\sqrt{3} \cdot s}{2}$ by @thm:sqr-product.
:::

::: solution exr:pyth-rhombus
The diagonals cut the rhombus into four right triangles with the legs 3 cm and 4 cm. Each side is a hypotenuse: $\sqrt{9 + 16} = 5$ cm. The perimeter is $4 \cdot 5 = 20$ cm.
:::

::: solution exr:pyth-box
1. $\sqrt{9 + 16} = 5$ dm.
2. The legs are the diagonal of the floor, 5 dm, and the vertical edge, 12 dm. The stick is $\sqrt{25 + 144} = \sqrt{169} = 13$ dm.
:::

::: solution exr:pyth-even-rule
1. $(b + 2)^2 = b^2 + 4b + 4$. So $a^2 + b^2 = (b + 2)^2$ exactly when $a^2 = 4b + 4$.
2. Write $a = 2m$. Then $\frac{a^2}{4} = m^2$, so $b = m^2 - 1$ is a whole number, and $b \ge 3$ because $m \ge 2$. Also $4b + 4 = a^2$, so by part 1 the numbers $a$, $b$, $b + 2$ are a triple.
3. The table:

| $a$ | 4 | 6 | 8 | 10 | 12 |
| --- | --- | --- | --- | --- | --- |
| $b$ | 3 | 8 | 15 | 24 | 35 |
| $b + 2$ | 5 | 10 | 17 | 26 | 37 |

The triple 6, 8, 10 is 3, 4, 5 multiplied by 2, and 10, 24, 26 is 5, 12, 13 multiplied by 2. The triples 4, 3, 5 and 8, 15, 17 and 12, 35, 37 are not multiples of a smaller triple.
:::

::: hint exr:pyth-trapezoid
For part 1, use the theorem in the triangles $GDF$ and $FEK$. For part 2, show that the angle $EFK$ is equal to the angle $DGF$, and use the angle sum of the triangle $GDF$.
:::

::: solution exr:pyth-trapezoid
1. The triangle $GDF$ has a right angle at $D$ and the legs $DF = a$ and $DG = b$. So $GF^2 = a^2 + b^2 = c^2$, and $GF = c$. In the same way, the triangle $FEK$ has the legs $FE = b$ and $EK = a$, so $FK = c$.
2. The triangles $GDF$ and $FEK$ have the same three sides $a$, $b$ and $c$, so they are congruent by @thm:cng-sss. The angle $DGF$ is opposite the side $a$ in the first triangle, and the angle $EFK$ is opposite the side $a$ in the second. So these angles are equal. In the triangle $GDF$, the angles $DFG$ and $DGF$ add up to $90^\circ$. So the angles $DFG$ and $EFK$ add up to $90^\circ$. The points $D$, $F$, $E$ are on a line, so the angle $GFK$ is $180^\circ - 90^\circ = 90^\circ$.
3. The area of the trapezoid is $\frac{1}{2}(a + b)(a + b) = \frac{1}{2}(a + b)^2$. It is also the sum of the areas of three right triangles: $\frac{1}{2}ab + \frac{1}{2}ab + \frac{1}{2}c^2$. So $\frac{1}{2}(a^2 + 2ab + b^2) = ab + \frac{1}{2}c^2$. Multiply by 2 and subtract $2ab$: $a^2 + b^2 = c^2$.
:::

::: hint exr:pyth-odd-legs
Write an odd number as $2k + 1$, and find the remainder of its square when you divide by 4. Do the same for an even number $2j$.
:::

::: solution exr:pyth-odd-legs
Suppose that $a$ and $b$ are both odd. The square of an odd number is $(2k + 1)^2 = 4k^2 + 4k + 1 = 4(k^2 + k) + 1$, so it has the remainder 1 when you divide by 4. So $c^2 = a^2 + b^2$ has the remainder 2. Then $c^2$ is even, so $c$ is even (@prop:irr-odd-square). Write $c = 2j$. Then $c^2 = 4j^2$ has the remainder 0, not 2. This is impossible. So $a$ and $b$ are not both odd.
:::

::: hint exr:pyth-bamboo
Let $x$ be the height of the break. The broken part has the length $10 - x$, and it is the hypotenuse of a right triangle with the legs $x$ and 3.
:::

::: solution exr:pyth-bamboo
By the theorem, $x^2 + 3^2 = (10 - x)^2 = 100 - 20x + x^2$. Subtract $x^2$ from both sides: $9 = 100 - 20x$, so $20x = 91$ and $x = 4.55$. The bamboo broke at the height 4.55 chi. Check: $4.55^2 + 9 = 29.7025 = 5.45^2$.
:::
