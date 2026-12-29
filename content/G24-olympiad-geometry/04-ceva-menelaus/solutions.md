---
title: Solutions
---

## Answers to the checks

::: answer chk:cev-ratios
1. $[ABC] = \tfrac12 (1 \cdot 1 - 0 \cdot 0) = \tfrac12$, and $[ACB] = -\tfrac12$ by (b) of @lem:cev-signed-rules. The points $A$, $B$, $C$ run counterclockwise.
2. The ratio is negative, so $D$ is outside the segment $BC$. With a ruler that puts $B$ at $0$ and $C$ at $1$, the point $D$ at $d$ has $d/(1 - d) = -3$, so $d = 3/2$. So $C$ is between $B$ and $D$, and $\lvert CD \rvert = \tfrac12 \lvert BC \rvert$.
3. The point $P$ is off the side line $BC$, and it is not $A$. It is off $AB$ and $CA$ too: the median meets each of these lines only at $A$. Its foot is the midpoint $D$, so @eq:cev-area-ratio gives $[PAB]/[PCA] = \overline{BD}/\overline{DC} = 1$.
:::

::: answer chk:cev-ceva
1. $F$ is the midpoint of $AB$. The product is $1 \cdot 1 \cdot \overline{AF}/\overline{FB}$, and it must be $1$.
2. $(-2)(-2)\,\overline{AF}/\overline{FB} = 1$ gives $\overline{AF}/\overline{FB} = \tfrac14$. The ratio is positive, so $F$ is inside the side $AB$, with $\lvert AF \rvert = \tfrac15 \lvert AB \rvert$.
3. Three feet outside the sides give three negative ratios, and their product is negative. By @thm:cev-ceva the product is $1$.
:::

::: answer chk:cev-menelaus
1. No point. The product of the first two ratios is $1 \cdot 1 = 1$, so $DE \parallel AB$ by (b) of @thm:cev-menelaus.
2. $2 \cdot 3 \cdot \overline{AF}/\overline{FB} = -1$ gives $\overline{AF}/\overline{FB} = -\tfrac16$. The point $F$ is outside the segment $AB$, and $\lvert AF \rvert < \lvert FB \rvert$, so $A$ is between $F$ and $B$, with $\lvert FA \rvert = \tfrac15 \lvert AB \rvert$. Part (b) shows that $DE$ is not parallel to $AB$, as $2 \cdot 3 \ne 1$.
3. No. Three points inside the sides give three positive ratios, and their product is not $-1$.
:::

::: answer chk:cev-uses
1. $\overline{BD}/\overline{DC} = c/b = 4/5$ by @thm:smr-angle-bisector.
2. One foot. The foot $D$ from $A$ is inside $BC$, and the feet $E$ and $F$ are outside their sides (@prop:cev-centres (c)). One foot inside agrees with @ex:cev-positions.
3. If the angle at $C$ is right, the altitude from $A$ is the line $AC$, and its foot is the vertex $C$. The foot from $B$ is $C$ too. Then $\overline{BD}/\overline{DC}$ has the denominator $0$, and $AD$ is not a cevian.
:::

::: answer chk:cev-lines
1. The point $D$ is on $BC$ and on the fourth line. If $D = B$, then $B$ is on the lines $AB$, $BC$ and the fourth line, and three of the lines pass through one point. In the same way $D \ne C$.
2. $CA \parallel C'A'$. This is (c) of @thm:cev-desargues with the letters moved on by two.
3. The first paragraph. The lines $OA$ and $OB$ are not different, so the triangles are not in perspective from $O$, and $OAB$ is not a triangle. Also $AB = A'B'$, so the pair $AB$, $A'B'$ does not meet at one point.
:::

::: answer chk:cev-olympiad
1. For $r = \tfrac12$ the point $M$ is the vertex $G$ of the triangle $GCE$, and the theorem needs points that are not vertices.
2. The first step. In an acute triangle the foot $D$ is between $B$ and $C$. So $H$ is inside the triangle, the feet $E$ and $F$ are inside the sides, and all ratios are positive.
:::

## Solutions to the exercises

::: solution exr:cev-coordinates
$[ABC] = \tfrac12 (4 \cdot 3 - 0 \cdot 1) = 6$ and $[ACB] = -6$. With $B - P = (2, -1)$ and $C - P = (-1, 2)$ we get $[PBC] = \tfrac12 (4 - 1) = \tfrac32$. In the same way $[PCA] = \tfrac12 \big((-1)(-1) - 2(-2)\big) = \tfrac52$ and $[PAB] = \tfrac12 \big((-2)(-1) - (-1) \cdot 2\big) = 2$. The sum is $\tfrac32 + \tfrac52 + 2 = 6 = [ABC]$, as (d) says.

The point $P$ is off the three side lines $y = 0$, $y = 3x$ and $x + y = 4$. By @eq:cev-area-ratio, $\overline{BD}/\overline{DC} = [PAB]/[PCA] = 4/5$. So $D - B = \tfrac45 (C - D)$, and $D = \tfrac19 (5B + 4C) = (\tfrac83, \tfrac43)$. Check: $D = \tfrac43 P$ is on the line $AP$, and $\tfrac83 + \tfrac43 = 4$.
:::

::: solution exr:cev-third-point
The cevians meet or are parallel exactly when $2 \cdot \tfrac13 \cdot \overline{AF}/\overline{FB} = 1$, so $\overline{AF}/\overline{FB} = \tfrac32$ (@thm:cev-ceva). All three ratios are positive, so $D$, $E$, $F$ are inside the sides, and by the remark after @ex:cev-positions the cevians meet at a point inside the triangle. The point $F$ has $\lvert AF \rvert = \tfrac35 \lvert AB \rvert$.

The points $D$, $E$, $F'$ are collinear exactly when the product is $-1$ (@thm:cev-menelaus), so $\overline{AF'}/\overline{F'B} = -\tfrac32$. With $A$ at $0$ and $B$ at $1$ on a ruler, $f/(1 - f) = -\tfrac32$ gives $f = 3$. So $B$ is between $A$ and $F'$, and $\lvert BF' \rvert = 2 \lvert AB \rvert$.
:::

::: solution exr:cev-menelaus-numbers
Here $\overline{AF}/\overline{FB} = 1$ and $\overline{CE}/\overline{EA} = \tfrac12$. The line $EF$ is not parallel to $BC$, by (b) of @thm:cev-menelaus with the letters moved on, because $\tfrac12 \cdot 1 \ne 1$. So it meets $BC$ at a point $D$. If $D = B$, the line would be $FB = AB$, and $E$ would be on $AB$ and $CA$, so $E = A$. This is false, and in the same way $D \ne C$. By @thm:cev-menelaus, $\overline{BD}/\overline{DC} \cdot \tfrac12 \cdot 1 = -1$, so $\overline{BD}/\overline{DC} = -2$. With $B$ at $0$ and $C$ at $1$, $d/(1 - d) = -2$ gives $d = 2$. So $C$ is the midpoint of $BD$.
:::

::: solution exr:cev-parallel-side
By (b) of @thm:cev-menelaus, with the letters moved on by one, $EF \parallel BC$ gives $\overline{CE}/\overline{EA} \cdot \overline{AF}/\overline{FB} = 1$. Also $\overline{BD}/\overline{DC} = 1$. So the product of Ceva is $1$, and by @thm:cev-ceva the lines $AD$, $BE$, $CF$ meet at one point or are parallel.

Let $q = \overline{CE}/\overline{EA}$. If the lines are parallel, @eq:cev-parallel with $-k = 1$ gives $q = (1 - k)/k = -2$. Conversely, if $q = -2$, then $BE$ cannot meet $AD$, since @ex:cev-median would give $\overline{AP}/\overline{PD} = -1$. So the lines are parallel exactly when $q = -2$. Then $\overline{AF}/\overline{FB} = -\tfrac12$, and $A$ is the midpoint of $CE$ and of $BF$.
:::

::: solution exr:cev-masses
The points $D$ and $E$ are inside the sides, with $\overline{BD}/\overline{DC} = 2$ and $\overline{CE}/\overline{EA} = 3$. By @lem:ctr-cevians-cross the segments cross at a point $P$ inside the triangle.

*With areas.* Let $u = [PAB]$, $v = [PBC]$, $w = [PCA]$. By @eq:cev-area-ratio for the cevians from $A$ and from $B$, $u/w = 2$ and $v/u = 3$. So $u : v : w = 2 : 6 : 1$, and $u + v + w = [ABC]$ by (d) of @lem:cev-signed-rules. As in @ex:cev-two-cevians, $\overline{DA}/\overline{DP} = [ABC]/[PBC] = 9/6 = \tfrac32$. On a ruler with $D$ at $0$ and $P$ at $p$, the point $A$ is at $\tfrac32 p$. So $\overline{AP} = -\tfrac12 p$ and $\overline{PD} = -p$, and $\lvert AP \rvert / \lvert PD \rvert = \tfrac12$. In the same way $\overline{EB}/\overline{EP} = [ABC]/[PCA] = 9$, and $\lvert BP \rvert / \lvert PE \rvert = 8$.

*With Menelaus's theorem.* The line $BPE$ meets the side lines $AD$, $DC$, $CA$ of the triangle $ADC$ at $P$, $B$, $E$, none of them a vertex. On a ruler of $BC$ with $B$ at $0$, $D$ at $2$ and $C$ at $3$, $\overline{DB}/\overline{BC} = -\tfrac23$. So
$$ \frac{\overline{AP}}{\overline{PD}} \cdot \left(-\frac23\right) \cdot 3 = -1 , \qquad \frac{\overline{AP}}{\overline{PD}} = \frac12 . $$
The line $APD$ meets the side lines of the triangle $BEC$ at $P$, $A$, $D$. Here $\overline{EA}/\overline{AC} = -\tfrac14$ and $\overline{CD}/\overline{DB} = \tfrac12$, so $\overline{BP}/\overline{PE} \cdot (-\tfrac14) \cdot \tfrac12 = -1$, and $\overline{BP}/\overline{PE} = 8$.

The numbers $v = 6$, $w = 1$, $u = 2$ are the *masses* at $A$, $B$, $C$: the ratio $\lvert AP \rvert / \lvert PD \rvert$ is $(w + u)/v$, and $\lvert BP \rvert / \lvert PE \rvert$ is $(u + v)/w$. Chapter 9 makes these masses into coordinates.
:::

::: solution exr:cev-van-aubel
The point $P$ is inside the triangle, so it is off the side lines, and the three feet are inside the sides. Let $u = [PAB]$, $v = [PBC]$, $w = [PCA]$; they have the sign of $[ABC]$, and $u + v + w = [ABC]$. By @eq:cev-area-ratio with the letters moved on, $\overline{AF}/\overline{FB} = w/v$ and $\overline{CE}/\overline{EA} = v/u$, so $\overline{AE}/\overline{EC} = u/v$. As in @ex:cev-two-cevians, $\overline{DA}/\overline{DP} = [ABC]/[PBC] = (u + v + w)/v$. If $\overline{DA} = \lambda\,\overline{DP}$, then $\overline{AP} = (1 - \lambda)\overline{DP}$ and $\overline{PD} = -\overline{DP}$, so $\overline{AP}/\overline{PD} = \lambda - 1 = (u + w)/v$. This is $w/v + u/v$. All the ratios are positive, so they are the quotients of the lengths.
:::

::: solution exr:cev-isotomic
Take a ruler on $BC$ with $B$, $C$, $D$ at $b$, $c$, $d$. The mirror image of $D$ in the midpoint is at $b + c - d$. So $\overline{BD'} = c - d = \overline{DC}$ and $\overline{D'C} = d - b = \overline{BD}$, and
$$ \frac{\overline{BD'}}{\overline{D'C}} = \frac{\overline{DC}}{\overline{BD}} . $$
Also $D' \ne B$ and $D' \ne C$, because $D \ne C$ and $D \ne B$. The same holds for $E'$ and $F'$. So the product of the three new ratios is the inverse of the old product, which is $1$ by @thm:cev-ceva. By the converse, $AD'$, $BE'$, $CF'$ meet at one point or are parallel. For the touch points of the incircle, the point of the new lines is the *Nagel point* (Chapter 5).
:::

::: solution exr:cev-ceva-from-menelaus
Let $AD$, $BE$, $CF$ pass through $P$. The triangle $ABD$ has the side lines $BD = BC$, $DA$ and $AB$. The line $CF$ meets them at $C$, $P$, $F$. None of them is a vertex: $C \ne B, D$; $P \ne A, D$, because $P$ is off $AB$ and $BC$; and $F \ne A, B$. By @thm:cev-menelaus,
$$ \frac{\overline{BC}}{\overline{CD}} \cdot \frac{\overline{DP}}{\overline{PA}} \cdot \frac{\overline{AF}}{\overline{FB}} = -1 . $$
In the triangle $ADC$, the line $BE$ meets the side lines $DC$, $CA$, $AD$ at $B$, $E$, $P$, so
$$ \frac{\overline{DB}}{\overline{BC}} \cdot \frac{\overline{CE}}{\overline{EA}} \cdot \frac{\overline{AP}}{\overline{PD}} = -1 . $$
Multiply. The factor $\overline{BC}$ cancels, and $\overline{DB}/\overline{CD} = \overline{BD}/\overline{DC}$. Also $\frac{\overline{DP}}{\overline{PA}} \cdot \frac{\overline{AP}}{\overline{PD}} = (-1)(-1) = 1$. So the product of Ceva is $1$.
:::

::: solution exr:cev-menelaus-parallels
Let $D$, $E$, $F$ be points of the side lines $BC$, $CA$, $AB$ on one line $\ell$, none of them a vertex. The lines $BC$ and $CA$ meet only at $C$, so $D \ne E$, and $\ell$ is the line $DE$. The line $\ell$ is not $AB$, since $D$ is on $BC$ and $D \ne B$. So $\ell$ meets $AB$ only at $F$, and $\ell$ is not parallel to $AB$. Let $g$ be the line through $C$ parallel to $AB$. If $\ell$ were parallel to $g$ or equal to it, then $\ell$ would be parallel to $AB$. So $\ell$ meets $g$ at one point $G$. Also $G \ne C$: the line $\ell$ is not $BC$, since $E$ is not on $BC$, so it meets $BC$ only at $D \ne C$.

Let $\lambda$ be the number with $B - D = \lambda(C - D)$, and put $F_1 = D + \lambda(G - D)$. The point $F_1$ is on $\ell$, because $D$ and $G$ are. Also $F_1 - B = \lambda(G - C)$, and $G - C$ is a multiple of $B - A$, because $g \parallel AB$ (@prop:dan-laws (iii) and @lem:dan-direction (a)). So $F_1$ is on $AB$. Thus $F_1 = F$, and $F - B = \lambda(G - C)$. In the same way, with $A - E = \mu(C - E)$, the point $E + \mu(G - E)$ is $F$, and $F - A = \mu(G - C)$. Here $\lambda \ne 0$ and $\mu \ne 0$, since $D \ne B$ and $E \ne A$.

Now read the directed lengths. Let $G - C = s w$ for a unit vector $w$ of $AB$, with $s \ne 0$. Then $\overline{AF} = \mu s$ and $\overline{FB} = -\lambda s$. Also $\overline{DB} = \lambda\,\overline{DC}$ and $\overline{EA} = \mu\,\overline{EC}$. So
$$ \frac{\overline{BD}}{\overline{DC}} \cdot \frac{\overline{CE}}{\overline{EA}} \cdot \frac{\overline{AF}}{\overline{FB}} = (-\lambda) \cdot \left(-\frac1\mu\right) \cdot \left(-\frac{\mu}{\lambda}\right) = -1 . $$
:::

::: solution exr:cev-outer-bisectors
(a) Let $u = (B - A)/c$ and $v = (C - A)/b$. These are unit vectors, and $u \ne \pm v$, because $A$, $B$, $C$ are not collinear. The points $A$, $A + u$, $A + u + v$, $A + v$ form a rhombus, and its diagonal from $A$ bisects the angle, so the inner bisector has the direction $u + v$. Since $(u + v) \cdot (u - v) = \lvert u \rvert^2 - \lvert v \rvert^2 = 0$, the outer bisector $\ell$ has the direction $u - v$.

Use the bracket of Section 4.1, with $X = A$ and $Y = A + u - v$ on $\ell$. Then $2[XYB] = [u - v, cu] = c[u, v]$ and $2[XYC] = [u - v, bv] = b[u, v]$, and $[u, v] \ne 0$. The line $\ell$ is parallel to $BC$ exactly when $[u - v, C - B] = 0$. Here $C - B = bv - cu$, and $[u - v, bv - cu] = (b - c)[u, v] \ne 0$. So $\ell$ meets $BC$ at exactly one point $D$, and $D \ne C$ since $[XYC] \ne 0$. By (a) of @lem:cev-area-ratio, $\overline{DB}/\overline{DC} = c/b$, so $\overline{BD}/\overline{DC} = -c/b$.

(b) The feet $D$, $E$, $F$ of the outer bisectors give $(-c/b)(-a/c)(-b/a) = -1$. No foot is a vertex, so they are collinear by @thm:cev-menelaus.

(c) The inner bisectors at $B$ and $C$ meet $CA$ and $AB$ at $E_1$ and $F_1$, with $\overline{CE_1}/\overline{E_1A} = a/c$ and $\overline{AF_1}/\overline{F_1B} = b/a$ (@thm:smr-angle-bisector). The product with $-c/b$ is $-1$, so $D$, $E_1$, $F_1$ are collinear. Here only $b \ne c$ is needed.
:::

::: solution exr:cev-cevian-triangle
From $\overline{BD}/\overline{DC} = x$ we get $D - B = x(C - D)$, so $D = \frac{1}{1 + x} B + \frac{x}{1 + x} C$. In the same way $E = \frac{1}{1 + y} C + \frac{y}{1 + y} A$ and $F = \frac{1}{1 + z} A + \frac{z}{1 + z} B$. By (b) and (e) of @lem:cev-signed-rules, $[DEF]$ is linear in each of the three points. Expand it in this way. We get eight terms $[XYZ]$ with $X \in \{B, C\}$, $Y \in \{C, A\}$ and $Z \in \{A, B\}$. A term with two equal points is $0$ by (a). Only $[BCA]$ and $[CAB]$ remain, and both are $[ABC]$. Their coefficients are $\frac{1}{(1 + x)(1 + y)(1 + z)}$ and $\frac{xyz}{(1 + x)(1 + y)(1 + z)}$. This proves the formula.

For $x = y = z$ the ratio is $\frac{1 + x^3}{(1 + x)^3} = \frac{1 - x + x^2}{(1 + x)^2}$. It is $\tfrac13$ when $2x^2 - 5x + 2 = 0$, so for $x = 2$ and for $x = \tfrac12$. It is $\tfrac14$ when $3(x - 1)^2 = 0$, so only for $x = 1$, the triangle of the midpoints. For all other $x$ the ratio is larger than $\tfrac14$.

The computation does not use that the points are inside the sides. For points of the side lines that are not vertices, it gives $[DEF] = 0$ exactly when $xyz = -1$. This is Menelaus's theorem again.
:::

::: solution exr:cev-tangents
Let $O$ be the centre and $R$ the radius, and put $A - O = R e$ with $\lvert e \rvert = 1$. The tangent $t$ at $A$ is perpendicular to $OA$ (@thm:cir-tangent-radius), so it is the set of points $Q$ with $(Q - O) \cdot e = R$. Put $f(Q) = R - (Q - O) \cdot e$. This function is $0$ exactly on $t$, and along a line it is a polynomial of degree at most $1$ in the ruler.

For a point $Q$ of the circle, $\lvert AQ \rvert^2 = \lvert Q - O \rvert^2 - 2R(Q - O) \cdot e + R^2 = 2R f(Q)$. So $f(B) = c^2/(2R)$ and $f(C) = b^2/(2R)$. These values are different, so $f$ is not constant on $BC$, and $BC$ is not parallel to $t$. So $t$ meets $BC$ at one point $X$, with $f(X) = 0$. On a ruler of $BC$, $f$ is $\alpha s + \beta$ with $\alpha \ne 0$, and so
$$ \frac{\overline{XB}}{\overline{XC}} = \frac{f(B)}{f(C)} = \frac{c^2}{b^2} , \qquad \frac{\overline{BX}}{\overline{XC}} = -\frac{c^2}{b^2} . $$
The point $X$ is not $B$ or $C$, because $f(B)$ and $f(C)$ are not $0$. If no two sides are equal, the three points give the product $(-c^2/b^2)(-a^2/c^2)(-b^2/a^2) = -1$, so they are collinear by @thm:cev-menelaus.
:::

::: solution exr:cev-quad-menelaus
Call the line $\ell$. The vertices are not on $\ell$: if $A$ were on $\ell$, then $\ell$ would meet $AB$ at $A$, and $P = A$. So $\ell \ne AC$, and $\ell$ meets $AC$ at one point $T$ or is parallel to it.

If $\ell$ meets $AC$ at $T$, then $T \ne A, C$. By @thm:cev-menelaus in the triangles $ABC$ and $ACD$,
$$ \frac{\overline{AP}}{\overline{PB}} \cdot \frac{\overline{BQ}}{\overline{QC}} \cdot \frac{\overline{CT}}{\overline{TA}} = -1 , \qquad \frac{\overline{CR}}{\overline{RD}} \cdot \frac{\overline{DS}}{\overline{SA}} \cdot \frac{\overline{AT}}{\overline{TC}} = -1 . $$
Multiply; the factors with $T$ give $1$. If $\ell \parallel AC$, then (b) of @thm:cev-menelaus in the two triangles gives $\frac{\overline{AP}}{\overline{PB}} \cdot \frac{\overline{BQ}}{\overline{QC}} = 1$ and $\frac{\overline{CR}}{\overline{RD}} \cdot \frac{\overline{DS}}{\overline{SA}} = 1$. In both cases the product is $1$.
:::

::: hint exr:cev-routh
Let $P = AD \cap BE$. From @eq:cev-area-ratio, $[PBC] : [PCA] : [PAB] = xy : 1 : x$. Prove with the method of @exr:cev-van-aubel that $P = (xyA + B + xC)/(xy + x + 1)$. Move the letters on for the other two corners, and expand the area as in @exr:cev-cevian-triangle. The determinant of the coefficients is $(xyz - 1)^2$. For $x = y = z = 2$ the ratio is $49/343 = 1/7$.
:::

::: hint exr:cev-imo1961
Let $\alpha = [PBC]$, $\beta = [PCA]$, $\gamma = [PAB]$. As in @exr:cev-van-aubel, $\lvert AP \rvert / \lvert PD \rvert = (\beta + \gamma)/\alpha = [ABC]/\alpha - 1$, and in the same way for $B$ and $C$. The quotients $\alpha/[ABC]$, $\beta/[ABC]$, $\gamma/[ABC]$ are positive and have the sum $1$. So the smallest is at most $\tfrac13$ and the largest is at least $\tfrac13$.
:::

::: hint exr:cev-desargues-converse
Let the pairs of side lines meet at $X$, $Y$, $Z$ on one line. The triangles $ZBB'$ and $YCC'$ are in perspective from $X$: the lines $YZ$, $BC$, $B'C'$ pass through $X$. Check each condition of @def:cev-perspective with the hypothesis on the vertices. If $BB'$ meets $CC'$ at $O$, then (a) of @thm:cev-desargues puts $O$, $A'$, $A$ on one line, since $B'Z \cap C'Y = A'$ and $ZB \cap YC = A$. If $BB' \parallel CC'$, then (b) gives $AA' \parallel BB'$.
:::
