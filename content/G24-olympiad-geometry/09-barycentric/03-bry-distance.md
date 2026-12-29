---
title: Distances and right angles
---

Many problems ask for a length or a right angle. In Cartesian coordinates, a length comes from the dot product. Here the vectors $B - A$ and $C - A$ are the axes, and the dot products of the axes are the squares of the sides and $S_A$.

::: theorem thm:bry-distance (Distance) {lean="none: G24 writes no Lean; the formula is not in Mathlib"}
Let $\mathbf{d} = d_1 A + d_2 B + d_3 C$ be a displacement, with $d_1 + d_2 + d_3 = 0$. Then
$$ \lvert \mathbf{d} \rvert^2 = -a^2 d_2 d_3 - b^2 d_3 d_1 - c^2 d_1 d_2 . $$
For normalized points $P$ and $Q$, the squared distance $\lvert PQ \rvert^2$ is this value for the displacement $Q - P$.
:::

::: proof
As in @sec:bry-areas, put $\mathbf{u} = B - A$ and $\mathbf{v} = C - A$. Since $d_1 = -d_2 - d_3$, we have $\mathbf{d} = d_2 \mathbf{u} + d_3 \mathbf{v}$. By @prop:dot-rules and @prop:dot-self, with $\mathbf{u} \cdot \mathbf{v} = S_A$,
$$ \lvert \mathbf{d} \rvert^2 = c^2 d_2^2 + b^2 d_3^2 + (b^2 + c^2 - a^2) d_2 d_3 . $$
Put $d_1 = -d_2 - d_3$ into the right side of the theorem. It becomes $-a^2 d_2 d_3 + b^2 d_3 (d_2 + d_3) + c^2 d_2 (d_2 + d_3)$, which is the same value.
:::

The formula is symmetric in the three vertices, although the proof is not. All three terms are needed: for the displacement $B - A = (-1, 1, 0)$, only the term with $c^2$ is not $0$, and it gives $c^2$.

::: proposition prop:bry-perpendicular (Right angles) {lean="none: G24 writes no Lean; the proof is the polarization of the distance formula"}
For two displacements $\mathbf{d}$ and $\mathbf{e}$,
$$ -2\, \mathbf{d} \cdot \mathbf{e} = a^2 (d_2 e_3 + d_3 e_2) + b^2 (d_3 e_1 + d_1 e_3) + c^2 (d_1 e_2 + d_2 e_1) . $$
If $\mathbf{d}$ and $\mathbf{e}$ are not $\mathbf{0}$, they are perpendicular exactly when the right side is $0$. The direction of the line $px + qy + rz = 0$ is $(r - q, p - r, q - p)$, so two lines can be tested in this way.
:::

::: proof
By @prop:dot-rules, $2\, \mathbf{d} \cdot \mathbf{e} = \lvert \mathbf{d} + \mathbf{e} \rvert^2 - \lvert \mathbf{d} \rvert^2 - \lvert \mathbf{e} \rvert^2$. The sum $\mathbf{d} + \mathbf{e}$ is a displacement with the triple $(d_1 + e_1, d_2 + e_2, d_3 + e_3)$. Apply @thm:bry-distance to the three terms. In the term $-a^2 (d_2 + e_2)(d_3 + e_3)$, the products $d_2 d_3$ and $e_2 e_3$ cancel against the terms of $\lvert \mathbf{d} \rvert^2$ and $\lvert \mathbf{e} \rvert^2$, and $-a^2 (d_2 e_3 + e_2 d_3)$ is left. The terms with $b^2$ and $c^2$ are the same. For vectors that are not $\mathbf{0}$, @cor:dot-perpendicular says that $\mathbf{d} \cdot \mathbf{e} = 0$ is a right angle.

For the direction, $(r - q, p - r, q - p)$ has the sum $0$, and $p(r - q) + q(p - r) + r(q - p) = 0$. It is not $\mathbf{0}$, because $p$, $q$, $r$ are not all equal. So it is a displacement along the line, as in @sec:bry-lines.
:::

For an example, we find the foot of the altitude from $A$. If $S_A \ne 0$, the altitude passes through $H$ of @prop:bry-centres, and @eq:bry-foot gives the foot $(0 : S_C S_A : S_A S_B) = (0 : S_C : S_B)$. We test this guess for every triangle. Put $D = (0 : S_C : S_B)$, a point of $BC$ with the sum $a^2$. The displacement $a^2 (D - A)$ is $\mathbf{d} = (-a^2, S_C, S_B)$, and $C - B$ is $\mathbf{e} = (0, -1, 1)$. The right side of @prop:bry-perpendicular is
$$ a^2 (S_C - S_B) - b^2 a^2 + c^2 a^2 = a^2 \bigl( (b^2 - c^2) - b^2 + c^2 \bigr) = 0 . $$
Both displacements are not $\mathbf{0}$, so $AD \perp BC$. By @eq:bry-foot, $\overline{BD}/\overline{DC} = S_B/S_C$ when $S_C \ne 0$.

::: check chk:bry-distance
1. Find $\lvert AM_a \rvert^2$ for the midpoint $M_a = (0, \tfrac12, \tfrac12)$ of $BC$.
2. Use @prop:bry-perpendicular to show that the median from $A$ is perpendicular to $BC$ exactly when $b = c$.
:::
