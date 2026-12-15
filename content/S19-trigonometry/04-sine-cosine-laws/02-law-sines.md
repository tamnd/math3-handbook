---
title: "The area and the law of sines"
---

In a triangle $ABC$ we write $a$, $b$ and $c$ for the sides opposite the angles $A$, $B$ and $C$. So $a = BC$, $b = CA$ and $c = AB$. With this notation, the formulas of this chapter are easy to read and to remember: each side has the same letter as the opposite angle.

## The area from two sides and an angle

The area of a triangle is half of a side times the height to it (@thm:ara-triangle). With the sine, the height comes from a side and an angle.

::: proposition prop:law-area (The area with the sine)
The area of a triangle $ABC$ is
$$ \frac12 ab \sin C = \frac12 bc \sin A = \frac12 ca \sin B . $$
:::

::: proof
Let $H$ be the foot of the height $h$ from $A$ to the line $BC$. We show that $h = b \sin C$. Look at @fig:law-area. If $C$ is acute, the triangle $AHC$ has the right angle at $H$, the hypotenuse $CA = b$ and the angle $C$ at $C$, so $h = b \sin C$. If $C = 90^\circ$, then $H = C$ and $h = b = b \sin 90^\circ$. If $C$ is obtuse, $H$ lies on the extension of $BC$ beyond $C$. The triangle $AHC$ has the angle $180^\circ - C$ at $C$, so $h = b \sin(180^\circ - C) = b \sin C$ by @prop:law-supplement. In each case the area is $\frac12 a h = \frac12 ab \sin C$. The other two forms follow in the same way, with the heights from $B$ and from $C$.
:::

::: figure fig:law-area {fig=s19-law-area width=1}
The height $h$ from $A$. (a) If $C$ is acute, the foot $H$ lies on the side $CB$, and $h = b \sin C$. (b) If $C$ is obtuse, $H$ lies on the extension of $BC$, and $h = b \sin(180^\circ - C) = b \sin C$.
:::

In words: the area is half the product of two sides and the sine of the angle between them.

::: example ex:law-area (Two sides and the angle between them)
A triangle has the sides 7 and 10, and the angle between them is $120^\circ$. Its area is
$$ \frac12 \cdot 7 \cdot 10 \cdot \sin 120^\circ = 35 \cdot \frac{\sqrt3}{2} = \frac{35\sqrt3}{2} \approx 30.31 . $$
:::

::: example ex:law-octagon (A regular octagon)
A regular octagon has its eight corners on a circle with the radius 1. The lines from the centre to the corners cut it into eight triangles. Each has two sides 1 and the angle $\frac{360^\circ}{8} = 45^\circ$ between them. So the area of the octagon is $8 \cdot \frac12 \sin 45^\circ = 4 \cdot \frac{\sqrt2}{2} = 2\sqrt2 \approx 2.83$. The circle has the area $\pi \approx 3.14$, a little more.
:::

## The law of sines

The three forms of the area are equal. This simple fact gives the first law.

::: theorem thm:law-sines (The law of sines)
In every triangle $ABC$,
$$ \frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C} . $$ {#eq:law-sines}
:::

::: proof
By @prop:law-area, $\frac12 bc \sin A = \frac12 ca \sin B = \frac12 ab \sin C$. Divide each term by $\frac12 abc$. This gives $\frac{\sin A}{a} = \frac{\sin B}{b} = \frac{\sin C}{c}$. All these numbers are positive, so we may take the reciprocals.
:::

The **law of sines** says that the sides of a triangle are in the same ratio as the sines of the opposite angles. A larger angle has a larger opposite side, as S16 proved (@thm:iso-larger-side), but the sides are not in the ratio of the angles. They are in the ratio of the sines.

::: example ex:law-asa (Two angles and a side)
In a triangle, $A = 40^\circ$, $B = 65^\circ$ and $c = 12$. Find the other sides.

The third angle is $C = 180^\circ - 40^\circ - 65^\circ = 75^\circ$. By the law of sines,
$$ a = \frac{c \sin A}{\sin C} = \frac{12 \sin 40^\circ}{\sin 75^\circ} \approx 7.99, \qquad b = \frac{c \sin B}{\sin C} = \frac{12 \sin 65^\circ}{\sin 75^\circ} \approx 11.26 . $$
:::

::: example ex:law-river (The width of a river)
The points $A$ and $B$ on one bank of a river are 200 m apart. A tree $T$ stands on the other bank. The angles $TAB = 52^\circ$ and $TBA = 71^\circ$ are measured on the near bank. How wide is the river?

The angle at $T$ is $180^\circ - 52^\circ - 71^\circ = 57^\circ$. By the law of sines in the triangle $ABT$, $AT = \frac{200 \sin 71^\circ}{\sin 57^\circ} \approx 225.48$ m. The width is the height from $T$ to the bank. As in Chapter 3, it is $AT \sin 52^\circ \approx 177.68$ m.
:::

## The common ratio and the circumcircle

The common ratio $\frac{a}{\sin A}$ has a meaning. Every triangle has a circumcircle, the circle through its three corners (@def:ctr-circumcentre). Let $R$ be its radius.

::: theorem thm:law-sines-circle (The common ratio is the diameter)
In every triangle $ABC$ with the circumradius $R$,
$$ \frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C} = 2R . $$
:::

::: proof
By @thm:law-sines it is enough to show that $a = 2R \sin A$. Let $O$ be the centre of the circumcircle, and let $BD$ be the diameter through $B$, so $BD = 2R$ (@fig:law-circum).

If $A = 90^\circ$, then $BC$ is a diameter (@cor:cir-semicircle), and $a = 2R = 2R \sin 90^\circ$.

If $A \ne 90^\circ$, then $D \ne C$, and the angle $BCD$ stands on the diameter $BD$, so it is a right angle (@cor:cir-semicircle). In the right triangle $BCD$, $a = BC = BD \sin \angle BDC = 2R \sin \angle BDC$.

If $A$ and $D$ lie on the same side of $BC$, the angles $BAC$ and $BDC$ stand on the same arc, so $\angle BDC = A$ (@cor:cir-same-arc). If they lie on opposite sides, $ABDC$ is a cyclic quadrilateral, so $\angle BDC = 180^\circ - A$ (@thm:cir-cyclic). In both cases $\sin \angle BDC = \sin A$ by @prop:law-supplement, and $a = 2R \sin A$.
:::

::: figure fig:law-circum {fig=s19-law-circum width=0.5}
The diameter $BD$ of the circumcircle. The angle $BCD$ is a right angle, and the angle at $D$ equals the angle at $A$. So $a = 2R \sin A$.
:::

::: example ex:law-radius (The circumradius)
A triangle has $a = 6$ and $A = 30^\circ$. Whatever its other parts are, its circumradius is $R = \frac{a}{2 \sin A} = \frac{6}{2 \cdot \frac12} = 6$. All these triangles fit in one circle with the radius 6, and the side $a$ is a fixed chord of it.
:::

::: check chk:law-sines
1. Find the area of a triangle with $b = 6$, $c = 9$ and $A = 150^\circ$.
2. In a triangle, $A = 35^\circ$, $C = 100^\circ$ and $a = 10$. Find $b$.
3. A triangle has the angles $30^\circ$, $60^\circ$ and $90^\circ$ and the circumradius 5. Find its sides.
:::
