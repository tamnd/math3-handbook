---
title: Solutions
---

## Check yourself

::: answer chk:pyt-similar
1. The hypotenuse is $\sqrt{36 + 64} = 10$ cm. The height is $6 \cdot 8 / 10 = 4.8$ cm, since $ab = ch$. The pieces are $36 / 10 = 3.6$ cm next to the leg 6 and $64 / 10 = 6.4$ cm next to the leg 8.
2. $h^2 = 1 \cdot 4 = 4$, so $h = 2$ cm.
3. By @lem:pyt-foot-between: the angles at the ends of the hypotenuse are acute, and a foot outside would give a triangle with a right angle and an obtuse angle.
:::

::: answer chk:pyt-euclid
1. $\triangle NBA$. The quarter turn about $B$ that takes $C$ to $N$ takes $D$ to $A$.
2. $AB = 13$ cm. The rectangle $AHLE$ next to $A$ has the area of the square on $CA$, 144 cm², and $HBDL$ has 25 cm². Since $AE = 13$, $AH = 144 / 13 \approx 11.08$ cm.
3. Fact 4, the area of a triangle with the base $AG$ and the height $AC$, and @cor:pgm-parallel-segments for the height. Fact 3 gives the area $b^2$ of the square.
:::

::: answer chk:pyt-garfield
1. As a trapezoid: $\tfrac12 (3 + 4) \cdot 7 = 24.5$. As three triangles: $6 + 6 + \tfrac12 \cdot 25 = 24.5$.
2. The sides $PU$ and $QV$ are both perpendicular to $PQ$, so they are parallel (@thm:pll-alternate-parallel).
3. The area of a trapezoid.
:::

::: answer chk:pyt-converse
1. $64 + 225 = 289 = 17^2$: right. $36 + 81 = 117 \ne 121$: not right. $2.25 + 4 = 6.25 = 2.5^2$: right. $1 + 1 = 2$: right.
2. $36 < 16 + 25 = 41$: acute. $49 > 41$: obtuse.
3. In row 2, to pass from $DE^2 = a^2 + b^2$ to $DE^2 = c^2$.
:::

::: answer chk:pyt-special
1. $s\sqrt2 = 10$, so $s = 10 / \sqrt2 = 5\sqrt2 \approx 7.07$ cm.
2. The hypotenuse is 14 cm, and the other leg is $7\sqrt3 \approx 12.12$ cm.
3. $(35, 12, 37)$. It is primitive: 37 is a prime and does not divide 35 or 12.
:::

::: answer chk:pyt-distance
1. $\sqrt{6^2 + 8^2} = 10$.
2. The sides squared are $25$, $1 + 4 = 5$ and $16 + 4 = 20$. Since $5 + 20 = 25$, the triangle is right, with the right angle at $(1, 2)$.
3. $\sqrt{1 + 1 + 1} = \sqrt3 \approx 1.73$ m.
:::

## Exercises

::: solution exr:pyt-missing-side
(a) $c = \sqrt{81 + 144} = 15$. (b) $b = \sqrt{289 - 64} = 15$. (c) $c = \sqrt5 \approx 2.24$. (d) $a = \sqrt{100 - 36} = 8$. (e) $c = \sqrt{50} = 5\sqrt2 \approx 7.07$.
:::

::: solution exr:pyt-altitude-numbers
$AB = 20$. By @thm:pyt-altitude, $CH^2 = 4 \cdot 16 = 64$, so $CH = 8$. $AC^2 = AH \cdot AB = 80$, so $AC = 4\sqrt5 \approx 8.94$. $BC^2 = HB \cdot AB = 320$, so $BC = 8\sqrt5 \approx 17.89$. Check: $80 + 320 = 400 = 20^2$.
:::

::: solution exr:pyt-euclid-rectangles
$AB = \sqrt{64 + 225} = 17$ cm. By @thm:pyt-euclid, the rectangle $AHLE$ next to $A$ has the area of the square on $CA$, 225 cm², and $HBDL$ has the area of the square on $BC$, 64 cm². Both rectangles have the side 17 cm, so $AH = 225 / 17 \approx 13.24$ cm and $HB = 64 / 17 \approx 3.76$ cm. Their sum is $289 / 17 = 17$ cm.
:::

::: solution exr:pyt-classify
In each case we compare the square of the largest side with the sum of the other two squares (@thm:pyt-acute-obtuse).

(a) $81 + 144 = 225$: right. (b) $36 + 49 = 85 < 100$: obtuse. (c) $100 + 576 = 676$: right. (d) $25 + 36 = 61 > 49$: acute. (e) $4 + 5 = 9$: right. (f) $0.49 + 5.76 = 6.25$: right.
:::

::: solution exr:pyt-special-numbers
(a) Each leg is $10 / \sqrt2 = 5\sqrt2 \approx 7.07$ cm.

(b) With the notation of @prop:pyt-special, $s\sqrt3 = 6$, so $s = 6 / \sqrt3 = 2\sqrt3 \approx 3.46$ cm. The hypotenuse is $2s = 4\sqrt3 \approx 6.93$ cm.

(c) The height is $\tfrac{\sqrt3}{2} \cdot 8 = 4\sqrt3 \approx 6.93$ cm, and the area is $\tfrac12 \cdot 8 \cdot 4\sqrt3 = 16\sqrt3 \approx 27.7$ cm².
:::

::: solution exr:pyt-distance-points
(a) $\sqrt{5^2 + 12^2} = 13$ and $\sqrt{3^2 + 4^2} = 5$.

(b) The squares of the sides are $2^2 + 4^2 = 20$ for $(1, 0)$ to $(3, 4)$, $4^2 + 2^2 = 20$ for $(1, 0)$ to $(-3, 2)$, and $6^2 + 2^2 = 40$ for $(3, 4)$ to $(-3, 2)$. Since $20 + 20 = 40$, the triangle has a right angle at $(1, 0)$, by @thm:pyt-converse. It is also isosceles.

(c) A point $(x, y)$ is on the circle when $x^2 + y^2 = 25$. This holds for $(5, 0)$, $(3, 4)$ and $(-3, -4)$, but not for $(4, 4)$, where $x^2 + y^2 = 32$.
:::

::: solution exr:pyt-triples-table
$(5, 1)$ gives $(24, 10, 26)$, $(5, 3)$ gives $(16, 30, 34)$, $(6, 5)$ gives $(11, 60, 61)$, and $(7, 2)$ gives $(45, 28, 53)$. Check: $45^2 + 28^2 = 2025 + 784 = 2809 = 53^2$. The first two have the common factor 2, since $m$ and $n$ are both odd. The last two are primitive: 61 and 53 are primes and do not divide the other numbers.
:::

::: solution exr:pyt-screen
Let the sides be $16k$ and $9k$. Then $(256 + 81) k^2 = 140^2$, so $k = 140 / \sqrt{337} \approx 7.626$ cm. The width is about 122.0 cm and the height about 68.6 cm. The second screen is similar to the first, with twice the area, so the ratio of similarity is $\sqrt2$ (@thm:smr-area-ratio). Its size is $140\sqrt2 \approx 198$ cm.
:::

::: solution exr:pyt-ladder
(a) $\sqrt{5^2 - 1.4^2} = \sqrt{25 - 1.96} = \sqrt{23.04} = 4.8$ m.

(b) Now the foot is 2 m from the wall, and the top is at $\sqrt{25 - 4} = \sqrt{21} \approx 4.58$ m. The top slides down about 0.22 m, much less than 0.6 m. The changes of the two legs are not equal, because the sum of their squares stays the same, not their sum.
:::

::: solution exr:pyt-rhombus
A rhombus is a parallelogram, so its diagonals bisect each other (@thm:pgm-properties), and they are perpendicular (@thm:pgm-rectangle-rhombus). They cut it into four right triangles with the legs 5 cm and 12 cm. So the side is $\sqrt{25 + 144} = 13$ cm, and the area is $4 \cdot \tfrac12 \cdot 5 \cdot 12 = 120$ cm², which is half the product of the diagonals.
:::

::: solution exr:pyt-isosceles-height
(a) The height from the apex meets the base at its midpoint (@prop:iso-apex-line). It cuts the triangle into two right triangles with the hypotenuse 13 and the leg 5, so the height is 12 and the area is $\tfrac12 \cdot 10 \cdot 12 = 60$.

(b) The area is also half a leg times the height to it: $\tfrac12 \cdot 13 \cdot h = 60$, so $h = 120 / 13 \approx 9.23$.

(c) The largest angles are opposite the sides 13: $169 < 169 + 100$, so they are acute. The apex angle is opposite the side 10: $100 < 169 + 169$, so it is acute. The triangle is acute.
:::

::: solution exr:pyt-rhs-again
Let $ABC$ and $DEF$ have right angles at $C$ and $F$, with $AB = DE$ and $AC = DF$. By the theorem of Pythagoras, $BC^2 = AB^2 - AC^2 = DE^2 - DF^2 = EF^2$, so $BC = EF$. Then SSS (@thm:cgr-sss) gives $\triangle ABC \cong \triangle DEF$. The proof is not circular, because the proof of @thm:pyt-similar does not use RHS. It uses the angle sum, the test AA and the intercept theorem, and their proofs in Chapters 3, 5 and 6 do not use RHS either.
:::

::: solution exr:pyt-thirty-converse
Let $ABC$ have a right angle at $C$ and $BC = \tfrac12 AB$. As in the proof of @prop:pyt-special, choose $D$ on the ray opposite to $CB$ with $CD = CB$. By SAS, $\triangle ACB \cong \triangle ACD$, so $AD = AB$. Also $BD = 2BC = AB$. So the triangle $ABD$ is equilateral, and $\angle B = 60^\circ$ (@cor:pll-angle-facts). The acute angles of $ABC$ add up to $90^\circ$, so $\angle A = 30^\circ$, and this is the angle opposite $BC$.
:::

::: solution exr:pyt-rearrange
In both figures four copies of the triangle lie in the square with the side $a + b$, without overlap. So the uncovered parts have the same area, $(a + b)^2 - 2ab$. In @fig:pyt-garfield (b) the uncovered part is a square with the side $c$, and in the new figure it is a square with the side $a$ and a square with the side $b$. So $c^2 = a^2 + b^2$. The picture does not show that the uncovered part of @fig:pyt-garfield (b) is a square: its four angles are right angles because the two acute angles of the triangle add up to $90^\circ$ (@pit:pyt-picture-proof).
:::

::: solution exr:pyt-midpoint-hypotenuse
The midpoint is $M = (\tfrac{b}{2}, \tfrac{a}{2})$. By @cor:pyt-distance,
$$ MA^2 = \left(\tfrac{b}{2}\right)^2 + \left(\tfrac{a}{2}\right)^2, \quad MB^2 = \left(\tfrac{b}{2}\right)^2 + \left(\tfrac{a}{2}\right)^2, \quad MC^2 = \left(\tfrac{b}{2}\right)^2 + \left(\tfrac{a}{2}\right)^2 . $$
So $MA = MB = MC = \tfrac12 \sqrt{a^2 + b^2} = \tfrac{c}{2}$. The circle with the diameter $AB$ has the centre $M$ and the radius $\tfrac{c}{2}$, so it passes through $C$: the vertex of the right angle lies on the circle with the hypotenuse as diameter.
:::

::: solution exr:pyt-acute-range
(a) By the triangle inequality (@thm:iso-triangle-inequality), $12 - 5 < x < 12 + 5$, so $x$ is one of $8, 9, \ldots, 16$.

(b) If $x \le 12$, the largest side is 12, and the angle opposite it is acute when $144 < 25 + x^2$, that is $x^2 > 119$, so for $x = 11$ and $x = 12$. It is never right, since 119 is not a square. If $x \ge 13$, the largest side is $x$, and we compare $x^2$ with $169$: right for $x = 13$, obtuse for $x = 14$, 15 and 16. So the triangle is right for $x = 13$, acute for $x = 11$ and 12, and obtuse for $x = 8$, 9, 10, 14, 15 and 16.
:::

::: hint exr:pyt-bhaskara
Each side of the small square is a piece of a long leg $b$ from which a short leg $a$ of the next triangle has been cut off. For the angles of the small square, use the right angles of the triangles.
:::

::: solution exr:pyt-bhaskara
(a) Along the long leg of each triangle lies the short leg of the next one, starting at the same vertex of the big square, since the angles at that vertex add up to $90^\circ$. The rest of the long leg, of the length $b - a$, is a side of the small square. Its angles are right angles, because each is vertical or supplementary to a right angle of a triangle.

(b) $c^2 = 2ab + b^2 - 2ab + a^2 = a^2 + b^2$.

(c) The small square shrinks to a point, and the four triangles fill the big square. Then $c^2 = 2a^2$, which is @prop:pyt-special (a).
:::

::: hint exr:pyt-parallelogram-law
For (a), put $A = (0, 0)$, $B = (p, 0)$ and $D = (q, r)$. For (b), extend the median beyond the midpoint by its own length.
:::

::: solution exr:pyt-parallelogram-law
(a) With $A = (0, 0)$, $B = (p, 0)$ and $D = (q, r)$, the fourth vertex is $C = (p + q, r)$. By @cor:pyt-distance,
$$ AC^2 + BD^2 = (p + q)^2 + r^2 + (q - p)^2 + r^2 = 2p^2 + 2q^2 + 2r^2 . $$
Here $AB^2 = p^2$ and $BC^2 = AD^2 = q^2 + r^2$, so the sum is $2AB^2 + 2BC^2$.

(b) Let the triangle be $PQR$ with $PQ = c$, $QR = a$, $RP = b$, and let $M$ be the midpoint of $PQ$, so $RM = m$. Choose $S$ on the ray opposite to $MR$ with $MS = MR$. The diagonals $PQ$ and $RS$ of $PRQS$ bisect each other, so it is a parallelogram (@thm:pgm-tests), with the sides $a$ and $b$ and the diagonals $c$ and $2m$. By (a), $c^2 + 4m^2 = 2a^2 + 2b^2$.
:::

::: hint exr:pyt-flag
Put the rectangle on axes: $A = (0, 0)$, $B = (w, 0)$, $C = (w, h)$, $D = (0, h)$, and $P = (x, y)$.
:::

::: solution exr:pyt-flag
By @cor:pyt-distance,
$$ PA^2 + PC^2 = x^2 + y^2 + (x - w)^2 + (y - h)^2, \qquad PB^2 + PD^2 = (x - w)^2 + y^2 + x^2 + (y - h)^2 . $$
The two sums have the same four terms.
:::

::: hint exr:pyt-perp-diagonals
The diagonals cut the quadrilateral into four right triangles with the common vertex $O$.
:::

::: solution exr:pyt-perp-diagonals
The triangles $AOB$, $BOC$, $COD$ and $DOA$ have right angles at $O$. By the theorem of Pythagoras, $AB^2 = OA^2 + OB^2$, $BC^2 = OB^2 + OC^2$, $CD^2 = OC^2 + OD^2$ and $DA^2 = OD^2 + OA^2$. So
$$ AB^2 + CD^2 = OA^2 + OB^2 + OC^2 + OD^2 = BC^2 + DA^2 . $$
:::

::: hint exr:pyt-lunes
A semicircle on a segment of the length $s$ has the area $\tfrac{\pi}{8} s^2$. For (b), compute the area of the figure made of the triangle and the two small semicircles in two ways.
:::

::: solution exr:pyt-lunes
(a) The semicircles have the areas $\tfrac{\pi}{8} a^2$, $\tfrac{\pi}{8} b^2$ and $\tfrac{\pi}{8} c^2$, and $\tfrac{\pi}{8} a^2 + \tfrac{\pi}{8} b^2 = \tfrac{\pi}{8} c^2$ by the theorem of Pythagoras.

(b) Let $T$ be the area of the triangle and $L$ the area of the two lunes. The triangle with the two small semicircles is the same figure as the large semicircle with the two lunes. So $T + \tfrac{\pi}{8} a^2 + \tfrac{\pi}{8} b^2 = \tfrac{\pi}{8} c^2 + L$, and by (a), $L = T$. Hippocrates of Chios, in the fifth century BC, found the area of one such lune for the isosceles right triangle, the first exact area of a region bounded by arcs of circles [@oconnor1999hc]. Ibn al-Haytham, about AD 1000, wrote on the areas of such lunes, and the statement for every right triangle is often credited to him [@oconnor1999ah].
:::

::: hint exr:pyt-even-leg
For (b), if $x$ and $y$ are both odd, what is the remainder of $x^2 + y^2$ when divided by 4?
:::

::: solution exr:pyt-even-leg
(a) $(2k + 1)^2 = 4(k^2 + k) + 1$ and $(2k)^2 = 4k^2$.

(b) If $x$ and $y$ are both odd, $x^2 + y^2$ leaves the remainder 2 when divided by 4. No square does, by (a). So $x$ or $y$ is even.

(c) If $x$ and $y$ are both even, then $z^2$ is even, so $z$ is even, and 2 is a common factor. In a primitive triple this cannot happen, so by (b) exactly one of $x$ and $y$ is even. Then $z^2 = x^2 + y^2$ leaves the remainder 1, so $z$ is odd.
:::

::: hint exr:pyt-spider
There are three ways to unfold two faces into one rectangle, according to the edge the path crosses. In each, the path is the diagonal of a rectangle.
:::

::: solution exr:pyt-spider
The path crosses from one face to an adjacent face. Unfold the two faces into one rectangle; the shortest path is its diagonal. The three possible rectangles are $6 \times (4 + 3)$, $4 \times (6 + 3)$ and $3 \times (6 + 4)$, with the diagonals $\sqrt{36 + 49} = \sqrt{85} \approx 9.22$ m, $\sqrt{16 + 81} = \sqrt{97} \approx 9.85$ m and $\sqrt{9 + 100} = \sqrt{109} \approx 10.44$ m. The shortest path is about 9.22 m: across the floor and up the long wall. The space diagonal is $\sqrt{36 + 16 + 9} = \sqrt{61} \approx 7.81$ m.
:::

::: hint exr:pyt-all-triples
Write $y^2 = (z - x)(z + x)$. Show that $z - x$ and $z + x$ are even, and that $\tfrac{z + x}{2}$ and $\tfrac{z - x}{2}$ have no common factor. Their product is the square $(\tfrac{y}{2})^2$, so each of them is a square: $\tfrac{z + x}{2} = m^2$ and $\tfrac{z - x}{2} = n^2$.
:::
