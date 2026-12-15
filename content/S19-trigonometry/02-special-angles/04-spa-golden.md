---
title: "The golden triangle: 18°, 36°, 54° and 72°"
---

The halving of Section 3 starts from $30^\circ$ or $45^\circ$. It never reaches $36^\circ$ or $72^\circ$, the angles of the regular pentagon. For these angles we need a new triangle. One line cuts this triangle into a smaller copy of itself and an isosceles triangle.

## A triangle that contains a copy of itself

A **golden triangle** is an isosceles triangle whose apex angle is $36^\circ$. Its base angles are equal and add up to $180^\circ - 36^\circ = 144^\circ$, so each of them is $72^\circ$. @fig:spa-golden (a) shows a golden triangle with the legs 1.

::: figure fig:spa-golden {fig=s19-spa-golden width=0.95}
(a) The golden triangle $ABC$ with $AB = AC = 1$ and the apex angle $36^\circ$. The bisector of the angle $B$ meets $AC$ at $D$, and $AD = BD = BC = x$. (b) A regular pentagon $ABCDE$ with the side 1. The diagonals $AC$ and $AD$ make the angle $36^\circ$ at $A$.
:::

::: theorem thm:spa-golden (The base of the golden triangle)
In a golden triangle with the legs 1, the base is
$$ x = \frac{\sqrt5 - 1}{2} \approx 0.618 . $$
:::

::: proof
Let $ABC$ be the triangle, with $AB = AC = 1$ and $\angle A = 36^\circ$, as in @fig:spa-golden (a). Let $x = BC$. The bisector of the angle $B$ meets $AC$ at $D$, and it cuts the angle $72^\circ$ into two angles of $36^\circ$.

In the triangle $ABD$, the angles at $A$ and at $B$ are both $36^\circ$. So $AD = BD$ (@thm:iso-converse).

In the triangle $BCD$, the angle at $B$ is $36^\circ$ and the angle at $C$ is $72^\circ$. So the angle at $D$ is $180^\circ - 36^\circ - 72^\circ = 72^\circ$. The angles at $C$ and at $D$ are equal, so $BD = BC = x$. With the last step, $AD = x$ and $DC = 1 - x$.

The triangles $ABC$ and $BCD$ have the same angles $36^\circ$, $72^\circ$ and $72^\circ$, so they are similar by the test AA (@thm:smr-aa). In $ABC$ the base over the leg is $\frac{x}{1}$. In $BCD$ the base is $DC$, the side opposite the angle $36^\circ$, and the legs are $BC = BD = x$. So
$$ \frac{x}{1} = \frac{1 - x}{x}, \qquad x^2 = 1 - x, \qquad x^2 + x - 1 = 0 . $$
By the quadratic formula (@thm:qf-formula), $x = \frac{-1 \pm \sqrt5}{2}$. A length is positive, so $x = \frac{\sqrt5 - 1}{2}$.
:::

You met this triangle in @exr:smr-golden of S16. The number $\frac{1}{x} = \frac{2}{\sqrt5 - 1} = \frac{\sqrt5 + 1}{2} \approx 1.618$ is the golden ratio of S15, Chapter 7, which gives the triangle its name.

## The ratios of 36° and 72°

Each isosceles triangle in @fig:spa-golden (a) splits into two right triangles. The line from the apex to the midpoint of the base is perpendicular to the base (@cor:cgr-isosceles-half). This gives the ratios.

::: corollary cor:spa-golden-values (The cosines of 36° and 72°)
$$ \cos 72^\circ = \sin 18^\circ = \frac{\sqrt5 - 1}{4} \approx 0.3090, \qquad \cos 36^\circ = \sin 54^\circ = \frac{\sqrt5 + 1}{4} \approx 0.8090 . $$
:::

::: proof
Let $M$ be the midpoint of $BC$. The triangle $ABM$ has the right angle at $M$, the angle $72^\circ$ at $B$ and the hypotenuse $AB = 1$. The adjacent side is $BM = \frac{x}{2}$. So $\cos 72^\circ = \frac{x}{2} = \frac{\sqrt5 - 1}{4}$.

Next, the triangle $ABD$ is isosceles with $DA = DB = x$, the base $AB = 1$ and the base angles $36^\circ$. Let $N$ be the midpoint of $AB$. The triangle $ADN$ has the right angle at $N$, the angle $36^\circ$ at $A$, the hypotenuse $AD = x$ and the adjacent side $AN = \frac12$. So
$$ \cos 36^\circ = \frac{1/2}{x} = \frac{1}{2x} = \frac12 \cdot \frac{\sqrt5 + 1}{2} = \frac{\sqrt5 + 1}{4} . $$
The sines of $18^\circ$ and $54^\circ$ follow from @prop:rtt-complement.
:::

The other ratios follow from @prop:rtt-basic. For example, $\sin^2 36^\circ = 1 - \frac{(\sqrt5 + 1)^2}{16} = 1 - \frac{6 + 2\sqrt5}{16} = \frac{10 - 2\sqrt5}{16}$, so
$$ \sin 36^\circ = \frac{\sqrt{10 - 2\sqrt5}}{4} \approx 0.5878 . $$
There is a short rule between the two cosines:
$$ \cos 36^\circ - \cos 72^\circ = \frac{\sqrt5 + 1}{4} - \frac{\sqrt5 - 1}{4} = \frac12 . $$ {#eq:spa-difference}

::: pitfall pit:spa-golden-order (Which root goes with which angle)
The two cosines differ only in one sign, so they are easy to exchange. Check with the size: $72^\circ$ is close to $90^\circ$, so its cosine is small (@prop:rtt-increasing). The smaller value $\frac{\sqrt5 - 1}{4} \approx 0.31$ belongs to $72^\circ$.
:::

## The regular pentagon

The golden triangle lives in every regular pentagon. The angles of a regular pentagon are $108^\circ$ each (@cor:pll-regular).

::: example ex:spa-pentagon (The diagonal of a regular pentagon)
A regular pentagon $ABCDE$ has the side 1. Find the length $d$ of a diagonal.

The triangle $ABC$ has $BA = BC = 1$ and the angle $108^\circ$ at $B$, so its base angles are $\frac{180^\circ - 108^\circ}{2} = 36^\circ$. So $\angle BAC = 36^\circ$, and in the same way $\angle EAD = 36^\circ$. The angle of the pentagon at $A$ is $108^\circ$, so $\angle CAD = 108^\circ - 36^\circ - 36^\circ = 36^\circ$, as in @fig:spa-golden (b).

The triangles $ABC$ and $AED$ are congruent by SAS, so $AC = AD = d$. Now $ACD$ is a golden triangle with the legs $d$ and the base $CD = 1$. It is $d$ times the golden triangle with the legs 1, so $1 = d \cdot \frac{\sqrt5 - 1}{2}$. So
$$ d = \frac{2}{\sqrt5 - 1} = \frac{\sqrt5 + 1}{2} \approx 1.618 . $$
The diagonal is the side times the golden ratio. There is a second way to see this. The height from $B$ cuts the triangle $ABC$ into two right triangles with the hypotenuse $BA = 1$, the angle $36^\circ$ at $A$ and the adjacent side $\frac{d}{2}$. So $d = 2 \cos 36^\circ$, the same number.
:::

## Which angles have exact values

We now have exact values for all multiples of $15^\circ$ and of $18^\circ$ between $0^\circ$ and $90^\circ$, and for $22.5^\circ$ and $67.5^\circ$. Chapter 9 gives a rule for the sine of a difference. With it, $\sin 3^\circ = \sin(18^\circ - 15^\circ)$ also has an exact value with square roots, and so has every multiple of $3^\circ$. The angle $1^\circ$ is different: its sine has no expression with whole numbers and square roots. For such angles, the calculator gives the only practical value.

::: check chk:spa-golden
1. Why are the base angles of a golden triangle $72^\circ$?
2. Use $\cos 36^\circ = \frac{\sqrt5 + 1}{4}$ to find $\cos^2 36^\circ$, and check that $\cos^2 36^\circ = \frac{1 + \cos 72^\circ}{2}$.
3. A regular pentagon has the side 10 cm. How long is a diagonal, to the nearest millimetre?
:::
