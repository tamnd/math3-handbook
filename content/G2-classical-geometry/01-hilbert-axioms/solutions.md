---
title: Solutions
---

## Check yourself

::: answer chk:hax-euclid
1. No. A common point has $y = x$ and $2x^2 = 1$, so $x^2 = 1/2$, and no rational number has this square.
2. There is a line $\ell$ and a point $P$ not on $\ell$ such that at least two lines through $P$ are parallel to $\ell$.
3. The first: things equal to the same thing are equal to one another. It turns $AC = AB$ and $BC = AB$ into $AC = BC$.
:::

::: answer chk:hax-incidence
1. Yes. The pairs from $\{ 1, 2, 3 \}$ lie on the first line, and the pairs with $4$ on the other three, each on one line. Each line has two points, and $1$, $2$, $4$ are not collinear. There are no parallels: the first line meets each other line, and the other three meet at $4$.
2. The line $\{ B, C \}$.
3. I1. Two antipodal points, such as the poles, lie on infinitely many great circles.
:::

::: answer chk:hax-betweenness
1. The points $(1, 1)$ and $(3, 3)$. The point $(-1, -1)$ is not on the ray, since $(0, 0)$ is between it and $(2, 2)$.
2. In $\mathbb{R}^2$ take $A = (0, 0)$, $B = (2, 0)$, $C = (0, 2)$ and the line $y = x$. It meets $AB$ and $AC$ at $A$ and $BC$ at $(1, 1)$. The lemma assumes that the line passes through no corner.
3. They are on the same side, since a line has only two sides.
:::

::: answer chk:hax-congruence
1. C1. It gives exactly one such point on the ray, other than $C$.
2. $AB \cong AC$ and $BM \cong CM$. The angles at $B$ and $C$ are congruent by @thm:hax-isosceles, and they are the angles $\angle ABM$ and $\angle ACM$. So SAS gives $ABM \cong ACM$.
3. The exterior angle at $C$ is the supplement of a right angle, so it is a right angle, and by @thm:hax-exterior-angle it is greater than the angle at $A$.
:::

::: answer chk:hax-neutral
1. Its measure is at most $180 - 40 - 75 = 65$. In $\mathbb{R}^2$ it is exactly $65$.
2. The angle at $A$ is $\angle CAM = 30$, the angle at $E$ is congruent to $\angle BAM = 30$, and the angle at $C$ is $60 + 60 = 120$.
3. It needs a natural number $n$ with $\alpha / 2^n < \varepsilon$. Such an $n$ exists for positive real numbers. In a field with infinitely small positive elements it may not exist.
:::

::: answer chk:hax-cartesian
1. $d_T = 3 + 2 = 5$, and the Euclidean distance is $\sqrt{9 + 4} = \sqrt{13}$.
2. With $f(x, y) = 2x - y - 1$, $f(0, 0) = -1$ and $f(2, 1) = 2$. The signs are opposite, so yes; the common point is $(2/3, 1/3)$.
3. The ray is $(s, 2s)$ with $s \ge 0$, and $d_T = 3s = 6$ gives $(2, 4)$.
:::

::: answer chk:hax-finite-models
1. $25$ points, $30$ lines, and $6$ lines through each point.
2. The parallel has the slope $3$, so it is $y = 3x + b$ with $2 = 3 + b$. Thus $b = -1 = 4$, and the line is $y = 3x + 4$.
3. $a \cdot a = a + 1$. Next, $(a + 1)^2 = a^2 + 2a + 1 = a^2 + 1 = a$. Last, $a(a + 1) = 1$, so the inverse of $a$ is $a + 1$.
:::

## Exercises

::: solution exr:hax-four-point
Let $\{ X, Y \}$ be a line and $P$ a point off it, and let $Q$ be the fourth point. The lines through $P$ are $PX$, $PY$ and $PQ$. The first two meet $\{ X, Y \}$, and $\{ P, Q \}$ does not. So there is exactly one parallel. The classes of parallel lines are $\{ AB, CD \}$, $\{ AC, BD \}$ and $\{ AD, BC \}$.
:::

::: solution exr:hax-two-lines
If two distinct lines had two common points $A \ne B$, then two lines would contain both $A$ and $B$. This contradicts the uniqueness in I1.
:::

::: solution exr:hax-point-two-lines
Let $P$ be a point. By I3 there is a point $Q \ne P$, and I1 gives the line $PQ$. By I3 not all points lie on $PQ$, so there is a point $R$ off it. The line $PR$ differs from $PQ$, and both pass through $P$.
:::

::: solution exr:hax-f3-plane
The lines through $(0, 0)$ are $y = 0$ with $(0, 0)$, $(1, 0)$, $(2, 0)$; $y = x$ with $(0, 0)$, $(1, 1)$, $(2, 2)$; $y = 2x$ with $(0, 0)$, $(1, 2)$, $(2, 1)$; and $x = 0$ with $(0, 0)$, $(0, 1)$, $(0, 2)$. For the second part, $m = (0 - 1)/(2 - 1) = -1 = 2$ and $b = 1 - 2 = 2$, so the line is $y = 2x + 2$, with the points $(0, 2)$, $(1, 1)$, $(2, 0)$.
:::

::: solution exr:hax-seven-points
Let $P$ be a point. Some line $\ell$ misses $P$. Indeed, take three points $A$, $B$, $C$ that are not collinear. If the lines $AB$ and $AC$ both held $P \ne A$, they would be equal. So one of the lines $AB$, $AC$, $BC$ misses $P$, or $P = A$ and $BC$ misses it.

Each line through $P$ meets $\ell$ in one point, and two lines through $P$ meet $\ell$ in different points, since otherwise they would be equal. Each point $Q$ of $\ell$ gives the line $PQ$. So exactly three lines pass through $P$. Each point other than $P$ lies on exactly one of them, and each of them has two points other than $P$. So there are $1 + 3 \cdot 2 = 7$ points. Each point lies on three lines and each line has three points, so the number $L$ of lines satisfies $3L = 7 \cdot 3$, and $L = 7$.
:::

::: solution exr:hax-isosceles-converse
Compare $ABC$ with the same triangle read as $ACB$. The side $BC$ corresponds to $CB$, the angle at $B$ to the angle at $C$, and the angle at $C$ to the angle at $B$. These pairs are congruent, so ASA gives $ABC \cong ACB$. In particular $AB \cong AC$.
:::

::: solution exr:hax-summit-angles
The triangles $DAB$ and $CBA$ have $AD \cong BC$, the common side $AB$, and right angles at $A$ and $B$. By SAS, $BD \cong AC$. The triangles $ADC$ and $BCD$ then have $AD \cong BC$, the common side $CD$, and $AC \cong BD$. By SSS they are congruent, so $\angle ADC \cong \angle BCD$.
:::

::: solution exr:hax-taxicab-circle
1. The set is $\lvert x \rvert + \lvert y \rvert = 1$. In the first quadrant it is the segment $x + y = 1$ from $(1, 0)$ to $(0, 1)$, and the other quadrants give the other three sides. It is a square with the corners $(1, 0)$, $(0, 1)$, $(-1, 0)$, $(0, -1)$.
2. Take the centres $(0, 0)$ and $(1, 1)$. Both circles contain the segment $x + y = 1$ with $0 \le x \le 1$: the first by part 1, and the second because there $\lvert x - 1 \rvert + \lvert y - 1 \rvert = 2 - x - y = 1$.
:::

::: solution exr:hax-n-squared
Let $P$ be a point. By part 2, $n + 1$ lines pass through $P$, and by part 1 each has $n - 1$ points other than $P$. Two of these lines share only $P$, and each point $Q \ne P$ is on the line $PQ$. So there are $1 + (n + 1)(n - 1) = n^2$ points.
:::

::: solution exr:hax-crossbar-proof
By B2 there is a point $E$ with $A$ between $C$ and $E$. The line $AD$ passes through none of $E$, $B$, $C$, since it meets the lines $AC$ and $AB$ only at $A$. It meets the segment $EC$ at $A$. By Pasch's axiom it meets the segment $EB$ or the segment $BC$. Let $r$ be the ray from $A$ through $D$, and $r'$ the opposite ray.

Points of $r$ other than $A$ are on the side of the line $AB$ that holds $D$, hence $C$. Points of the segment $EB$ other than $B$ are on the side of $AB$ that holds $E$, which is the other side. So $r$ misses $EB$. Points of $r'$ other than $A$ are on the other side of $AB$ from $C$, and points of $BC$ other than $B$ are on the side of $C$; so $r'$ misses $BC$. In the same way, with the line $AC$, $r'$ is on the other side from $B$, while $EB$ minus $E$ is on the side of $B$; so $r'$ misses $EB$.

So the line $AD$ meets $BC$, at a point of $r$. This point is not $B$ or $C$, since neither is on the line $AD$, so it is between $B$ and $C$.
:::

::: solution exr:hax-summit-obtuse
The diagonal $AC$ cuts $ABCD$ into the triangles $ABC$ and $ACD$. Since it lies in the interior of the angles at $A$ and $C$, the four angles of $ABCD$ have the same sum as the six angles of the two triangles. By @thm:hax-saccheri-legendre this sum is at most $360$. The angles at $A$ and $B$ are $90$, and the summit angles are congruent by @exr:hax-summit-angles, with a measure $\gamma$. So $180 + 2\gamma \le 360$, and $\gamma \le 90$.
:::

::: solution exr:hax-rectangle
1. As in @exr:hax-summit-obtuse, the angle sum of the quadrilateral is the sum for two triangles, now $360$. So $180 + 2\gamma = 360$, and the summit angles are right.
2. A diagonal cuts the rectangle into two triangles. Their angle sums are at most $180$ each and add up to $360$, so both are $180$. By the quoted fact, each triangle has the angle sum $180$.
:::

::: solution exr:hax-pasch-independent
1. The points and lines are those of $\mathbb{R}^2$, so I1 to I3 hold. On each line, betweenness comes from the order of $\mathbb{R}$ through a bijection: the parameter on the usual lines, and $s \mapsto \varphi(s)$ on $m$. B1 and B3 are facts about three distinct real numbers. For B2 on $m$, given $P(r) \ne P(s)$, take $u$ with $\varphi(u) = 2\varphi(s) - \varphi(r)$, which exists because $\varphi$ is a bijection.
2. The line $\ell$ passes through none of $A$, $B$, $C$, and it meets $AB$ at $(0, 0)$. The line $BC$ is $y = -1$, which misses $\ell$. The line $AC$ is $m$, with $A = P(0)$ and $C = P(2)$, and it meets $\ell$ at $P(1)$. Now $\varphi(1) = 3$ is not between $\varphi(0) = 0$ and $\varphi(2) = 2$, so $P(1)$ is not in the segment $AC$.
:::

::: solution exr:hax-separation-collinear
Write $\sim$ as in the proof of @thm:hax-plane-separation. As there, choose a point $D$ of $\ell$ off $m$ and a point $E$ with $A$ between $D$ and $E$. Then $A \sim E$ and $E$ is off $m$. Since $A \not\sim B$ and $A \sim E$, transitivity gives $E \not\sim B$. The points $E$, $B$, $C$ are not collinear, and $\ell$ meets $EB$ and $BC$, so by @lem:hax-pasch-two-sides it misses $EC$, and $E \sim C$. Then $A \sim E \sim C$ gives $A \sim C$.
:::

::: hint exr:hax-affine-search
An affine plane of order $3$ has $12$ lines of $3$ points. Add lines one at a time: the next line holds the first pair of points that no line holds yet, and a line is refused when it would hold a pair twice. The search finds $840$ planes on the points $0$ to $8$, and they are all isomorphic to the plane over $\mathbb{F}_3$. For order $4$, first fix the five lines through $0$ and one class of parallels. The search then shows that each plane of order $4$ is isomorphic to the plane over the field with four elements.
:::

::: hint exr:hax-pasch-interior
By @thm:hax-crossbar, the ray from $A$ through $D$ meets $BC$ at a point $F$, and $D$ is between $A$ and $F$. If $F$ is on the line, it meets $BC$. Otherwise apply Pasch's axiom to the triangle $ABF$. Then use @lem:hax-pasch-two-sides.
:::

::: hint exr:hax-saccheri-acute
SAS for $DAM$ and $CBM$, and then SSS for $DNM$ and $CNM$, show that $MN$ is perpendicular to $CD$, and also to $AB$. So $AMND$ has right angles at $A$, $M$, $N$ and an acute angle at $D$. If $ND \cong MA$, then $AMND$ is a Saccheri quadrilateral with base $MN$, so its angles at $A$ and $D$ are congruent, which is false. If $ND$ is shorter, take $A'$ between $M$ and $A$ with $MA' \cong ND$. In the Saccheri quadrilateral $MNDA'$, the angle at $A'$ is an exterior angle of the triangle $AA'D$, so it is greater than a right angle. But it is congruent to $\angle NDA'$, which is smaller than the acute angle at $D$.
:::

::: hint exr:hax-non-archimedean
1. The $n$ segments end at $(n, 0)$, and $n < t$ for each $n$.
2. Use induction with $s_1 = 1/t$. The step from $s_k \le 2k/t$ to $s_{k+1} \le 2(k + 1)/t$ reduces to $4k(k + 1) \le t^2$.
3. A degree measure would give $\alpha$ a measure $x > 0$. The angles of part 2 have tangents less than $1$, so they are less than $45$, and $kx < 45$ for each $k$. No positive real number does this.
:::
