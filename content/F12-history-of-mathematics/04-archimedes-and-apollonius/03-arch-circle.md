---
title: The measurement of the circle
---

Measurement of a Circle is a short work with three propositions. The first gives the area, and the third bounds the ratio of the circumference to the diameter.

## The area

Proposition 1 reads [@heath1897, p. 91]:

> The area of any circle is equal to a right-angled triangle in which one of the sides about the right angle is equal to the radius, and the other to the circumference, of the circle.

Archimedes proves it with polygons inside and outside the circle. In modern form we name the facts about the polygons that the proof uses.

::: theorem thm:arch-circle-area (Measurement of a Circle, Proposition 1) {lean="none: the statement takes the area and the circumference as given magnitudes with three properties, and Mathlib defines the area of a disc by a measure"}
Let a circle have radius $r$, circumference $L$ and area $C$. Suppose that

1. a regular polygon inscribed in the circle has area less than $C$ and perimeter less than $L$;
2. a regular polygon circumscribed about the circle has area greater than $C$ and perimeter greater than $L$;
3. for each $e > 0$ there are an inscribed and a circumscribed regular polygon whose areas differ from $C$ by less than $e$.

Then $C = rL/2$.
:::

::: proof
Put $K = rL/2$. Cut an inscribed regular polygon from the center into triangles. Each has a side of the polygon as base and the same height $h < r$. So the area of the polygon is $h/2$ times its perimeter, which is less than $rL/2 = K$ by fact 1. The triangles of a circumscribed polygon have the height $r$, so its area is $r/2$ times its perimeter, which is greater than $K$ by fact 2.

Suppose $C > K$. By fact 3 there is an inscribed polygon with area greater than $C - (C - K) = K$. This is impossible. Suppose $C < K$. By fact 3 there is a circumscribed polygon with area less than $C + (K - C) = K$. This is also impossible. So $C = K$.
:::

Fact 3 is the method of exhaustion of @sec:eucl-exhaustion. Doubling the sides of an inscribed polygon removes more than half of what is left of the circle, and @lem:eucl-x1 makes the rest small. Archimedes argues in the same way for the circumscribed polygons. Unlike Euclid in XII.2, he uses both kinds of polygon, one for each of the two cases. With the modern $L = 2\pi r$ the theorem says $C = \pi r^2$, but Archimedes writes no such formula.

## Doubling the polygons

Proposition 3 bounds the ratio $L : d$, where $d$ is the diameter. Archimedes starts from the hexagons and doubles the number of sides four times, up to 96. @fig:arch-polygons shows his first step. The line $CA$ touches the circle at $A$, and the angle $AOC$ is $30^\circ$, so $AC$ is half a side of the circumscribed hexagon. The line $OD$ bisects the angle $AOC$, so $AD$ is half a side of the circumscribed 12-gon.

::: figure fig:arch-polygons {fig=f12-arch-polygons width=0.45}
A circle with the circumscribed hexagon and 12-gon and the inscribed hexagon. $CA$ touches the circle at $A$, the angle $AOC$ is $30^\circ$, and $OD$ bisects it. After Measurement of a Circle, Proposition 3 [@heath1897, pp. 93-94].
:::

By Elements VI.3 the bisector cuts $AC$ in the ratio of the sides, $CD : DA = OC : OA$. Hence $OA : AD = (OC + OA) : CA$. With $OA = 1$ and the angle $AOC = \theta$, this is the rule
$$ \cot\tfrac{\theta}{2} = \cot\theta + \csc\theta, \qquad \csc^2\tfrac{\theta}{2} = \cot^2\tfrac{\theta}{2} + 1. $$ {#eq:arch-bisector}
Archimedes uses the rule in this form, with lengths in place of cotangents. For a modern reader it gives two recurrences for the perimeters. Take a circle of diameter 1, and let $P_n$ and $p_n$ be the perimeters of the circumscribed and the inscribed regular $n$-gon. A side of the outer $n$-gon is $\tan(\pi/n)$ and a side of the inner one is $\sin(\pi/n)$, so $P_n = n\tan(\pi/n)$ and $p_n = n\sin(\pi/n)$.

::: proposition prop:arch-doubling (The doubling of the polygons) {lean="none: two identities of trigonometry, and the text proves them in three lines from the half-angle formulas"}
For every $n \ge 3$,
$$ P_{2n} = \frac{2p_nP_n}{p_n + P_n}, \qquad p_{2n} = \sqrt{p_n P_{2n}}. $$
:::

::: proof
Put $\theta = \pi/n$. Then
$$ \frac{1}{P_n} + \frac{1}{p_n} = \frac{\cos\theta + 1}{n\sin\theta} = \frac{1}{n\tan(\theta/2)} = \frac{2}{P_{2n}}, $$
since $(1 + \cos\theta)/\sin\theta = \cot(\theta/2)$. This is the first formula. For the second, $\sin\theta = 2\sin(\theta/2)\cos(\theta/2)$ gives
$$ p_nP_{2n} = 2n^2\sin\theta\tan\tfrac{\theta}{2} = 4n^2\sin^2\tfrac{\theta}{2} = p_{2n}^2. $$
:::

So $P_{2n}$ is the harmonic mean of $p_n$ and $P_n$, and $p_{2n}$ is the geometric mean of $p_n$ and $P_{2n}$. The program in examples/F12/archimedes runs the recurrences from $P_6 = 2\sqrt3$ and $p_6 = 3$.

::: example ex:arch-perimeters (The perimeters from 6 to 96 sides)
The exact values for $n = 12$ are $P_{12} = 12(2 - \sqrt3)$ and $p_{12} = 3(\sqrt6 - \sqrt2)$. The table gives the perimeters to six decimals, and next to them the bounds that Archimedes' fractions give.

| $n$ | $P_n$ | Archimedes, above | $p_n$ | Archimedes, below |
| --- | --- | --- | --- | --- |
| $6$ | $3.464102$ | $3.464151$ | $3$ | $3$ |
| $12$ | $3.215390$ | $3.215412$ | $3.105829$ | $3.105765$ |
| $24$ | $3.159660$ | $3.159729$ | $3.132629$ | $3.132447$ |
| $48$ | $3.146086$ | $3.146193$ | $3.139350$ | $3.139224$ |
| $96$ | $3.142715$ | $3.142827$ | $3.141032$ | $3.140910$ |

Each fraction of Archimedes lies on the safe side of the exact value: above it for the outer polygons, below it for the inner ones.
:::

## The bounds

Archimedes needs $\sqrt3$, since $\cot 30^\circ = \sqrt3$ and $\csc 30^\circ = 2$. He uses $265/153 < \sqrt3 < 1351/780$ (pp. 94 and 96) and does not say how he found them. Both are easy to check: $265^2 = 70225 < 70227 = 3 \cdot 153^2$, and $1351^2 = 1825201 > 1825200 = 3 \cdot 780^2$. In modern terms, $265^2 - 3 \cdot 153^2 = -2$ and $1351^2 - 3 \cdot 780^2 = 1$.

Then he applies @eq:arch-bisector four times with fractions. For the outer polygons he keeps lower bounds of $\cot$ and $\csc$, and for the inner ones upper bounds. After each square root he rounds in the safe direction. The table lists his numbers, as Heath gives them on pp. 94-98. In the outer chain the unit is 153. In the inner chain the unit changes twice, because Archimedes divides by a common factor: $5924\tfrac34 : 780 = 1823 : 240$ and $3661\tfrac{9}{11} : 240 = 1007 : 66$.

| angle | outer $\cot$, at least | outer $\csc$, at least | inner $\cot$, at most | inner $\csc$, at most | inner unit |
| --- | --- | --- | --- | --- | --- |
| $30^\circ$ | $265$ | $306$ | $1351$ | $1560$ | $780$ |
| $15^\circ$ | $571$ | $591\tfrac18$ | $2911$ | $3013\tfrac34$ | $780$ |
| $7\tfrac12^\circ$ | $1162\tfrac18$ | $1172\tfrac18$ | $1823$ | $1838\tfrac{9}{11}$ | $240$ |
| $3\tfrac34^\circ$ | $2334\tfrac14$ | $2339\tfrac14$ | $1007$ | $1009\tfrac16$ | $66$ |
| $1\tfrac78^\circ$ | $4673\tfrac12$ |  | $2016\tfrac16$ | $2017\tfrac14$ | $66$ |

The angle $1\tfrac78^\circ$ is $\pi/96$. Archimedes ends with the sentence [@heath1897, p. 98]: "Thus the ratio of the circumference to the diameter < 3 1/7 but > 3 10/71."

::: theorem thm:arch-pi-bounds (Archimedes' bounds) {lean="none: the proof runs the two chains of the table in exact fractions, and Mathlib bounds pi by another chain of square roots that starts from the square"}
$$ \frac{223}{71} < \pi < \frac{22}{7}. $$
:::

::: proof
The plan is to trap $\pi$ between the two perimeters for 96 sides and then to bound these perimeters by the fractions of the table.

For $0 < x < \pi/2$ we have $\sin x < x < \tan x$. With $x = \pi/96$ this gives $p_{96} < \pi < P_{96}$.

Outer chain. Let $c_k$ and $s_k$ be the entries of row $k$ divided by 153, so $c_0 \le \cot(\pi/6)$ and $s_0 = \csc(\pi/6)$. Suppose $c_k \le \cot\theta$ and $s_k \le \csc\theta$ for the angle $\theta$ of row $k$. By @eq:arch-bisector, $\cot(\theta/2) \ge c_k + s_k$, and the table has $c_{k+1} = c_k + s_k$. Also $\csc(\theta/2) = (\cot^2(\theta/2) + 1)^{1/2} \ge (c_{k+1}^2 + 1)^{1/2}$, and each $s_{k+1}$ in the table has $s_{k+1}^2 \le c_{k+1}^2 + 1$. For example $591\tfrac18^2 = 349428.77$, which is at most $571^2 + 153^2 = 349450$. By induction $\cot(\pi/96) \ge 4673\tfrac12/153$, and
$$ P_{96} = \frac{96}{\cot(\pi/96)} \le \frac{96 \cdot 153}{4673\tfrac12} = \frac{14688}{4673\tfrac12} < \frac{22}{7}, $$
because $7 \cdot 14688 = 102816 < 102817 = 22 \cdot 4673\tfrac12$.

Inner chain. Here every inequality goes the other way. The entries are upper bounds of $\cot$ and $\csc$, and each $\csc$ entry has its square at least the square of the $\cot$ entry plus the square of the unit. A change of unit divides both numbers of a ratio by one factor and keeps the ratio. So $\csc(\pi/96) \le 2017\tfrac14/66$, and
$$ p_{96} = \frac{96}{\csc(\pi/96)} \ge \frac{96 \cdot 66}{2017\tfrac14} = \frac{6336}{2017\tfrac14} > \frac{223}{71}, $$
because $71 \cdot 6336 = 449856 > 449846\tfrac34 = 223 \cdot 2017\tfrac14$. With $p_{96} < \pi < P_{96}$ this proves the theorem.
:::

The program in examples/F12/archimedes checks every square of the table with exact fractions. It also checks that a chain with one wrong rounding fails.

## What the restatement loses

Archimedes bounds a ratio of two lengths, the circumference to the diameter. He has no number $\pi$ and no function $\sin$. Each bound is a ratio of two lines in one figure, and the margin of the last step, 1 in 102817, shows how closely he worked. The modern proof hides this work in the inequality $\sin x < x < \tan x$. Archimedes takes the comparison of each perimeter with the circumference as known, and he proves nothing about the length of a curve. The recurrences of @prop:arch-doubling are a modern summary. Archimedes does four steps with numbers and states no rule for $n$ sides.

::: check chk:arch-circle

1. In @thm:arch-circle-area, which fact excludes $C > K$, and which excludes $C < K$?
2. Check $1162\tfrac18^2 + 153^2 \ge 1172\tfrac18^2$.
3. Why does the inner chain need upper bounds of $\csc$, while the outer chain needs lower bounds of $\cot$?
:::
