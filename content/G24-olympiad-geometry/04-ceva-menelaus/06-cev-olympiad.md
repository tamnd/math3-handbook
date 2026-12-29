---
title: Olympiad problems
---

In an olympiad problem the triangle of Ceva or Menelaus is often not in the statement. The first step is to find a triangle whose side lines carry the points of the problem.

## A regular hexagon

::: example ex:cev-imo1982 (IMO 1982, Problem 5)
In a regular hexagon $ABCDEF$, the point $M$ is inside the diagonal $AC$ and the point $N$ is inside the diagonal $CE$, with $\lvert AM \rvert / \lvert AC \rvert = \lvert CN \rvert / \lvert CE \rvert = r$. For which $r$ are $B$, $M$, $N$ collinear?
:::

@fig:cev-olympiad (a) shows the hexagon with the points $M$ and $N$.

::: figure fig:cev-olympiad {fig=g24-cev-olympiad width=1.0}
(a) The hexagon of @ex:cev-imo1982 with $r = 1/\sqrt3$; the line $BMN$ crosses the triangle $GCE$. (b) The figure of @ex:cev-cmo1994: the parallel to $BC$ through $A$ meets $DF$ at $P$ and $DE$ at $Q$.
:::

This is the fifth problem of the olympiad in Budapest [@imo1982, Problem 5]. We want three collinear points, so we look for Menelaus's theorem. The points $M$ and $N$ lie on the lines $CA$ and $CE$, so the triangle has the vertex $C$ and two sides on these lines. Its third side line must pass through $B$. The line $BE$ meets $CA$ at a point $G$, and the triangle is $GCE$ (@fig:cev-olympiad (a)).

::: proof
Take the centre of the hexagon as the origin and its circumradius as $1$, so that $A = (-\tfrac{\sqrt3}2, \tfrac12)$, $B = (0, 1)$, $C = (\tfrac{\sqrt3}2, \tfrac12)$ and $E = (0, -1)$. The line $AC$ is $y = \tfrac12$ and the line $BE$ is $x = 0$, so they meet at $G = (0, \tfrac12)$, the midpoint of $AC$. The points $G$, $C$, $E$ are not collinear. The point $B$ is on the side line $EG$, and $\overline{EB}/\overline{BG} = 2/(-\tfrac12) = -4$.

On the line $AC$, put $\overline{AM} = r\,\overline{AC}$ with $0 < r < 1$. Then $\overline{GM} = (r - \tfrac12)\overline{AC}$ and $\overline{MC} = (1 - r)\overline{AC}$. On the line $CE$, $\overline{CN}/\overline{NE} = r/(1 - r)$.

If $r = \tfrac12$, then $M = G$, and the line $BM$ is $BE$. It meets $CE$ only at $E$, and $N \ne E$. So for $r = \tfrac12$ the points are not collinear. Let $r \ne \tfrac12$. Then $M$, $N$, $B$ are points of the side lines $GC$, $CE$, $EG$ and not vertices. By @thm:cev-menelaus they are collinear exactly when
$$ \frac{r - \frac12}{1 - r} \cdot \frac{r}{1 - r} \cdot (-4) = -1 , $$
that is, when $4r^2 - 2r = (1 - r)^2$, or $3r^2 = 1$. The answer is $r = 1/\sqrt3$.
:::

## Equal angles at the foot of an altitude

::: example ex:cev-cmo1994 (CMO 1994, Problem 5)
Let $ABC$ be an acute triangle, let $D$ be the foot of the altitude from $A$, and let $H$ be a point between $A$ and $D$. The line $BH$ meets $CA$ at $E$, and the line $CH$ meets $AB$ at $F$. Prove that $\angle EDH = \angle FDH$.
:::

This is the fifth problem of the Canadian olympiad of 1994 [@cmo1994, Problem 5]. The two angles are at $D$, on the two sides of the line $DA$. Draw the line through $A$ parallel to $BC$ (@fig:cev-olympiad (b)). It is perpendicular to $DA$, so the claim holds if $DE$ and $DF$ cut it at two points at the same distance from $A$. These two distances come from similar triangles, and Ceva's theorem links them.

::: proof
*Positions.* The triangle is acute, so $D$ is between $B$ and $C$ (@lem:dan-foot (a)). Then $H$ is inside the triangle, so the cevians $AD$, $BE$, $CF$ meet at a point inside it, and $E$, $F$ are inside the sides (@ex:cev-positions). Let $m$ be the line through $A$ parallel to $BC$. The line $DF$ meets $BC$ at $D$ only, so it is not parallel to $m$, and it meets $m$ at a point $P$. In the same way $DE$ meets $m$ at $Q$. The point $F$ is strictly between the parallels $BC$ and $m$, so $F$ is between $D$ and $P$, and in the same way $E$ is between $D$ and $Q$.

*Lengths.* The triangles $AFP$ and $BFD$ have equal vertical angles at $F$ and equal alternate angles at $A$ and $B$, as $AP \parallel BD$. By @thm:smr-aa they are similar, so $\lvert AP \rvert = \lvert BD \rvert \cdot \lvert AF \rvert / \lvert FB \rvert$. In the same way $\lvert AQ \rvert = \lvert DC \rvert \cdot \lvert AE \rvert / \lvert EC \rvert$. All the ratios of @thm:cev-ceva are positive here, so
$$ \frac{\lvert AF \rvert}{\lvert FB \rvert} = \frac{\lvert DC \rvert}{\lvert BD \rvert} \cdot \frac{\lvert EA \rvert}{\lvert CE \rvert} , \qquad \text{so} \qquad \lvert AP \rvert = \frac{\lvert DC \rvert \, \lvert EA \rvert}{\lvert CE \rvert} = \lvert AQ \rvert . $$

*Angles.* The line $DA$ is perpendicular to $BC$, so it is perpendicular to $m$. The right triangles $DAP$ and $DAQ$ have the common side $DA$ and $\lvert AP \rvert = \lvert AQ \rvert$, so they are congruent (@thm:cng-sas), and $\angle ADP = \angle ADQ$. The ray $DH$ is the ray $DA$, the ray $DF$ is the ray $DP$, and the ray $DE$ is the ray $DQ$. So $\angle FDH = \angle EDH$.
:::

::: check chk:cev-olympiad
1. In @ex:cev-imo1982, why can we not apply Menelaus's theorem when $r = \tfrac12$?
2. In @ex:cev-cmo1994, which step uses that the triangle is acute?
:::
