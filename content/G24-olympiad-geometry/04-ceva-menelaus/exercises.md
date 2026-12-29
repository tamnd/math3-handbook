---
title: Exercises
---

::: exercise exr:cev-coordinates {level=1}
Let $A = (0, 0)$, $B = (4, 0)$, $C = (1, 3)$ and $P = (2, 1)$. Find $[ABC]$, $[ACB]$, $[PBC]$, $[PCA]$ and $[PAB]$, and check (d) of @lem:cev-signed-rules. Then find $\overline{BD}/\overline{DC}$ and the point $D$ where the line $AP$ meets $BC$.
:::

::: exercise exr:cev-third-point {level=1}
The point $D$ of the line $BC$ has $\overline{BD}/\overline{DC} = 2$, and the point $E$ of the line $CA$ has $\overline{CE}/\overline{EA} = 1/3$. Find the point $F$ of the line $AB$ for which $AD$, $BE$, $CF$ pass through one point, and the point $F'$ for which $D$, $E$, $F'$ are collinear. Where do these points lie?
:::

::: exercise exr:cev-menelaus-numbers {level=1}
A line passes through the midpoint $F$ of $AB$ and through the point $E$ of the side $CA$ with $\lvert AE \rvert = 2 \lvert EC \rvert$. Where does it meet the line $BC$?
:::

::: exercise exr:cev-parallel-side {level=2}
The points $E$ and $F$ of the lines $CA$ and $AB$ are not vertices, and $EF \parallel BC$. Let $D$ be the midpoint of $BC$. Prove that the lines $AD$, $BE$, $CF$ pass through one point or are parallel. When are they parallel?
:::

::: exercise exr:cev-masses {level=2}
The point $D$ of the side $BC$ has $\lvert BD \rvert = 2 \lvert DC \rvert$, and the point $E$ of the side $CA$ has $\lvert CE \rvert = 3 \lvert EA \rvert$. The segments $AD$ and $BE$ cross at $P$. Find $\lvert AP \rvert / \lvert PD \rvert$ and $\lvert BP \rvert / \lvert PE \rvert$ in two ways: with areas, and with Menelaus's theorem.
:::

::: exercise exr:cev-van-aubel {level=2}
Let $P$ be a point inside the triangle $ABC$, and let the lines $AP$, $BP$, $CP$ meet the opposite sides at $D$, $E$, $F$. Prove van Aubel's relation
$$ \frac{\lvert AP \rvert}{\lvert PD \rvert} = \frac{\lvert AF \rvert}{\lvert FB \rvert} + \frac{\lvert AE \rvert}{\lvert EC \rvert} . $$
:::

::: exercise exr:cev-isotomic {level=2}
The cevians $AD$, $BE$, $CF$ pass through one point. Let $D'$, $E'$, $F'$ be the mirror images of $D$, $E$, $F$ in the midpoints of $BC$, $CA$, $AB$. Prove that $AD'$, $BE'$, $CF'$ pass through one point or are parallel.
:::

::: exercise exr:cev-ceva-from-menelaus {level=2}
Prove the direct part of @thm:cev-ceva for a point $P$ off the side lines with Menelaus's theorem only. Use the triangles $ABD$ and $ADC$.
:::

::: exercise exr:cev-menelaus-parallels {level=3}
Prove the direct part of @thm:cev-menelaus (a) without areas. Let the line through $C$ parallel to $AB$ meet the line $DE$ at $G$. Write $B - D = \lambda(C - D)$ and $A - E = \mu(C - E)$, and compare $F - B$ and $F - A$ with $G - C$.
:::

::: exercise exr:cev-outer-bisectors {level=3}
Let $ABC$ be a triangle with $a = \lvert BC \rvert$, $b = \lvert CA \rvert$, $c = \lvert AB \rvert$ and $b \ne c$.

(a) Prove that the outer bisector at $A$ meets $BC$ at a point $D$ with $\overline{BD}/\overline{DC} = -c/b$.

(b) If no two sides are equal, prove that the feet of the three outer bisectors lie on one line.

(c) Prove that $D$ and the feet of the inner bisectors at $B$ and $C$ lie on one line.
:::

::: exercise exr:cev-cevian-triangle {level=3}
The points $D$, $E$, $F$ are inside the sides $BC$, $CA$, $AB$, with $\overline{BD}/\overline{DC} = x$, $\overline{CE}/\overline{EA} = y$, $\overline{AF}/\overline{FB} = z$. Prove that
$$ \frac{[DEF]}{[ABC]} = \frac{1 + xyz}{(1 + x)(1 + y)(1 + z)} . $$
For $x = y = z$, when is the ratio $1/3$, and when is it $1/4$?
:::

::: exercise exr:cev-tangents {level=3}
Let $b \ne c$ in the triangle $ABC$. Prove that the tangent at $A$ to the circumcircle meets $BC$ at a point $X$ with $\overline{BX}/\overline{XC} = -(c/b)^2$. If no two sides are equal, prove that the three tangents at the vertices meet the opposite side lines at three collinear points.
:::

::: exercise exr:cev-quad-menelaus {level=3}
Let $ABCD$ be a quadrilateral. A line meets each of the lines $AB$, $BC$, $CD$, $DA$ at exactly one point, $P$, $Q$, $R$, $S$, and none of these points is a vertex. Prove that
$$ \frac{\overline{AP}}{\overline{PB}} \cdot \frac{\overline{BQ}}{\overline{QC}} \cdot \frac{\overline{CR}}{\overline{RD}} \cdot \frac{\overline{DS}}{\overline{SA}} = 1 . $$
:::

::: exercise exr:cev-routh {level=4}
With $D$, $E$, $F$ and $x$, $y$, $z$ as in @exr:cev-cevian-triangle, the cevians $AD$, $BE$, $CF$ bound a triangle (or meet at one point). Prove Routh's theorem: the ratio of its area to the area of $ABC$ is
$$ \frac{(xyz - 1)^2}{(xy + x + 1)(yz + y + 1)(zx + z + 1)} . $$
Find it for $x = y = z = 2$.
:::

::: exercise exr:cev-imo1961 {level=4 source=imo1961}
The point $P$ is inside the triangle $ABC$, and the lines $AP$, $BP$, $CP$ meet the opposite sides at $D$, $E$, $F$. Prove that at least one of the numbers $\lvert AP \rvert / \lvert PD \rvert$, $\lvert BP \rvert / \lvert PE \rvert$, $\lvert CP \rvert / \lvert PF \rvert$ is at most $2$, and at least one is at least $2$. (IMO 1961, Problem 4 [@imo1961].)
:::

::: exercise exr:cev-desargues-converse {level=4}
Let the triangles $ABC$ and $A'B'C'$ be in perspective from a line, and let no vertex of one triangle lie on a side line of the other. Prove that the lines $AA'$, $BB'$, $CC'$ pass through one point or are parallel.
:::

## Talk about it

- Ceva's product is $1$ and Menelaus's product is $-1$. Explain the two signs with the positions of the points, and say what @pit:cev-sign would cost you in a proof.
- The parallel cases took many lines in @thm:cev-ceva and @thm:cev-desargues. Discuss what a point at infinity would save, and what it would hide.
