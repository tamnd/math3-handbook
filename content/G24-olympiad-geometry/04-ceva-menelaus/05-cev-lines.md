---
title: Two theorems on lines
---

Menelaus's theorem turns "three points on a line" into an equation. So a theorem whose hypothesis and claim are both collinearities can often be proved by algebra with products $-1$. This section proves two classical theorems in this way.

For three different points $P$, $Q$, $R$ of a line with $Q - P = t(R - Q)$, we have $\overline{PQ}/\overline{QR} = t$. Indeed, with a unit vector $w$ of the line, $\overline{PQ}$ is the number $s$ with $Q - P = sw$ (@lem:dan-direction (a)).

## The Newton line

Recall the complete quadrilateral of Chapter 2 (@def:cyq-complete-quadrilateral): four lines, no two parallel and no three through one point, with six vertices. Two vertices are *opposite* when no one of the four lines contains both. Each vertex lies on two of the lines, and the other two lines meet at its opposite vertex. So the six vertices form three opposite pairs, and the three segments that join them are the *diagonals*.

::: theorem thm:cev-newton-line (The Newton line) {lean="none: G24 writes no Lean; the proof is two applications of Menelaus's theorem"}
The midpoints of the three diagonals of a complete quadrilateral lie on one line.
:::

This line is the *Newton line* of the complete quadrilateral. @fig:cev-newton shows it with the three midpoints.

::: figure fig:cev-newton {fig=g24-cev-newton width=0.62}
The four lines $BC$, $CA$, $AB$ and $DEF$. The diagonals $AD$, $BE$, $CF$ have the midpoints $L$, $M$, $N$, and these lie on one line. The points $A'$, $B'$, $C'$ are the midpoints of the sides of $ABC$.
:::

::: proof
Three of the lines form a triangle $ABC$ (see after @def:cyq-complete-quadrilateral). The fourth line is not parallel to the other three, so it meets $BC$, $CA$, $AB$ at points $D$, $E$, $F$ (@fig:cev-newton). No three lines pass through one point, so $D$, $E$, $F$ are not vertices of $ABC$. The opposite pairs are $A$ and $D$, $B$ and $E$, $C$ and $F$. By @thm:cev-menelaus,
$$ \frac{\overline{BD}}{\overline{DC}} \cdot \frac{\overline{CE}}{\overline{EA}} \cdot \frac{\overline{AF}}{\overline{FB}} = -1 . $$

Let $L$, $M$, $N$ be the midpoints of $AD$, $BE$, $CF$, and let $A'$, $B'$, $C'$ be the midpoints of $BC$, $CA$, $AB$. Then $B' - A' = \tfrac12 (A - B)$ and $C' - A' = \tfrac12 (A - C)$, so $[A'B'C'] = \tfrac14 [ABC] \ne 0$, and $A'B'C'$ is a triangle.

Now $L - B' = \tfrac12 (D - C)$ and $C' - L = \tfrac12 (B - D)$. The point $L$ is on the line $B'C'$, because $L - B'$ and $C' - B'$ are multiples of $B - C$. If $D - C = t(B - D)$, then $L - B' = t(C' - L)$, so
$$ \frac{\overline{B'L}}{\overline{LC'}} = \frac{\overline{CD}}{\overline{DB}} = \frac{\overline{DC}}{\overline{BD}} . $$
In the same way, with $B$ and then $C$ in place of $A$, the point $M$ is on $C'A'$ with $\overline{C'M}/\overline{MA'} = \overline{EA}/\overline{CE}$, and $N$ is on $A'B'$ with $\overline{A'N}/\overline{NB'} = \overline{FB}/\overline{AF}$. The point $L$ is not $B'$ or $C'$, because $D \ne C$ and $D \ne B$. The same holds for $M$ and $N$. The product of the three new ratios is $1/(-1) = -1$. By @thm:cev-menelaus in the triangle $A'B'C'$, the points $L$, $M$, $N$ lie on one line.
:::

## The theorem of Desargues

::: definition def:cev-perspective (Triangles in perspective) {lean="none: G24 writes no Lean; the definition names a configuration of points and lines"}
Two triangles $ABC$ and $A'B'C'$ are *in perspective from a point* $O$ when the lines $OA$, $OB$, $OC$ are three different lines and the following holds. The points $O$, $A$, $A'$ are three different points of one line, and the same is true for $B$ and for $C$. They are *in perspective from a line* when the pairs $BC$ and $B'C'$, $CA$ and $C'A'$, $AB$ and $A'B'$ meet at three points of one line. *Desargues's theorem* says that two triangles in perspective from a point are in perspective from a line, when the three pairs meet.
:::

We prove the theorem with Menelaus's theorem, and we treat the parallel pairs by hand.

::: theorem thm:cev-desargues (Desargues's theorem) {lean="none: G24 writes no Lean; the proof is three applications of Menelaus's theorem"}
Let the triangles $ABC$ and $A'B'C'$ be in perspective from a point $O$. Then $BC \ne B'C'$, $CA \ne C'A'$ and $AB \ne A'B'$.

(a) If $BC$ meets $B'C'$ at $X$, $CA$ meets $C'A'$ at $Y$ and $AB$ meets $A'B'$ at $Z$, then $X$, $Y$, $Z$ lie on one line.

(b) If $BC \parallel B'C'$ and the other two pairs meet at $Y$ and $Z$, then $YZ \parallel BC$.

(c) If $BC \parallel B'C'$ and $CA \parallel C'A'$, then $AB \parallel A'B'$.
:::

@fig:cev-desargues shows part (a).

::: figure fig:cev-desargues {fig=g24-cev-desargues width=0.62}
The triangles $ABC$ and $A'B'C'$ are in perspective from $O$. The pairs of corresponding side lines meet at $X$, $Y$, $Z$, which lie on one line.
:::

::: proof
The lines $OB$ and $OC$ are different, so $O$, $B$, $C$ are not collinear, and $OBC$ is a triangle. So are $OCA$ and $OAB$. The line $OB$ is not $BC$, since $C$ is not on $OB$, so it meets $BC$ only at $B$. If $B'C' = BC$, then $B'$ would be on $OB$ and $BC$, so $B' = B$. Thus $BC \ne B'C'$, and the same holds for the other pairs.

The points $B'$ and $C'$ are on the side lines $OB$ and $OC$ of the triangle $OBC$, and they are not vertices (@fig:cev-desargues). For (a), the point $X$ is on its third side line $BC$. If $X = B$, then $B$ and $B'$ are on $B'C'$, so $B'C' = OB$, and $C'$ is on $OB$ and $OC$, so $C' = O$. This is false, and in the same way $X \ne C$. The same argument shows that $Y$ and $Z$ are not vertices, in (a) and in (b). So @thm:cev-menelaus applies in the triangles $OBC$, $OCA$, $OAB$:
$$ \frac{\overline{OB'}}{\overline{B'B}} \cdot \frac{\overline{BX}}{\overline{XC}} \cdot \frac{\overline{CC'}}{\overline{C'O}} = -1 , \quad \frac{\overline{OC'}}{\overline{C'C}} \cdot \frac{\overline{CY}}{\overline{YA}} \cdot \frac{\overline{AA'}}{\overline{A'O}} = -1 , \quad \frac{\overline{OA'}}{\overline{A'A}} \cdot \frac{\overline{AZ}}{\overline{ZB}} \cdot \frac{\overline{BB'}}{\overline{B'O}} = -1 . $$
Multiply the three equations. The factors with $B'$ give $\frac{\overline{OB'}}{\overline{B'O}} \cdot \frac{\overline{BB'}}{\overline{B'B}} = (-1)(-1) = 1$, and the same holds for $A'$ and $C'$. So $\frac{\overline{BX}}{\overline{XC}} \cdot \frac{\overline{CY}}{\overline{YA}} \cdot \frac{\overline{AZ}}{\overline{ZB}} = -1$. The points $X$, $Y$, $Z$ are not vertices of $ABC$, so they lie on one line by @thm:cev-menelaus.

(b) Apply (b) of @thm:cev-menelaus to the triangle $CBO$, where $B'C' \parallel BC$: it gives $\frac{\overline{BB'}}{\overline{B'O}} \cdot \frac{\overline{OC'}}{\overline{C'C}} = 1$. Multiply the second and the third equation of (a). The factors with $A'$ give $1$, and the factors with $B'$ and $C'$ give $1$ by the last equation. So $\frac{\overline{CY}}{\overline{YA}} \cdot \frac{\overline{AZ}}{\overline{ZB}} = 1$, and (b) of @thm:cev-menelaus in $ABC$, with the letters moved on, gives $YZ \parallel BC$.

(c) As in (b), the parallels give, in the triangles $CBO$ and $ACO$, $\frac{\overline{BB'}}{\overline{B'O}} \cdot \frac{\overline{OC'}}{\overline{C'C}} = 1$ and $\frac{\overline{CC'}}{\overline{C'O}} \cdot \frac{\overline{OA'}}{\overline{A'A}} = 1$. In the product of the two, the factors with $C'$ give $1$, so $\frac{\overline{OA'}}{\overline{A'A}} \cdot \frac{\overline{BB'}}{\overline{B'O}} = 1$. Turn both fractions upside down and both lengths of each: $\frac{\overline{AA'}}{\overline{A'O}} \cdot \frac{\overline{OB'}}{\overline{B'B}} = 1$. By (b) of @thm:cev-menelaus in the triangle $BAO$, $A'B' \parallel AB$.
:::

::: check chk:cev-lines
1. In the proof of @thm:cev-newton-line, why is $D$ not a vertex of $ABC$?
2. Two triangles in perspective from $O$ have $AB \parallel A'B'$ and $BC \parallel B'C'$. What do you know about $CA$ and $C'A'$?
3. Let $O$, $A$, $B$ lie on one line, and let $A'$, $B'$ be two more points of it. Which part of the proof of @thm:cev-desargues fails?
:::
