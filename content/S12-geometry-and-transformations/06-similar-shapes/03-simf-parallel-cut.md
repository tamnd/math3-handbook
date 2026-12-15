---
title: A line parallel to one side
---

This section proves the basic fact of enlargements, @prop:simf-basic. The main step is a fact about one triangle and one line, and its proof uses areas. Euclid proved it in the same way, in Book VI of the *Elements*.

## The parallel cut

@fig:simf-cut shows a triangle $ABC$ and a line parallel to the side $BC$. The line cuts the side $AB$ at $D$ and the side $AC$ at $E$.

::: figure fig:simf-cut {fig=s12-simf-cut width=0.5}
The segment $DE$ is parallel to the side $BC$. The arrows mark the two parallel segments. Here $D$ and $E$ are 0.6 of the way from $A$ to $B$ and from $A$ to $C$.
:::

::: theorem thm:simf-parallel-cut (The parallel cut)
In the triangle $ABC$, let $D$ be a point between $A$ and $B$, and let $E$ be a point between $A$ and $C$. If $DE$ is parallel to $BC$, then
$$
\frac{AD}{AB} = \frac{AE}{AC}.
$$
:::

The proof compares the areas of four triangles. It uses the rule of S7 for the area of a triangle: half the base times the height (@prop:cutm-triangle). Two triangles with the same height have areas in the ratio of their bases. The first step is the one in @fig:simf-areas.

::: figure fig:simf-areas {fig=s12-simf-areas width=0.85}
(a) The triangle $DBE$ and its height from $B$ to the line $DE$. (b) The triangle $DCE$ and its height from $C$ to the line $DE$. The two triangles have the base $DE$ and the same height, because $BC$ is parallel to $DE$.
:::

::: proof
Step 1. The triangles $DBE$ and $DCE$ have the same area. They have the same base $DE$. Let $H$ and $K$ be the feet of the perpendiculars from $B$ and from $C$ to the line $DE$. The lines $BH$ and $CK$ are both perpendicular to $DE$, so they are parallel, by @cor:apl-two-perpendiculars. The line $HK$ is the line $DE$, which is parallel to $BC$. So $BHKC$ is a parallelogram, and $BH = CK$ by @thm:cng-parallelogram. The two heights are equal.

Step 2. The segment $ED$ cuts the triangle $ABE$ into the triangles $ADE$ and $DBE$. The segment $DE$ cuts the triangle $ACD$ into the triangles $ADE$ and $DCE$. By Step 1, the triangles $ABE$ and $ACD$ have the same area.

Step 3. The triangles $ADE$ and $ABE$ have the bases $AD$ and $AB$ on one line, and the same height from $E$ to this line. So
$$
\frac{\text{area of } ADE}{\text{area of } ABE} = \frac{AD}{AB}.
$$
In the same way, $ADE$ and $ACD$ have the bases $AE$ and $AC$ on one line, and the same height from $D$:
$$
\frac{\text{area of } ADE}{\text{area of } ACD} = \frac{AE}{AC}.
$$
The two left sides are equal, by Step 2. So $AD \div AB = AE \div AC$.
:::

The converse is true too. If a line cuts two sides in the same ratio, it is parallel to the third side.

::: proposition prop:simf-converse (The converse of the parallel cut)
In the triangle $ABC$, let $D$ be a point between $A$ and $B$, and $E$ a point between $A$ and $C$. If $AD \div AB = AE \div AC$, then $DE$ is parallel to $BC$.
:::

::: proof
By @thm:apl-one-parallel there is one line through $D$ parallel to $BC$. This line enters the triangle at $D$, and it cannot meet $BC$, so it leaves the triangle through the side $AC$, at a point $E'$. By @thm:simf-parallel-cut, $AE' \div AC = AD \div AB$, and this is $AE \div AC$. So $AE' = AE$. The points $E$ and $E'$ are on the segment $AC$ at the same distance from $A$, so $E' = E$. The parallel through $D$ passes through $E$.
:::

## The third side

The parallel cut gives the ratio on two sides. The third side has the same ratio. @fig:simf-third-side shows the extra line of the proof.

::: figure fig:simf-third-side {fig=s12-simf-third-side width=0.5}
The line through $E$ parallel to $AB$ meets $BC$ at $F$. The quadrilateral $DBFE$ is a parallelogram, so $DE = BF$.
:::

::: corollary cor:simf-third-side (The third side)
In @thm:simf-parallel-cut,
$$
\frac{AD}{AB} = \frac{AE}{AC} = \frac{DE}{BC}.
$$
:::

::: proof
The line through $E$ parallel to $AB$ cannot meet the side $AB$, so it leaves the triangle through the side $BC$, at a point $F$. Use @thm:simf-parallel-cut in the triangle $CAB$, with the line $EF$ parallel to $AB$:
$$
\frac{CF}{CB} = \frac{CE}{CA}.
$$
Then $BF \div BC = 1 - CF \div CB = 1 - CE \div CA = AE \div AC$. In $DBFE$ the side $DB$ is parallel to $FE$, and $DE$ is parallel to $BF$. So $DBFE$ is a parallelogram, and $DE = BF$ by @thm:cng-parallelogram. So $DE \div BC = BF \div BC = AE \div AC$.
:::

So the triangle $ADE$ is the image of $ABC$ under the enlargement from $A$ with the scale factor $k = AD \div AB$. Each side of $ADE$ is $k$ times the matching side of $ABC$.

::: example ex:simf-cut-numbers (Find the missing lengths)
In the triangle $ABC$, the segment $DE$ is parallel to $BC$, with $D$ on $AB$ and $E$ on $AC$. Also $AD = 3$ cm, $DB = 2$ cm, $AC = 10$ cm and $BC = 8$ cm. Find $AE$ and $DE$.

Step 1. $AB = 3 + 2 = 5$ cm, so $AD \div AB = 3 \div 5 = 0.6$.

Step 2. By @thm:simf-parallel-cut, $AE = 0.6 \times 10 = 6$ cm.

Step 3. By @cor:simf-third-side, $DE = 0.6 \times 8 = 4.8$ cm.
:::

## The proof of the basic fact

Now we prove @prop:simf-basic, in three steps. Let the enlargement have the centre $O$ and the scale factor $k$. When $k = 1$ nothing moves, so let $k$ be different from 1.

Step 1. Lengths and parallels. Let $A$ and $B$ go to $A'$ and $B'$. First let $O$, $A$ and $B$ not lie on one line, and let $k$ be more than 1. Then $A$ is between $O$ and $A'$, and $B$ is between $O$ and $B'$, with
$$
\frac{OA}{OA'} = \frac{OB}{OB'} = \frac{1}{k}.
$$
In the triangle $OA'B'$, @prop:simf-converse shows that $AB$ is parallel to $A'B'$, and @cor:simf-third-side gives $AB \div A'B' = 1 \div k$. So $A'B' = k \times AB$. When $k$ is less than 1, the points $A'$ and $B'$ are between $O$ and $A$, $B$, and the same steps in the triangle $OAB$ give $A'B' \div AB = k$.

If $O$, $A$ and $B$ lie on one line, then $A'$ and $B'$ lie on it too. When $A$ and $B$ are on the same ray from $O$, with $A$ nearer, $A'B' = OB' - OA' = k \times OB - k \times OA = k \times AB$. When they are on opposite rays, $A'B' = OA' + OB' = k \times AB$.

Step 2. The grid rule. We prove @prop:simf-origin. Let $P = (x, y)$. If $P$ is on the $x$-axis, then $P'$ is on the same half of the axis, $k$ times as far from $O$, so $P' = (kx, 0)$. Points on the $y$-axis work in the same way. Otherwise let $X = (x, 0)$, so that $XP$ is upright. The enlargement takes $X$ to $X' = (kx, 0)$. By Step 1, $X'P'$ is parallel to $XP$, so it is upright too, and $X'P' = k \times XP$. The point $P'$ is on the ray $OP$, on the same side of the $x$-axis as $P$. So $P' = (kx, ky)$.

Step 2 uses only Step 1. So from now on we may use @prop:simf-origin, @prop:simf-any-centre and @prop:simf-two-centres.

Step 3. Segments and angles. By @prop:simf-two-centres, the enlargement from $O$ is the enlargement from $A$ with the same $k$, followed by a slide. The enlargement from $A$ takes each point $X$ of the segment $AB$ to the point of the ray $AB$ at the distance $k \times AX$ from $A$. So it takes the segment $AB$ onto the segment $AB_1$ with $AB_1 = k \times AB$. The slide takes this segment onto a segment, by @thm:mov-line. So the image of the segment $AB$ is the segment $A'B'$.

For an angle $ABC$, use the centre $B$ in the same way. The enlargement from $B$ takes the ray $BA$ to itself and the ray $BC$ to itself, so it keeps the angle $ABC$. The slide keeps every angle, by @prop:mov-basic. So the enlargement from $O$ keeps the angle $ABC$. This completes the proof.

::: check chk:simf-parallel-cut
1. In the triangle $ABC$, $DE$ is parallel to $BC$, with $D$ on $AB$ and $E$ on $AC$. Also $AD = 2$, $AB = 6$ and $AC = 9$. Find $AE$.
2. In the same triangle, $BC = 12$. Find $DE$.
3. Why do the triangles $DBE$ and $DCE$ in the proof of @thm:simf-parallel-cut have the same area?
:::
