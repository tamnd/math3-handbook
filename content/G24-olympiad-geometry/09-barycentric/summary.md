---
title: Summary
---

1. The normalized coordinates of $P$ are the area ratios $[PBC]/[ABC]$, $[APC]/[ABC]$, $[ABP]/[ABC]$. Their signs tell the sides of the side lines. A triple $(x : y : z)$ with a sum that is not $0$ names the same point after division by the sum.
2. The centres of the triangle have short triples, and the Conway numbers $S_A$, $S_B$, $S_C$ make $H$ and $O$ short.
3. Three points are collinear, or three lines meet or are parallel, exactly when a determinant is $0$. Ceva's theorem and Menelaus's theorem become one determinant each.
4. A displacement has the sum $0$, and its squared length is $-a^2 d_2 d_3 - b^2 d_3 d_1 - c^2 d_1 d_2$.
5. A circle is fixed by the powers $u$, $v$, $w$ of the vertices, and the radical axis of two circles is linear.
6. The isogonal conjugate of $(p : q : r)$ is $(a^2/p : b^2/q : c^2/r)$, and it fails exactly on the circumcircle.
7. Coordinates work best when most points are vertices, centres or points of the side lines.

## Theorems of this chapter

| Result | Statement | Label |
| --- | --- | --- |
| coordinates from areas | the normalized triple of $P$ is the triple of signed area ratios | @thm:bry-areas |
| centres | the triples of eight centres | @prop:bry-centres |
| area | $[P_1 P_2 P_3]$ is the determinant of the normalized rows times $[ABC]$ | @prop:bry-area-formula |
| lines | each line is $px + qy + rz = 0$, with $p$, $q$, $r$ not all equal | @prop:bry-line |
| two lines | two lines meet at $\mathbf{w}$, or are parallel when its sum is $0$ | @prop:bry-parallel |
| distance | $\lvert \mathbf{d} \rvert^2 = -a^2 d_2 d_3 - b^2 d_3 d_1 - c^2 d_1 d_2$ for a displacement $\mathbf{d}$ | @thm:bry-distance |
| right angles | $-2\, \mathbf{d} \cdot \mathbf{e} = a^2 (d_2 e_3 + d_3 e_2) + b^2 (d_3 e_1 + d_1 e_3) + c^2 (d_1 e_2 + d_2 e_1)$ | @prop:bry-perpendicular |
| circles | a circle is @eq:bry-circle, with the powers of the vertices | @thm:bry-circle |
| named circles | the powers for the circumcircle, the incircle and the nine-point circle | @cor:bry-circles-named |
| radical axis | $(u - u')x + (v - v')y + (w - w')z = 0$ | @cor:bry-radical-axis |
| isogonal conjugate | $P^* = (a^2/p : b^2/q : c^2/r)$ for $P$ off $\Gamma$ | @prop:bry-isogonal |
| incircle and nine-point circle | the radical axis is $\sum (a - b)(a - c)\, x = 0$ | @prop:bry-incircle-nine-point |

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $(x : y : z)$ | the point $(xA + yB + zC)/(x + y + z)$, with any sum that is not $0$ | @sec:bry-areas |
| $(x, y, z)$ | the same point with the normalized triple, $x + y + z = 1$ | @sec:bry-areas |
| $S_A$, $S_B$, $S_C$ | the Conway numbers $\tfrac12 (b^2 + c^2 - a^2) = (B - A) \cdot (C - A)$ and its companions | @sec:bry-areas |
