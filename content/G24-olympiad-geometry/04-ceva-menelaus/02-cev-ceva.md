---
title: Ceva's theorem
---

Three cevians $AD$, $BE$, $CF$ give three ratios. When the cevians meet at a point $P$, @lem:cev-area-ratio writes each ratio as a quotient of two of the areas $[PAB]$, $[PBC]$, $[PCA]$. Each area is once on top and once below, so the product is $1$.

Cevians from two different vertices are different lines: if $AD = BE$, this line contains $A$ and $B$, so it is the side line $AB$.

## The theorem

::: theorem thm:cev-ceva (Ceva's theorem) {lean="none: G24 writes no Lean; the proof is a computation with signed areas"}
Let $D$, $E$, $F$ be points of the lines $BC$, $CA$, $AB$, none of them a vertex of $ABC$. The cevians $AD$, $BE$, $CF$ pass through one point or are parallel exactly when
$$ \frac{\overline{BD}}{\overline{DC}} \cdot \frac{\overline{CE}}{\overline{EA}} \cdot \frac{\overline{AF}}{\overline{FB}} = 1 . $$ {#eq:cev-ceva}
:::

This is **Ceva's theorem**. The letters run around the triangle: from $B$ through $D$ to $C$, from $C$ through $E$ to $A$, and from $A$ through $F$ to $B$. @fig:cev-ceva shows the three kinds of figure.

::: figure fig:cev-ceva {fig=g24-cev-ceva width=1.0}
(a) The cevians meet at a point inside the triangle, and $D$, $E$, $F$ are inside the sides. (b) They meet at a point outside, and two of the feet are outside the sides. (c) Three parallel cevians.
:::

::: proof
First, a common point $P$ of two of the cevians is off the three side lines. Take $BE$ and $CF$. The line $BE$ meets $BC$ only at $B$ and $CA$ only at $E$, and the line $CF$ meets $BC$ only at $C$ and $CA$ only at $C$. If $P$ were on $BC$, then $P = B$ and $P = C$. If $P$ were on $CA$, then $P = E = C$. If $P$ were on $AB$, then $P$ would be the common point $B$ of $BE$ and $AB$, and the common point $F$ of $CF$ and $AB$, so $F = B$. Each case is impossible. The same holds for the other two pairs, with the letters moved on.

*The product is 1 when the cevians meet at $P$.* Then $P$ is off the side lines, and the cevians are the lines $AP$, $BP$, $CP$. Apply @eq:cev-area-ratio to each, with the letters moved on:
$$ \frac{\overline{BD}}{\overline{DC}} = \frac{[PAB]}{[PCA]} , \qquad \frac{\overline{CE}}{\overline{EA}} = \frac{[PBC]}{[PAB]} , \qquad \frac{\overline{AF}}{\overline{FB}} = \frac{[PCA]}{[PBC]} . $$
The three areas are nonzero, and the product of the three quotients is $1$.

*The product is 1 when the cevians are parallel.* The lines $BE$ and $CF$ are parallel to $AD$ (@fig:cev-ceva (c)). By (c) of @lem:cev-signed-rules, $[ADE] = [ADB]$ and $[ADF] = [ADC]$. Now use (a) of @lem:cev-area-ratio with $\ell = AD$ three times. The line $AD$ meets $BC$ only at $D$, and it meets $CA$ and $AB$ only at $A$. Put $k = \overline{DB}/\overline{DC}$. Then
$$ k = \frac{[ADB]}{[ADC]} , \qquad \frac{\overline{AE}}{\overline{AC}} = \frac{[ADE]}{[ADC]} = k , \qquad \frac{\overline{AB}}{\overline{AF}} = \frac{[ADB]}{[ADF]} = k . $$
Here $k \ne 0$ because $D \ne B$, and $k \ne 1$ because $B \ne C$. By the rules of directed lengths (@lem:rax-directed-rules), $\overline{CE} = \overline{CA} + \overline{AE} = (k - 1)\overline{AC}$ and $\overline{EA} = -k\,\overline{AC}$. In the same way $\overline{AF} = \overline{AB}/k$ and $\overline{FB} = \overline{FA} + \overline{AB} = (k - 1)\overline{AB}/k$. So
$$ \frac{\overline{BD}}{\overline{DC}} = -k , \qquad \frac{\overline{CE}}{\overline{EA}} = \frac{1 - k}{k} , \qquad \frac{\overline{AF}}{\overline{FB}} = \frac{1}{k - 1} , $$ {#eq:cev-parallel}
and the product is $(-k)(1 - k)/(k(k - 1)) = 1$.

*The converse.* Let the product be $1$. The lines $BE$ and $CF$ are different, so they meet at one point or are parallel.

Suppose that they meet at $P$. Then $P$ is off the side lines, and @eq:cev-area-ratio gives the second and third quotients above. The product is $1$, so $\overline{BD}/\overline{DC} = [PAB]/[PCA]$. If the line $AP$ were parallel to $BC$, this quotient would be $-1$ by the remark after @lem:cev-area-ratio. No point of $BC$ has the ratio $-1$ (@prop:rax-signed-ratio), so $AP$ meets $BC$ at a point $D'$. By @eq:cev-area-ratio, $\overline{BD'}/\overline{D'C} = [PAB]/[PCA] = \overline{BD}/\overline{DC}$. A ratio fixes the point, so $D' = D$, and $AD$ passes through $P$.

Suppose that $BE$ and $CF$ are parallel. The line $m$ through $A$ parallel to $BE$ is not parallel to $BC$, since then $BE$ and $BC$ would be two parallels through $B$. So $m$ meets $BC$ at a point $D'$. If $D' = B$, then $m = AB$, and $AB$ would be parallel to $BE$, although both pass through $B$. In the same way $D' \ne C$, because $m$ is parallel to $CF$. So $AD'$ is a cevian, and $AD'$, $BE$, $CF$ are parallel. By the part above, the product with $D'$ in place of $D$ is $1$. The second and third ratios are the same and nonzero, so $\overline{BD'}/\overline{D'C} = \overline{BD}/\overline{DC}$. Thus $D' = D$, and $AD$ is parallel to $BE$ and $CF$.
:::

## Inside or outside

The sign of each ratio says where the foot is (@prop:rax-signed-ratio), so the theorem controls the positions too.

::: example ex:cev-positions (How many feet are inside)
Let $AD$, $BE$, $CF$ be cevians that pass through one point $P$ or are parallel. Prove that one foot or all three are inside the sides. Prove that three parallel cevians have exactly one foot inside its side. Prove that all three feet are inside exactly when $P$ is inside the triangle.
:::

The product of the three ratios is $1$, a positive number, so the number of negative ratios is even. For the parallel case, read the signs in @eq:cev-parallel. For the last claim, the sign of $[PAB]$ tells on which side of $AB$ the point $P$ lies.

::: proof
By @thm:cev-ceva the product is $1$. So $0$ or $2$ of the ratios are negative, and $3$ or $1$ of the feet are inside the sides.

For parallel cevians, look at @eq:cev-parallel. If $k > 1$, the signs of the three ratios are $-$, $-$, $+$. If $0 < k < 1$, they are $-$, $+$, $-$. If $k < 0$, they are $+$, $-$, $-$. In each case exactly one ratio is positive.

Let the cevians meet at $P$. Then $P$ is off the side lines. By (b) of @lem:dan-orientation, $P$ is on the same side of $AB$ as $C$ exactly when $[ABP]$ and $[ABC]$ have the same sign, and $[ABP] = [PAB]$. So $P$ is inside the triangle exactly when the three areas $[PAB]$, $[PBC]$, $[PCA]$ have the sign of $[ABC]$. In that case the three quotients in the proof of @thm:cev-ceva are positive, and the feet are inside the sides. Conversely, let the three feet be inside the sides. The ratios $\overline{CE}/\overline{EA} = [PBC]/[PAB]$ and $\overline{AF}/\overline{FB} = [PCA]/[PBC]$ are positive, so the three areas have one sign. Their sum is $[ABC]$ by (d) of @lem:cev-signed-rules, so the sign is that of $[ABC]$, and $P$ is inside.
:::

So if the three feet are inside the sides and the product is $1$, the cevians are not parallel, and they meet at a point inside the triangle.

In @fig:cev-ceva (b) the point $P$ is outside, and the ratios have the signs $+$, $-$, $-$.

::: check chk:cev-ceva
1. The points $D$ and $E$ are the midpoints of $BC$ and $CA$. Where is $F$ if $AD$, $BE$, $CF$ pass through one point?
2. Let $\overline{BD}/\overline{DC} = -2$ and $\overline{CE}/\overline{EA} = -2$. Find $\overline{AF}/\overline{FB}$ for which the cevians meet or are parallel. Is $F$ inside the side $AB$?
3. Why can three concurrent cevians not have all three feet outside the sides?
:::
