---
title: Ratios and signed areas
---

A line through the vertex $A$ meets the line $BC$ at a point $D$. By @prop:rax-signed-ratio the point $D$ is fixed by one number, $\overline{BD}/\overline{DC}$. How do we compute this number when the line is given by a second point $P$ on it? The triangles $PAB$ and $PCA$ have the common side $PA$, and their areas are in the ratio $\lvert BD \rvert : \lvert DC \rvert$. With a sign on the areas, the same equation gives the sign of the ratio too.

Throughout the chapter, $ABC$ is a triangle, and the lines $BC$, $CA$, $AB$ are its *side lines*. Directed lengths on a line are as in Chapter 3. A ratio of two of them does not depend on the ruler (@lem:rax-directed-rules (c)), so we need not name the ruler.

## Cevians

::: definition def:cev-cevian (Cevian) {lean="none: G24 writes no Lean; a cevian is a line through a vertex and a point of a side line"}
A **cevian** of the triangle $ABC$ is a line through a vertex and a point of the opposite side line other than the two vertices on that line. For the cevian $AD$, the point $D$ is on the line $BC$, $D \ne B$ and $D \ne C$, and $D$ is the *foot* of the cevian.
:::

A cevian $AD$ is not a side line: if $AD = AB$, then $D$ is on $AB$ and $BC$, so $D = B$. So it meets $BC$ only at $D$, and the ratio $\overline{BD}/\overline{DC}$ is defined and not $0$. By @prop:rax-signed-ratio it fixes $D$, and it is positive exactly when $D$ is between $B$ and $C$.

## The signed area

The area of a triangle is the absolute value of a number that @prop:cop-triangle-area writes with coordinates. We keep the sign.

::: definition def:cev-signed-area (Signed area) {lean="none: G24 writes no Lean; the signed area is half a determinant of coordinates"}
For three points $A$, $B$, $C$, let $(p, q) = B - A$ and $(u, v) = C - A$. The **signed area of a triangle** $ABC$ is the number
$$ [ABC] = \tfrac12 (pv - qu) . $$
:::

As in the proof of @lem:dan-orientation, write $[U, V] = U_x V_y - U_y V_x$ for two vectors. Then $2[ABC] = [B - A, C - A]$. The bracket is linear in each vector, $[V, U] = -[U, V]$ and $[U, U] = 0$.

::: lemma lem:cev-signed-rules (Rules for signed areas) {lean="none: G24 writes no Lean; the rules are computations with the bracket"}
Let $A$, $B$, $C$, $P$, $Q$, $R$, $X$, $Y$ be points, with $X \ne Y$.

(a) $[ABC] = 0$ exactly when $A$, $B$, $C$ are collinear. Otherwise $\lvert [ABC] \rvert$ is the area of the triangle $ABC$, and $[ABC] > 0$ exactly when $A$, $B$, $C$ run counterclockwise.

(b) $[ABC] = [BCA] = [CAB] = -[BAC]$.

(c) If $P \ne Q$ and the line $PQ$ is parallel to the line $XY$, then $[XYP] = [XYQ]$.

(d) $[ABC] = [PBC] + [APC] + [ABP]$.

(e) For every number $t$, $[XYR] = (1 - t)[XYP] + t[XYQ]$ when $R = (1 - t)P + tQ$.
:::

::: proof
Put $U = B - A$ and $V = C - A$.

(a) If the points are collinear and $A \ne B$, then $C - A = sU$ for a number $s$ (@lem:dan-direction (a)), and $[U, sU] = 0$. If $A = B$, then $U = 0$. Otherwise $\lvert [ABC] \rvert$ is the area by @prop:cop-triangle-area, which is not $0$, and the sign is the orientation of @def:dan-orientation.

(b) $2[BCA] = [V - U, -U] = -[V, U] = [U, V]$, and $2[BAC] = [-U, V - U] = -[U, V]$. Apply the first equation twice for $[CAB]$.

(c) Parallel lines have the same angle of inclination (@prop:dan-laws (iii)), so by @lem:dan-direction (a), $Q - P = s(Y - X)$ for a number $s$. Then $[Y - X, Q - X] = [Y - X, P - X] + s[Y - X, Y - X] = [Y - X, P - X]$.

(d) By linearity, $2[ABC] = [B, C] + [C, A] + [A, B]$, with the points read as vectors. Write the three terms on the right in the same way and add. The terms with $P$ cancel in pairs.

(e) $R - X = (1 - t)(P - X) + t(Q - X)$, and the bracket is linear in its second vector.
:::

## Ratios as areas

::: lemma lem:cev-area-ratio (Ratios as areas) {lean="none: G24 writes no Lean; the ratio of two values of an affine function"}
(a) Let $B \ne C$, and let a line $\ell$ meet the line $BC$ at exactly one point $D$, with $D \ne C$. For any two different points $X$ and $Y$ of $\ell$,
$$ \frac{\overline{DB}}{\overline{DC}} = \frac{[XYB]}{[XYC]} . $$

(b) Let $P$ be a point off the side lines of $ABC$, and let the line $AP$ meet the line $BC$ at $D$. Then $D \ne B$, $D \ne C$ and
$$ \frac{\overline{BD}}{\overline{DC}} = \frac{[PAB]}{[PCA]} . $$ {#eq:cev-area-ratio}
:::

@fig:cev-areas shows part (b) for a point $P$ inside the triangle and for a point outside.

::: figure fig:cev-areas {fig=g24-cev-areas width=0.9}
The cevian $AD$ through $P$, and the triangles $PAB$ and $PCA$. (a) $P$ inside the triangle: both triangles run in the same sense, and $D$ is between $B$ and $C$. (b) $P$ outside: the two triangles run in opposite senses, and $D$ is outside the segment $BC$.
:::

::: proof
(a) Let $w$ be the unit vector in the direction from $B$ to $C$. The points of the line $BC$ are the points $B + sw$ (@lem:dan-direction (a)), and the distance from $B + sw$ to $B + s'w$ is $\lvert s - s' \rvert$, so $s$ is a ruler. Let $C = B + cw$ and $D = B + dw$. By linearity,
$$ 2[XY(B + sw)] = [Y - X, B - X] + s[Y - X, w] = 2[XYB] + sk , \qquad k = [Y - X, w] . $$
Put $X' = X + w$. Then $2[XX'Y] = [w, Y - X] = -k$. If $k = 0$, the points $X$, $X'$, $Y$ are collinear by (a) of @lem:cev-signed-rules, and $\ell$ is parallel to $BC$ or equal to it. This is not the case, so $k \ne 0$. The point $D$ is on $\ell$, so $[XYD] = 0$ and $2[XYB] = -dk$. Thus $2[XY(B + sw)] = k(s - d)$, and
$$ \frac{[XYB]}{[XYC]} = \frac{0 - d}{c - d} = \frac{\overline{DB}}{\overline{DC}} . $$

(b) The line $AP$ is not $AB$ or $AC$, because $P$ is off these lines. So it meets $BC$ only at $D$, and $D \ne B$, $D \ne C$. By (a) with $X = A$ and $Y = P$, and by the rules of directed lengths and of signed areas,
$$ \frac{\overline{BD}}{\overline{DC}} = -\frac{\overline{DB}}{\overline{DC}} = -\frac{[APB]}{[APC]} = \frac{[PAB]}{[PCA]} . $$
Both areas are nonzero, since $P$ is off the lines $AB$ and $CA$.
:::

@eq:cev-area-ratio says that the ratio is positive exactly when $P, A, B$ and $P, C, A$ run in the same sense. In @fig:cev-areas (a) both run counterclockwise. If the line $AP$ is parallel to $BC$, there is no $D$, and (c) of @lem:cev-signed-rules gives $[APB] = [APC]$, so the quotient $[PAB]/[PCA]$ is $-1$. This is the value that no point of $BC$ has.

## Two cevians

::: example ex:cev-two-cevians (Where two cevians cross)
Let $D$ be the midpoint of $BC$, and let $E$ be the point of the side $CA$ with $\lvert CE \rvert = 2 \lvert EA \rvert$. The lines $AD$ and $BE$ meet at $P$. Find $[PAB] : [PBC] : [PCA]$ and $\overline{AP}/\overline{PD}$.
:::

The lemma gives each ratio of two of the three areas, and two ratios fix all three up to a common factor.

::: proof
The points $D$ and $E$ are inside the sides, so by @lem:ctr-cevians-cross the segments $AD$ and $BE$ cross at a point $P$ inside the triangle, off the side lines. By @eq:cev-area-ratio for the cevian $AD$, $[PAB]/[PCA] = 1$. Now move the letters on by one ($A$ to $B$, $B$ to $C$, $C$ to $A$, and $D$ to $E$, $E$ to $F$, $F$ to $D$). Then the same equation for the cevian $BE$ reads $\overline{CE}/\overline{EA} = [PBC]/[PAB]$, so $[PBC] = 2[PAB]$. Thus $[PAB] : [PBC] : [PCA] = 1 : 2 : 1$. All three have the sign of $[ABC]$, and by (d) of @lem:cev-signed-rules $[PBC] = \tfrac12 [ABC]$.

For the second question, use (a) of @lem:cev-area-ratio with the line $AP$ in place of $BC$ and with $\ell = BC$, which meets $AP$ only at $D$: $\overline{DA}/\overline{DP} = [BCA]/[BCP] = [ABC]/[PBC] = 2$. So $\overline{DA} = 2\,\overline{DP}$, $P$ is the midpoint of $AD$, and $\overline{AP}/\overline{PD} = 1$.
:::

::: check chk:cev-ratios
1. Find $[ABC]$ and $[ACB]$ for $A = (0, 0)$, $B = (1, 0)$, $C = (0, 1)$.
2. The cevian $AD$ has $\overline{BD}/\overline{DC} = -3$. Where is $D$?
3. Let $P \ne A$ be a point of the median from $A$, off the line $BC$. Prove that $[PAB] = [PCA]$.
:::
