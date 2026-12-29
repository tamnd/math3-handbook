---
title: Coordinates from areas
---

Throughout the chapter, $ABC$ is a triangle with the sides $a = \lvert BC \rvert$, $b = \lvert CA \rvert$, $c = \lvert AB \rvert$, the signed area $[ABC] \ne 0$ and the area $K = \lvert [ABC] \rvert$. As in Chapter 4, a point stands for its vector from a fixed origin. If $x + y + z = 1$, the point $xA + yB + zC$ does not depend on the origin. If the origin moves by a vector $\mathbf{e}$, each vector of a point decreases by $\mathbf{e}$, and the sum decreases by $(x + y + z)\mathbf{e} = \mathbf{e}$.

## The definition

::: definition def:bry-coordinates (Barycentric coordinates) {lean="none: G24 writes no Lean; Mathlib has AffineBasis.coord for an affine basis"}
Let $x$, $y$, $z$ be numbers with $x + y + z \ne 0$. The triple $(x, y, z)$ is a triple of *barycentric coordinates* of the point
$$ P = \frac{xA + yB + zC}{x + y + z} , $$
and we write $P = (x : y : z)$. The triple is *normalized* if $x + y + z = 1$. Then $P = xA + yB + zC$, and we write $P = (x, y, z)$.
:::

The colons allow any factor: $(2 : 4 : 6)$ and $(1 : 2 : 3)$ are the same point. If we write a point $P = (x, y, z)$ with commas, the sum is $1$. Lines and the centres of the triangle need only colons, but the formulas for distances and circles in @sec:bry-distance and @sec:bry-circles need commas.

A triple with the sum $0$ is no point. For it, $xA + yB + zC = y(B - A) + z(C - A)$ is a vector, the same for each origin. We call such a vector a *displacement*. For two normalized points $P$ and $Q$, the vector $Q - P$ is the displacement with the triple of the differences.

G2 defines barycentric coordinates in each dimension and over each field (@def:afg-barycentric, @thm:afg-barycentric-unique). Here we need only the plane, and we prove the facts from areas.

## Coordinates from areas

We use one rule many times. Let $f(P) = \mathbf{n} \cdot P + k$ for a fixed vector $\mathbf{n}$ and a number $k$. We call such a function *affine*. If $x + y + z = 1$, then @prop:dot-rules gives
$$ f(xA + yB + zC) = x f(A) + y f(B) + z f(C) . $$ {#eq:bry-affine}
For example $P \mapsto [PBC]$ is affine. In @def:cev-signed-area with the vectors $B - P$ and $C - P$, the two products of the coordinates of $P$ cancel.

::: theorem thm:bry-areas (Coordinates from areas) {lean="none: G24 writes no Lean; Mathlib has AffineBasis.coord, without the areas"}
Each point $P$ has exactly one normalized triple, namely
$$ x = \frac{[PBC]}{[ABC]} , \qquad y = \frac{[APC]}{[ABC]} , \qquad z = \frac{[ABP]}{[ABC]} . $$
A triple $(x', y', z')$ with a sum $t \ne 0$ is a triple of $P$ exactly when $(x', y', z') = t(x, y, z)$.
:::

::: proof
Put $\mathbf{u} = B - A$ and $\mathbf{v} = C - A$. As $[ABC] \ne 0$, the points are not collinear (@lem:cev-signed-rules (a)), so $\mathbf{u}$ and $\mathbf{v}$ are not parallel. By @thm:two-directions there are unique numbers $y$, $z$ with $P - A = y\mathbf{u} + z\mathbf{v}$. With $x = 1 - y - z$ this is $P = xA + yB + zC$. A normalized triple of $P$ gives such numbers $y$, $z$, so it is this triple.

The function $[PBC]$ is affine, and it is $0$ at $B$ and at $C$. By @eq:bry-affine, $[PBC] = x[ABC]$. In the same way $[APC] = y[ABC]$ and $[ABP] = z[ABC]$.

Finally, $(x', y', z')$ gives $P$ exactly when $(x', y', z')/t$ is a normalized triple of $P$, that is when $(x', y', z')/t = (x, y, z)$.
:::

The sign of $x$ tells the side of $BC$. Along the segment from $A$ to $P$, the affine function $[QBC]$ of the point $Q$ changes linearly from $[ABC]$ to $[PBC]$. It has a zero on the segment exactly when the two values do not have the same sign. So $x > 0$ exactly when $P$ and $A$ are on the same side of $BC$, and $x = 0$ exactly on $BC$.

@fig:bry-areas shows the three areas and the seven regions of the signs. A sum of $1$ excludes three negative signs.

::: figure fig:bry-areas {fig=g24-bry-areas width=1.0}
(a) A point $P$ inside the triangle, and the areas $x K$, $y K$, $z K$ of the triangles $PBC$, $APC$, $ABP$. (b) The signs of the normalized coordinates in the seven regions of the side lines.
:::

## Feet of cevians

Let $P = (x : y : z)$ with $y + z \ne 0$. Then the line $AP$ meets $BC$ at
$$ D = (0 : y : z) , \qquad \text{and} \qquad \frac{\overline{BD}}{\overline{DC}} = \frac{z}{y} \quad (y \ne 0) . $$ {#eq:bry-foot}
For the proof, take the triple of $P$ normalized. The point $D = (yB + zC)/(y + z)$ is on $BC$, and $P = xA + (1 - x)D$ is on the line $AD$. If we write $D = (0, y', z')$ normalized, then $D - B = z'(C - B)$ and $C - D = y'(C - B)$, and $z'/y' = z/y$. If $y + z = 0$ and $P \ne A$, then $P - A$ is a multiple of $B - C$, and $AP$ is parallel to $BC$.

## The centres of the triangle

We use the Conway numbers,
$$ S_A = \tfrac12 (b^2 + c^2 - a^2) , \qquad S_B = \tfrac12 (c^2 + a^2 - b^2) , \qquad S_C = \tfrac12 (a^2 + b^2 - c^2) . $$
From $a^2 = \lvert \mathbf{u} - \mathbf{v} \rvert^2 = c^2 + b^2 - 2\,\mathbf{u} \cdot \mathbf{v}$ we get $S_A = \mathbf{u} \cdot \mathbf{v}$. So $S_A$ has the sign of $\cos A$, and $S_A = 0$ exactly when $\angle A = 90^\circ$. Also $a^2 = S_B + S_C$, $b^2 = S_C + S_A$ and $c^2 = S_A + S_B$. For $\mathbf{u} = (u_1, u_2)$ and $\mathbf{v} = (v_1, v_2)$, expand both sides to get $(u_1 v_2 - u_2 v_1)^2 + (\mathbf{u} \cdot \mathbf{v})^2 = \lvert \mathbf{u} \rvert^2 \lvert \mathbf{v} \rvert^2$. This says $4K^2 + S_A^2 = (S_A + S_B)(S_A + S_C)$, so
$$ S_A S_B + S_B S_C + S_C S_A = 4K^2 > 0 . $$ {#eq:bry-conway}

::: proposition prop:bry-centres (The centres of the triangle) {lean="none: G24 writes no Lean; each row is a computation with areas or dot products"}
The centres of $ABC$ have the following coordinates. The last column is the sum of the triple.

| Point | Coordinates | Sum |
| --- | --- | --- |
| centroid $G$ | $1 : 1 : 1$ | $3$ |
| incentre $I$ | $a : b : c$ | $2s$ |
| excentre $I_a$ | $-a : b : c$ | $2(s - a)$ |
| Gergonne point | $\frac{1}{s - a} : \frac{1}{s - b} : \frac{1}{s - c}$ | positive |
| Nagel point $N_a$ | $s - a : s - b : s - c$ | $s$ |
| symmedian point $G^*$ | $a^2 : b^2 : c^2$ | $a^2 + b^2 + c^2$ |
| orthocentre $H$ | $S_B S_C : S_C S_A : S_A S_B$ | $4K^2$ |
| circumcentre $O$ | $a^2 S_A : b^2 S_B : c^2 S_C$ | $8K^2$ |
:::

By @eq:bry-conway and $a^2 = S_B + S_C$, no sum is $0$, also for a right or an obtuse triangle. The first six points have one sign pattern for each triangle: $I_a$ has $(-, +, +)$, and the other five are inside. For $H$ and $O$ the signs depend on the angles. If $\angle A > 90^\circ$, then $H$ has $(+, -, -)$ and lies in the region at $A$, and $O$ has $(-, +, +)$. If $\angle A = 90^\circ$, the table gives $H = (b^2 c^2 : 0 : 0) = A$ and $O = (0 : b^2 c^2 : c^2 b^2)$, the midpoint of $BC$.

::: proof
*Centroid.* $\tfrac13 (A + B + C) = \tfrac13 A + \tfrac23 M_a$, where $M_a$ is the midpoint of $BC$. This point divides the median $AM_a$ in the ratio $2 : 1$, so it is $G$ (@thm:ctr-centroid).

*Incentre.* By @thm:ctr-incentre, $I$ is inside, at the distance $r$ from each side line. So $[IBC] : [AIC] : [ABI] = \tfrac12 ar : \tfrac12 br : \tfrac12 cr$, and @thm:bry-areas gives $(a : b : c)$.

*Excentre.* The excircle touches the three side lines, so $I_a$ has the distance $r_a$ from each. The normalized coordinates are $\pm a r_a / 2K$, $\pm b r_a / 2K$, $\pm c r_a / 2K$. By @prop:tcc-excentres, $I_a$ is on the bisector ray of the angle $A$, so its last two coordinates are positive. The sum is $1$, and $r_a(s - a) = K$ (@prop:tcc-exradius (c)), so $\pm a + b + c = 2(s - a)$. The sign is minus.

*Gergonne point, Nagel point, symmedian point.* The Gergonne point is the common point of $AD$, $BE$, $CF$ for the touch points $D$, $E$, $F$ of the incircle (@prop:cev-centres (d)). The Nagel point is that of $AD'$, $BE'$, $CF'$ for the touch points of the excircles (@def:tcc-nagel). The symmedian point is the common point of the three symmedians of Chapter 7. By @prop:tcc-tangent-lengths the incircle touches $BC$ at $D = (0 : s - c : s - b)$, and by @prop:tcc-touch-points the excircle opposite $A$ touches it at $D' = (0 : s - b : s - c)$. By @prop:lgt-symmedian-ratio the symmedian from $A$ meets $BC$ at $(0 : b^2 : c^2)$. By @eq:bry-foot, the lines from $A$ through the three points of the table meet $BC$ at $D$, $D'$ and $(0 : b^2 : c^2)$. The same holds at $B$ and $C$. So each point of the table lies on the three lines through the vertices that define it.

*Orthocentre.* Let $4K^2 H = S_A(S_C \mathbf{u} + S_B \mathbf{v}) + 4K^2 A$, the point of the table by @eq:bry-conway. Then
$$ 4K^2 (H - A) \cdot (\mathbf{v} - \mathbf{u}) = S_A \bigl( S_C (S_A - c^2) + S_B (b^2 - S_A) \bigr) = S_A (-S_C S_B + S_B S_C) = 0 . $$
So $H$ is on the line through $A$ perpendicular to $BC$, and in the same way on the line through $B$ perpendicular to $CA$. Two such lines meet in one point, the orthocentre.

*Circumcentre.* Now $8K^2 (O - A) = b^2 S_B \mathbf{u} + c^2 S_C \mathbf{v}$. Its dot product with $\mathbf{u}$ is $c^2 (b^2 S_B + S_C S_A)$. As $b^2 S_B = S_A S_B + S_B S_C$, this is $c^2 \cdot 4K^2$. So $(O - A) \cdot \mathbf{u} = \tfrac12 c^2$, and $\lvert O - B \rvert^2 = \lvert O - A \rvert^2 - 2(O - A) \cdot \mathbf{u} + c^2 = \lvert O - A \rvert^2$. In the same way $\lvert OA \rvert = \lvert OC \rvert$.
:::

For the triangle with $a = 14$, $b = 15$, $c = 13$ we have $S_A = 99$, $S_B = 70$, $S_C = 126$ and $K = 84$. The table gives $H = (\tfrac{5}{16}, \tfrac{99}{224}, \tfrac{55}{224})$ and $O = (\tfrac{11}{32}, \tfrac{125}{448}, \tfrac{169}{448})$. The tests in `examples/G24/bary` check each row on this triangle.

::: check chk:bry-areas
1. Find the normalized triple of the midpoint of $AB$ and of the point $(3 : -1 : 2)$. In which region of @fig:bry-areas (b) is the second point?
2. Why is $(1 : -1 : 0)$ not a point?
:::
