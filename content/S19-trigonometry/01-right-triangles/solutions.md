---
title: Solutions
---

## Check yourself

::: answer chk:rtt-sides
1. The hypotenuse is $PR$, opposite the right angle. The side opposite $P$ is $QR$. The side adjacent to $R$ is the leg $QR$, since $RP$ is the hypotenuse.
2. The ratio of height to shadow is $\frac{2}{3}$ for both, so the building is $\frac23 \cdot 27 = 18$ m tall.
3. By @thm:rtt-ratios the ratio of the opposite side to the hypotenuse is $\frac34$ in both triangles. So the side is $\frac34 \cdot 10 = 7.5$.
:::

::: answer chk:rtt-ratios
1. The hypotenuse is $\sqrt{64 + 225} = 17$. So $\sin A = \frac{8}{17}$, $\cos A = \frac{15}{17}$ and $\tan A = \frac{8}{15}$.
2. $\sin^2 A = 1 - 0.36 = 0.64$ and $\sin A > 0$, so $\sin A = 0.8$. Then $\tan A = \frac{0.8}{0.6} = \frac43$.
3. Yes: the right triangle with the legs 3 and 1 has $\tan A = 3$ for the angle opposite the leg 3. No: by @prop:rtt-basic, $\sin A < 1$ for every acute angle.
:::

::: answer chk:rtt-complement
1. $\cos 72^\circ = \sin 18^\circ$, and $\tan 25^\circ = \frac{1}{\tan 65^\circ}$.
2. $\cos 20^\circ = \sin 70^\circ$, so by @prop:rtt-increasing the order is $\sin 20^\circ < \sin 50^\circ < \cos 20^\circ$.
3. By @prop:rtt-complement, $\tan A \cdot \tan(90^\circ - A) = \tan A \cdot \frac{1}{\tan A} = 1$.
:::

::: answer chk:rtt-solve
1. The legs are $20 \sin 35^\circ \approx 11.47$ and $20 \cos 35^\circ \approx 16.38$.
2. The angle opposite the leg 7 has $\tan A = \frac79$, so $A \approx 37.87^\circ$. The other angle is $90^\circ - A \approx 52.13^\circ$.
3. The kite is $60 \sin 50^\circ \approx 45.96$ m above the hand, so about 47.46 m above the ground.
:::

## Exercises

::: solution exr:rtt-name
The hypotenuse is $XZ = y$. The side opposite $X$ is $YZ = x$. The legs at $Z$ are $ZY$ and the hypotenuse, so the side adjacent to $Z$ is $YZ = x$. So $\sin X = \frac{x}{y}$, $\cos X = \frac{z}{y}$, $\tan X = \frac{x}{z}$, $\sin Z = \frac{z}{y}$ and $\tan Z = \frac{z}{x}$.
:::

::: solution exr:rtt-compute
The hypotenuse is $\sqrt{25 + 144} = 13$. For the angle opposite 5: $\sin = \frac{5}{13}$, $\cos = \frac{12}{13}$, $\tan = \frac{5}{12}$. For the angle opposite 12: $\sin = \frac{12}{13}$, $\cos = \frac{5}{13}$, $\tan = \frac{12}{5}$.
:::

::: solution exr:rtt-hyp-leg
The other leg is $\sqrt{625 - 49} = \sqrt{576} = 24$. So $\sin A = \frac{7}{25}$, $\cos A = \frac{24}{25}$ and $\tan A = \frac{7}{24}$.
:::

::: solution exr:rtt-calc
(a) $\sin 25^\circ \approx 0.4226$, $\cos 63^\circ \approx 0.4540$ and $\tan 78^\circ \approx 4.7046$.

(b) $A \approx 23.58^\circ$, $B \approx 31.79^\circ$ and $C \approx 63.43^\circ$.
:::

::: solution exr:rtt-sides-from
(a) The legs are $12 \sin 28^\circ \approx 5.63$ and $12 \cos 28^\circ \approx 10.60$.

(b) The opposite side is $8 \tan 40^\circ \approx 6.71$. From $8 = c \cos 40^\circ$, the hypotenuse is $c = \frac{8}{\cos 40^\circ} \approx 10.44$.
:::

::: solution exr:rtt-one-ratio
Take the legs 7 and 24. The hypotenuse is $\sqrt{49 + 576} = 25$. So $\sin A = \frac{7}{25}$ and $\cos A = \frac{24}{25}$.
:::

::: solution exr:rtt-shadow-angle
The angle $\alpha$ of the sun has $\tan \alpha = \frac{1.8}{2.5} = 0.72$, so $\alpha \approx 35.75^\circ$. The flagpole has the same ratio of height to shadow, so it is $0.72 \cdot 15 = 10.8$ m tall. The second question does not need the angle, only the ratio, as in @ex:rtt-shadow.
:::

::: solution exr:rtt-ladder-rule
The foot stands $6 \cos 75^\circ \approx 1.55$ m from the wall, and the top is $6 \sin 75^\circ \approx 5.80$ m high.
:::

::: solution exr:rtt-rhombus
The diagonals cut the rhombus into four right triangles with the legs 5 and 12. So the side is $\sqrt{25 + 144} = 13$. In one of these triangles, the angle at the end of the long diagonal has $\tan = \frac{5}{12}$, so it is about $22.62^\circ$, and the angle of the rhombus there is about $45.24^\circ$. The other angle of the rhombus is $180^\circ - 45.24^\circ \approx 134.76^\circ$.
:::

::: solution exr:rtt-hill
(a) The road is the hypotenuse, so the gain is $2000 \sin 6^\circ \approx 209$ m.

(b) $\tan A = \frac{10}{100} = 0.1$, so $A \approx 5.71^\circ$. A climb of 10% is less steep than an angle of $10^\circ$.
:::

::: solution exr:rtt-order
(a) By @prop:rtt-basic, $\tan A = \frac{\sin A}{\cos A}$ with $0 < \cos A < 1$ and $\sin A > 0$. Dividing a positive number by a number between 0 and 1 makes it larger, so $\tan A > \sin A$.

(b) By @prop:rtt-complement, $\cos 80^\circ = \sin 10^\circ$ and $\cos 25^\circ = \sin 65^\circ$. By @prop:rtt-increasing, $\sin 10^\circ < \sin 25^\circ < \sin 65^\circ < \sin 70^\circ$. So $\cos 80^\circ < \sin 25^\circ < \cos 25^\circ < \sin 70^\circ$.
:::

::: solution exr:rtt-iso-area
The height from the top vertex cuts the triangle into two right triangles with the hypotenuse 8 and the angle $20^\circ$ at the top. The half-base is $8 \sin 20^\circ \approx 2.74$, so the base is about 5.47. The height is $8 \cos 20^\circ \approx 7.52$. The area is $\frac12 \cdot 5.47 \cdot 7.52 \approx 20.57$.
:::

::: solution exr:rtt-pentagon
The five triangles at the centre are isosceles with the angle $\frac{360^\circ}{5} = 72^\circ$ at the centre. The height of one of them cuts it into two right triangles with the angle $36^\circ$ at the centre and the opposite side 5. So the distance to a side is $\frac{5}{\tan 36^\circ} \approx 6.88$. The area is $5 \cdot \frac12 \cdot 10 \cdot 6.88 \approx 172.0$.
:::

::: solution exr:rtt-square-sum
$(\sin A + \cos A)^2 = \sin^2 A + 2 \sin A \cos A + \cos^2 A = 1 + 2 \sin A \cos A$ by @prop:rtt-basic. The second equation is the same with a minus sign. For $A = 30^\circ$: $(0.5 + 0.8660)^2 \approx 1.8660$ and $1 + 2 \cdot 0.5 \cdot 0.8660 = 1.8660$; $(0.5 - 0.8660)^2 \approx 0.1340$ and $1 - 0.8660 = 0.1340$.
:::

::: hint exr:rtt-altitude
Use the angle sum in the triangle $BCH$. Then look at the right triangles $ACH$ and $BCH$, with the hypotenuses $AC = \cos A$ and $BC = \sin A$.
:::

::: solution exr:rtt-altitude
(a) The triangle $BCH$ has the right angle at $H$ and the angle $B = 90^\circ - A$. Its third angle is $180^\circ - 90^\circ - (90^\circ - A) = A$.

(b) $AC = 1 \cdot \cos A$ and $BC = \sin A$. The triangle $ACH$ is right at $H$ with the angle $A$ and the hypotenuse $AC$, so $AH = AC \cos A = \cos^2 A$ and $CH = AC \sin A = \sin A \cos A$. The triangle $BCH$ is right at $H$ with the angle $A$ at $C$ and the hypotenuse $BC$. The side $HB$ is opposite this angle, so $HB = BC \sin A = \sin^2 A$.

(c) The foot $H$ lies between $A$ and $B$ by @lem:pyt-foot-between. So $AH + HB = AB$, that is, $\cos^2 A + \sin^2 A = 1$. This is the idea of the first proof of the theorem of Pythagoras in S16.
:::

::: hint exr:rtt-perimeter
Write both legs with $c$ and $A$. For (b), find $\sin A$ and $\cos A$ from a triangle with the legs 5 and 12.
:::

::: solution exr:rtt-perimeter
(a) The legs are $c \sin A$ and $c \cos A$, so the perimeter is $c + c \sin A + c \cos A$.

(b) From $\tan A = \frac{5}{12}$ we get $\sin A = \frac{5}{13}$ and $\cos A = \frac{12}{13}$. So $c \left(1 + \frac{17}{13}\right) = \frac{30c}{13} = 30$, and $c = 13$. The legs are $13 \cdot \frac{5}{13} = 5$ and 12.
:::

::: hint exr:rtt-bounds
Square the sum. For the upper bound, use $(\sin A - \cos A)^2 \ge 0$.
:::

::: solution exr:rtt-bounds
Put $s = \sin A$ and $c = \cos A$, both positive. By @exr:rtt-square-sum, $(s + c)^2 = 1 + 2sc > 1$, and $s + c > 0$, so $s + c > 1$.

Also $(s - c)^2 = 1 - 2sc \ge 0$, so $2sc \le 1$ and $(s + c)^2 = 1 + 2sc \le 2$. So $s + c \le \sqrt2$. Equality needs $s = c$, that is, $\sin A = \cos A = \sin(90^\circ - A)$. By @cor:rtt-one-angle, $A = 90^\circ - A$, so $A = 45^\circ$. Then $s + c = 2 \cdot \frac{\sqrt2}{2} = \sqrt2$ by @ex:rtt-forty-five.
:::

::: hint exr:rtt-chord
The triangle $OPQ$ is isosceles. Its height from $O$ halves the chord and the angle at $O$.
:::

::: solution exr:rtt-chord
The triangle $OPQ$ has $OP = OQ = r$. Let $M$ be the midpoint of $PQ$. In an isosceles triangle, the median $OM$ is also the height and the bisector of the angle at $O$. So the triangle $OMP$ has the right angle at $M$, the angle $A$ at $O$ and the hypotenuse $r$. Then $PM = r \sin A$ and $PQ = 2r \sin A$.

For $r = 1$ and $2A = 60^\circ$, the chord is $2 \sin 30^\circ = 1$. Indeed, the triangle $OPQ$ is isosceles with the angle $60^\circ$ at $O$, so its other angles are $60^\circ$ too, and it is equilateral: $PQ = OP = 1$.
:::

::: hint exr:rtt-cube
The diagonal of the cube, a diagonal of the bottom face and a vertical edge make a right triangle.
:::

::: solution exr:rtt-cube
Let the diagonal go from a bottom vertex $P$ to the top vertex $R$ above the opposite bottom vertex $Q$. The triangle $PQR$ is right at $Q$, with $PQ = \sqrt2$ (a diagonal of the bottom face) and $QR = 1$ (an edge). The angle at $P$ has $\tan = \frac{1}{\sqrt2} \approx 0.7071$, so it is about $35.26^\circ$.
:::

::: hint exr:rtt-half-tangent
In (b), find $CD$ from (a) and $CD + DB = a$. Then use the right triangle $ACD$, whose angle at $A$ is $\frac{A}{2}$.
:::

::: solution exr:rtt-half-tangent
(a) By the angle bisector theorem, $\frac{CD}{DB} = \frac{AC}{AB} = \frac{b}{c} = \cos A$.

(b) From $\frac{CD}{DB} = \frac{b}{c}$ and $CD + DB = a$ we get $CD = \frac{ab}{b + c}$. The triangle $ACD$ is right at $C$, with the angle $\frac{A}{2}$ at $A$. So
$$ \tan \frac{A}{2} = \frac{CD}{AC} = \frac{a}{b + c} = \frac{a/c}{b/c + 1} = \frac{\sin A}{1 + \cos A} . $$

(c) $\tan 15^\circ = \dfrac{\frac12}{1 + \frac{\sqrt3}{2}} = \dfrac{1}{2 + \sqrt3} = \dfrac{2 - \sqrt3}{(2 + \sqrt3)(2 - \sqrt3)} = 2 - \sqrt3$. A calculator gives $\tan 15^\circ \approx 0.2679$ and $2 - \sqrt 3 \approx 0.2679$.
:::
