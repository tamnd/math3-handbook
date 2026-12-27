---
title: Solutions
---

## Check yourself

::: answer chk:law-obtuse
1. $\sin 135^\circ = \sin 45^\circ = \frac{\sqrt2}{2}$ and $\cos 150^\circ = -\cos 30^\circ = -\frac{\sqrt3}{2}$.
2. $\sin 155^\circ = \sin 25^\circ \approx 0.4226$ and $\cos 155^\circ = -\cos 25^\circ \approx -0.9063$.
3. $\sin \theta = \frac{\sqrt2}{2}$ for $\theta = 45^\circ$ and $\theta = 135^\circ$. $\cos \theta = -\frac12$ only for $\theta = 120^\circ$.
:::

::: answer chk:law-sines
1. The area is $\frac12 \cdot 6 \cdot 9 \sin 150^\circ = 27 \cdot \frac12 = 13.5$.
2. $B = 180^\circ - 35^\circ - 100^\circ = 45^\circ$, so $b = \frac{10 \sin 45^\circ}{\sin 35^\circ} \approx 12.33$.
3. By @thm:law-sines-circle the sides are $2R \sin 30^\circ = 5$, $2R \sin 60^\circ = 5\sqrt3$ and $2R \sin 90^\circ = 10$.
:::

::: answer chk:law-cosines
1. $a^2 = 25 + 64 - 80 \cos 60^\circ = 49$, so $a = 7$.
2. The largest angle is opposite the side 13: $\cos C = \frac{49 + 64 - 169}{112} = -\frac12$, so $C = 120^\circ$.
3. $11^2 = 121 > 6^2 + 9^2 = 117$, so the angle opposite 11 has a negative cosine, and the triangle is obtuse.
:::

::: answer chk:law-solving
1. $h = 10 \sin 50^\circ \approx 7.66$. For $a = 8$, $h < a < b$, so there are two triangles. For $a = 7$, $a < h$, so there is none.
2. $\cos A = \frac{64 + 81 - 49}{144} = \frac23$, so $A \approx 48.19^\circ$. $\cos B = \frac{81 + 49 - 64}{126} = \frac{11}{21}$, so $B \approx 58.41^\circ$. Then $C \approx 73.40^\circ$.
3. Here $A$ is obtuse and $a > b$, so there is one triangle. $\sin B = \frac{10 \sin 120^\circ}{14} \approx 0.6186$, and $B$ is acute, so $B \approx 38.21^\circ$. Then $C \approx 21.79^\circ$ and $c = \frac{14 \sin C}{\sin 120^\circ} \approx 6.00$. The law of cosines confirms $c = 6$: $196 = 100 + 36 + 60$.
:::

## Exercises

::: solution exr:law-supplement
(a) $\sin 160^\circ = \sin 20^\circ \approx 0.3420$, $\cos 160^\circ = -\cos 20^\circ \approx -0.9397$, and $\tan 160^\circ \approx \frac{0.3420}{-0.9397} \approx -0.3640$.

(b) The sine is $\frac{\sqrt3}{2}$ for $60^\circ$ and $120^\circ$. The cosine is $-\frac{\sqrt2}{2}$ for $135^\circ$ only.
:::

::: solution exr:law-area-one
The area is $\frac12 \cdot 8 \cdot 11 \sin 140^\circ = 44 \sin 40^\circ \approx 28.28$.
:::

::: solution exr:law-aas
$C = 180^\circ - 48^\circ - 75^\circ = 57^\circ$. Then $b = \frac{9 \sin 75^\circ}{\sin 48^\circ} \approx 11.70$ and $c = \frac{9 \sin 57^\circ}{\sin 48^\circ} \approx 10.16$.
:::

::: solution exr:law-sas-exact
$a^2 = 9 + 64 - 48 \cos 60^\circ = 73 - 24 = 49$, so $a = 7$. The triangle with the sides 5, 7 and 8 of @chk:law-cosines also has the angle $60^\circ$ opposite the side 7.
:::

::: solution exr:law-sss-exact
The largest angle is opposite the side 7: $\cos C = \frac{9 + 25 - 49}{30} = -\frac12$, so $C = 120^\circ$.
:::

::: solution exr:law-type
Compare the square of the longest side with the sum of the other two squares. (a) $81 < 36 + 49 = 85$: acute. (b) $169 = 25 + 144$: right. (c) $64 > 16 + 36 = 52$: obtuse.
:::

::: solution exr:law-tree
The angle at $T$ is $180^\circ - 62^\circ - 48^\circ = 70^\circ$. The side $AT$ is opposite $B$, so $AT = \frac{150 \sin 48^\circ}{\sin 70^\circ} \approx 118.63$ m. The width is $AT \sin 62^\circ \approx 104.74$ m.
:::

::: solution exr:law-across
$AB^2 = 420^2 + 380^2 - 2 \cdot 420 \cdot 380 \cos 65^\circ \approx 185900$, so $AB \approx 431.2$ m.
:::

::: solution exr:law-circumradius
Let $c = 9$. Then $\cos C = \frac{49 + 64 - 81}{112} = \frac27$, and $\sin C = \sqrt{1 - \frac{4}{49}} = \frac{3\sqrt5}{7}$. By @thm:law-sines-circle,
$$ R = \frac{c}{2 \sin C} = \frac{9 \cdot 7}{6\sqrt5} = \frac{21}{2\sqrt5} = \frac{21\sqrt5}{10} \approx 4.70 . $$
:::

::: solution exr:law-count
Here $h = 12 \sin 40^\circ \approx 7.71$. (a) $a = 7 < h$: none. (b) $h < 9 < 12$: two. (c) $15 \ge 12$: one. (d) $A$ is obtuse and $a = 4 \le 5 = b$: none.
:::

::: solution exr:law-parallelogram
The two angles of the parallelogram are $60^\circ$ and $120^\circ$. Each diagonal is the third side of a triangle with the sides 6 and 10. So the diagonals are $\sqrt{36 + 100 - 120 \cos 60^\circ} = \sqrt{76} \approx 8.72$ and $\sqrt{36 + 100 - 120 \cos 120^\circ} = \sqrt{196} = 14$.
:::

::: solution exr:law-ships
After 2 hours the ships are 36 km and 48 km from the port. The angle between their courses is $155^\circ - 40^\circ = 115^\circ$. So their distance is $\sqrt{36^2 + 48^2 - 2 \cdot 36 \cdot 48 \cos 115^\circ} \approx 71.14$ km.
:::

::: solution exr:law-area-angles
By the law of sines, $b = \frac{a \sin B}{\sin A}$. Put this into the area $\frac12 ab \sin C$ of @prop:law-area:
$$ \frac12 a \cdot \frac{a \sin B}{\sin A} \cdot \sin C = \frac{a^2 \sin B \sin C}{2 \sin A} . $$
:::

::: solution exr:law-projection
By @cor:law-cos-angle,
$$ b \cos C + c \cos B = \frac{a^2 + b^2 - c^2}{2a} + \frac{c^2 + a^2 - b^2}{2a} = \frac{2a^2}{2a} = a . $$
When $B$ and $C$ are acute, the foot $H$ of the height from $A$ lies between $B$ and $C$. Then $CH = b \cos C$ and $HB = c \cos B$, and their sum is $a$.
:::

::: hint exr:law-heron
Write $1 - \cos C = \frac{2ab - a^2 - b^2 + c^2}{2ab} = \frac{c^2 - (a - b)^2}{2ab}$, and find $1 + \cos C$ in the same way. Then factor each difference of two squares.
:::

::: solution exr:law-heron
(a) By @cor:law-cos-angle,
$$ \begin{gathered} 1 - \cos C = \frac{c^2 - (a - b)^2}{2ab} = \frac{(c - a + b)(c + a - b)}{2ab}, \\ 1 + \cos C = \frac{(a + b)^2 - c^2}{2ab} = \frac{(a + b - c)(a + b + c)}{2ab} . \end{gathered} $$
The area is $\frac12 ab \sin C$, so $16 \cdot (\text{area})^2 = 4a^2b^2 \sin^2 C = 4a^2b^2 (1 - \cos C)(1 + \cos C)$. The factors $2ab$ cancel, and the product of the four brackets remains.

(b) Divide the four brackets by 2 each: they become $s$, $s - a$, $s - b$ and $s - c$, and $16 \cdot (\text{area})^2 = 16 s(s - a)(s - b)(s - c)$. For 13, 14 and 15, $s = 21$, and the area is $\sqrt{21 \cdot 8 \cdot 7 \cdot 6} = \sqrt{7056} = 84$.
:::

::: hint exr:law-median
The angles $AMB$ and $AMC$ are supplementary, so their cosines are opposite numbers (@prop:law-supplement). Add the two equations of the law of cosines.
:::

::: solution exr:law-median
Let $\theta = \angle AMB$, so $\angle AMC = 180^\circ - \theta$, and $BM = MC = \frac{a}{2}$. By the law of cosines,
$$ c^2 = m^2 + \frac{a^2}{4} - am \cos \theta, \qquad b^2 = m^2 + \frac{a^2}{4} + am \cos \theta . $$
Add: $b^2 + c^2 = 2m^2 + \frac{a^2}{2}$. So $m^2 = \frac{2b^2 + 2c^2 - a^2}{4}$.
:::

::: hint exr:law-ssa-solve
First compare $a$ with $h = b \sin A$ and with $b$, as in @prop:law-ssa.
:::

::: solution exr:law-ssa-solve
$h = 12 \sin 35^\circ \approx 6.88$, and $h < 8 < 12$, so there are two triangles. The law of sines gives $\sin B = \frac{12 \sin 35^\circ}{8} \approx 0.8604$, so $B \approx 59.36^\circ$ or $B \approx 120.64^\circ$. In the first triangle, $C \approx 85.64^\circ$ and $c = \frac{8 \sin C}{\sin 35^\circ} \approx 13.91$. In the second, $C \approx 24.36^\circ$ and $c \approx 5.75$.
:::

::: hint exr:law-two-points
Find $AP$ in the triangle $ABP$ and $AQ$ in the triangle $ABQ$ with the law of sines. Then use the law of cosines in the triangle $APQ$.
:::

::: solution exr:law-two-points
In the triangle $ABP$ the angle at $P$ is $180^\circ - 100^\circ - 45^\circ = 35^\circ$, so $AP = \frac{\sin 45^\circ}{\sin 35^\circ} \approx 1.2328$ km. In the triangle $ABQ$ the angle at $Q$ is $30^\circ$, so $AQ = \frac{\sin 110^\circ}{\sin 30^\circ} \approx 1.8794$ km. The angle $PAQ$ is $100^\circ - 40^\circ = 60^\circ$. So
$$ PQ^2 = AP^2 + AQ^2 - 2 \cdot AP \cdot AQ \cos 60^\circ \approx 1.5198 + 3.5321 - 2.3169 = 2.7350 , $$
and $PQ \approx 1.654$ km.
:::

::: hint exr:law-isosceles-right
Replace $\cos A$ and $\cos B$ by @cor:law-cos-angle, multiply by $2abc$, and factor $a^2 - b^2$.
:::

::: solution exr:law-isosceles-right
By @cor:law-cos-angle the equation is $a \cdot \frac{b^2 + c^2 - a^2}{2bc} = b \cdot \frac{c^2 + a^2 - b^2}{2ca}$. Multiply by $2abc$:
$$ a^2(b^2 + c^2 - a^2) = b^2(c^2 + a^2 - b^2) . $$
The terms $a^2b^2$ cancel, and $a^2c^2 - a^4 = b^2c^2 - b^4$. So $c^2(a^2 - b^2) = a^4 - b^4 = (a^2 - b^2)(a^2 + b^2)$, and $(a^2 - b^2)(c^2 - a^2 - b^2) = 0$. Either $a = b$, and the triangle is isosceles, or $c^2 = a^2 + b^2$, and $C = 90^\circ$ by @thm:pyt-converse.
:::

::: hint exr:law-double
(a) The angle $BCD$ equals $A$. Also the triangle $ADC$ has two angles equal to $A$. (b) The triangle $ACE$ is isosceles. Show that $\frac{BA}{BC} = \frac{BE}{BA}$.
:::

::: solution exr:law-double
(a) The bisector gives $\angle BCD = \angle DCA = \frac{C}{2} = A$. The triangles $CBD$ and $ABC$ have the common angle $B$ and the equal angles $\angle BCD = \angle BAC$. So they are similar, with $C \to A$, $B \to B$, $D \to C$. Thus $\frac{BD}{BC} = \frac{BC}{BA}$ and $\frac{CD}{AC} = \frac{BC}{BA}$, so $BD = \frac{a^2}{c}$ and $CD = \frac{ab}{c}$. The triangle $ADC$ has equal angles at $A$ and at $C$, so $AD = CD = \frac{ab}{c}$ (@thm:iso-converse). Since $AD + DB = c$, we get $\frac{ab + a^2}{c} = c$, that is, $c^2 = a(a + b)$.

(b) $6^2 = 36 = 4 \cdot 9$. Now let $c^2 = a(a + b)$, and let $E$ be on the extension of $BC$ beyond $C$ with $CE = b$. Then $BE = a + b$, and $\frac{BA}{BC} = \frac{c}{a} = \frac{a + b}{c} = \frac{BE}{BA}$. The triangles $ABC$ and $EBA$ have the common angle $B$, so they are similar by the test SAS (@thm:smr-sas), with $A \to E$, $B \to B$, $C \to A$. So $\angle BEA = \angle BAC = A$. The triangle $ACE$ is isosceles with $CA = CE$, so $\angle CAE = \angle CEA = A$. The angle $ACB$ is an exterior angle of the triangle $ACE$, so $C = \angle CAE + \angle CEA = 2A$ (@cor:pll-exterior-angle).
:::
