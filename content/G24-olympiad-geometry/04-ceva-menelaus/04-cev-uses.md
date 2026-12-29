---
title: The Gergonne point and first uses
---

S16 proves that the medians, the bisectors and the altitudes meet, each with its own idea. Ceva's theorem gives one proof for all of them, and for the lines of @fig:cev-opening (d) as well. In each case we compute three ratios, check that the product is $1$, and rule out three parallel lines.

## Four triples of cevians

::: proposition prop:cev-centres (Four concurrent triples) {lean="none: G24 writes no Lean; each part is a product of three ratios"}
In a triangle $ABC$:

(a) the three medians pass through one point;

(b) the bisectors of the three angles pass through one point;

(c) if no angle is right, the three altitudes pass through one point, and two of their feet are outside the sides when one angle is obtuse;

(d) if the incircle touches $BC$, $CA$, $AB$ at $X$, $Y$, $Z$, then the lines $AX$, $BY$, $CZ$ pass through one point.
:::

::: proof
In (a), (b) and (d) the feet are inside the sides. Then a product $1$ gives a point inside the triangle, by the remark after @ex:cev-positions.

(a) Each ratio is $1$.

(b) A point of the bisector ray of the angle $A$, other than $A$, is in the interior of the angle $BAC$. By @lem:ctr-crossbar the ray meets the side $BC$ at a point $D$ between $B$ and $C$. By @thm:smr-angle-bisector, $\overline{BD}/\overline{DC} = \lvert AB \rvert / \lvert AC \rvert = c/b$, with $a$, $b$, $c$ the lengths of the sides opposite to $A$, $B$, $C$. In the same way the other ratios are $a/c$ and $b/a$, and the product is $1$.

(c) Let $D$ be the foot of the altitude from $A$, and let $u = (C - B)/a$. The map $X \mapsto (X - B) \cdot u$ is a ruler on the line $BC$. The vector $A - D$ is perpendicular to $u$, so $D$ and $A$ have the same value. By @thm:dot-cosine,
$$ \overline{BD} = (A - B) \cdot u = c \cos B , \qquad \overline{DC} = (C - A) \cdot u = b \cos C . $$
No angle is right, so neither length is $0$, and $\overline{BD}/\overline{DC} = c \cos B / (b \cos C)$. With the letters moved on, the other ratios are $a \cos C / (c \cos A)$ and $b \cos A / (a \cos B)$. The product is $1$. Two altitudes are not parallel, since they are perpendicular to two side lines that meet. So by @thm:cev-ceva the altitudes pass through one point. If the angle $A$ is obtuse, then $\cos A < 0$, and the ratios at $E$ and $F$ are negative. So $E$ and $F$ are outside the sides, and $D$ is inside.

(d) By @thm:ctr-incentre the touch points are on the sides. They are not vertices: if $X = B$, then $IB \perp BC$, but the angle $IBC$ is half of the angle $B$, so it is less than $90^\circ$. The other cases are alike. The two tangents from $A$ touch the incircle at $Y$ and $Z$, so $\lvert AY \rvert = \lvert AZ \rvert$ by @thm:cir-equal-tangents. In the same way $\lvert BZ \rvert = \lvert BX \rvert$ and $\lvert CX \rvert = \lvert CY \rvert$. So
$$ \frac{\lvert BX \rvert}{\lvert XC \rvert} \cdot \frac{\lvert CY \rvert}{\lvert YA \rvert} \cdot \frac{\lvert AZ \rvert}{\lvert ZB \rvert} = \frac{\lvert BX \rvert \, \lvert CY \rvert \, \lvert AZ \rvert}{\lvert CX \rvert \, \lvert AY \rvert \, \lvert BZ \rvert} = 1 . $$
The three ratios are positive, so this is the product of @eq:cev-ceva.
:::

If the angle $C$ is right, the proof of (c) fails as it stands: the feet from $A$ and from $B$ are both $C$ (@lem:dan-foot (b)), and Ceva's theorem does not apply. The altitudes from $A$ and $B$ are then the lines $AC$ and $BC$, and all three altitudes pass through $C$.

::: definition def:cev-gergonne (Gergonne point) {lean="none: G24 writes no Lean; the point is defined by part (d) of the proposition"}
The common point of the lines $AX$, $BY$, $CZ$ of @prop:cev-centres (d) is the **Gergonne point** of the triangle $ABC$.
:::

::: check chk:cev-uses
1. In the triangle with $a = 6$, $b = 5$, $c = 4$, find $\overline{BD}/\overline{DC}$ for the bisector $AD$.
2. The angle $A$ of a triangle is obtuse. How many feet of the altitudes are inside the sides? Does this agree with @ex:cev-positions?
3. Why does the proof of (c) fail in a triangle with a right angle?
:::
