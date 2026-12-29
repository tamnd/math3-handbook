---
title: The power of a point
---

Two circles meet at $X$ and $Y$, and $P$ is a point of the line $XY$. A line through $P$ cuts the first circle at $A$ and $B$, and a second line through $P$ cuts the second circle at $C$ and $D$. Are $A$, $B$, $C$, $D$ on one circle? No circle of the figure contains one of $A$, $B$ and one of $C$, $D$, so a chase has nothing to start from. Lengths solve the problem in two lines.

## The power as a product

S16 defines the power of a point (@def:cir-power). For a point $P$ and a circle $\Gamma$ with the centre $O$ and the radius $\rho$, we write
$$ \operatorname{pow}(P, \Gamma) = \lvert OP \rvert^2 - \rho^2 . $$
The power is negative when $P$ is inside $\Gamma$, zero when $P$ is on $\Gamma$, and positive when $P$ is outside $\Gamma$. These are the sign conventions of the chapter, together with the directed lengths of @sec:rax-directed-lengths. With them the absolute value goes away.

::: proposition prop:rax-power (The power as a product) {lean="none: G24 writes no Lean; Mathlib has the unsigned form, EuclideanGeometry.Sphere.mul_dist_eq_abs_power"}
Let $\Gamma$ be a circle, let $P$ be a point, and let $\ell$ be a line through $P$ that meets $\Gamma$. If $\ell$ meets $\Gamma$ at two points $A$ and $B$, or if $\ell$ touches $\Gamma$ at a point $A$ and we put $B = A$, then
$$ \overline{PA} \cdot \overline{PB} = \operatorname{pow}(P, \Gamma) . $$
:::

@fig:rax-power shows a point $P$ inside the circle and a point $P$ outside.

::: figure fig:rax-power {fig=g24-rax-power width=0.9}
(a) For $P$ inside, $P$ is between $A$ and $B$ and the product is negative. (b) For $P$ outside, the secant and the tangent give the same positive number. The foot $F$ of the perpendicular from $O$ is the midpoint of the chord.
:::

::: proof
Let $O$ and $\rho$ be the centre and the radius of $\Gamma$. Let $F$ be the foot of the perpendicular from $O$ to $\ell$, with $F = O$ when $O$ is on $\ell$ (@fig:rax-power). First we show that $F$ is the midpoint of $AB$. If $A = B$, then $\ell$ is the tangent at $A$, so $OA \perp \ell$ by @thm:cir-tangent-radius (b), and $F = A$. If $A \ne B$ and $AB$ is a diameter, then $O$ is on $\ell$ and is the midpoint, and $F = O$. In the other cases @thm:cir-chord-perp (b) says that $F$ is the midpoint.

By @ex:rax-midpoint with the midpoint $F$ and rule (a) of @lem:rax-directed-rules (if $A = B = F$, both sides are $\lvert PF \rvert^2$),
$$ \overline{PA} \cdot \overline{PB} = \lvert PF \rvert^2 - \lvert FA \rvert^2 . $$
The angle at $F$ between $OF$ and $\ell$ is a right angle. By the theorem of Pythagoras (@thm:pyt-similar) in the triangles $OFP$ and $OFA$,
$$ \lvert OP \rvert^2 = \lvert OF \rvert^2 + \lvert FP \rvert^2, \qquad \rho^2 = \lvert OA \rvert^2 = \lvert OF \rvert^2 + \lvert FA \rvert^2 . $$
If a triangle is degenerate, because $F$ equals $O$, $P$ or $A$, the equation for it still holds, since one term is zero. We subtract the second equation from the first, and we get $\lvert PF \rvert^2 - \lvert FA \rvert^2 = \lvert OP \rvert^2 - \rho^2 = \operatorname{pow}(P, \Gamma)$.
:::

If $P$ is on $\Gamma$, then $P$ is $A$ or $B$, and both sides are zero. If $P$ is not on $\Gamma$ and $A \ne B$, rule (d) of @lem:rax-directed-rules gives a new proof of @lem:cir-inside. The point $P$ is between $A$ and $B$ exactly when $P$ is inside $\Gamma$.

## The converse

The product is the same for all lines through $P$ that meet the circle. The converse turns this into a test for four points on a circle.

::: theorem thm:rax-power-converse (The converse of the power of a point) {lean="none: G24 writes no Lean; Mathlib has the case of two crossing chords as EuclideanGeometry.cospherical_of_mul_dist_eq_mul_dist_of_angle_eq_pi"}
Let $AB$ and $CD$ be two different lines that meet at a point $P$, with $A \ne B$ and $C \ne D$. Assume that none of the four points $A$, $B$, $C$, $D$ is $P$. Then $A$, $B$, $C$, $D$ lie on one circle exactly when
$$ \overline{PA} \cdot \overline{PB} = \overline{PC} \cdot \overline{PD} . $$
:::

::: proof
The two lines meet only at $P$, and no point of the four is $P$. So $C$ and $D$ are not on the line $AB$, and the four points are different.

If the four points lie on a circle $\Gamma$, then @prop:rax-power for the lines $AB$ and $CD$ gives two products equal to $\operatorname{pow}(P, \Gamma)$.

Conversely, assume the equation. The points $A$, $B$, $C$ are not collinear, so a circle $\Gamma$ passes through them (@prop:cir-three-points). The line $CD$ meets $\Gamma$ at $C$, and by @cor:cir-line-twice at most at one more point. Let $D'$ be this second point, or $D' = C$ if the line touches $\Gamma$ at $C$. By @prop:rax-power for the two lines,
$$ \overline{PC} \cdot \overline{PD'} = \operatorname{pow}(P, \Gamma) = \overline{PA} \cdot \overline{PB} = \overline{PC} \cdot \overline{PD} . $$
As $C \ne P$, we can divide by $\overline{PC}$, and $\overline{PD'} = \overline{PD}$. A point of the line is fixed by its directed length from $P$, so $D' = D$, and $D$ is on $\Gamma$.
:::

The two lines must be different. On one line the products can be equal, but four points of a line lie on no circle. If $P = A$, the statement is still true, but it says little. Both sides say that $P$ is also $C$ or $D$, and three points that are not on a line always lie on a circle.

When two of the four points come together, the right form of the converse speaks of a tangent.

::: proposition prop:rax-tangent-converse (Tests for a tangent) {lean="none: G24 writes no Lean; Mathlib has a form of (a) as EuclideanGeometry.Sphere.isTangentAt_iff_dist_sq_eq_power"}
(a) Let $P$, $A$, $B$ be points of a line, with $A \ne B$ and $P$ different from $A$ and $B$. Let $T$ be a point that is not on this line. The circle through $A$, $B$, $T$ touches the line $PT$ at $T$ exactly when
$$ \overline{PA} \cdot \overline{PB} = \lvert PT \rvert^2 . $$

(b) Let $S$ and $T$ be points other than $P$ on two different lines through $P$, with $\lvert PS \rvert = \lvert PT \rvert$. Then exactly one circle touches the line $PS$ at $S$ and the line $PT$ at $T$.
:::

::: proof
(a) The circle $\Gamma$ through $A$, $B$, $T$ exists by @prop:cir-three-points. If $PT$ touches $\Gamma$ at $T$, then @prop:rax-power for the tangent and for the line $AB$ gives $\lvert PT \rvert^2 = \overline{PT} \cdot \overline{PT} = \operatorname{pow}(P, \Gamma) = \overline{PA} \cdot \overline{PB}$. Conversely, assume the equation. Let $T'$ be the second point of the line $PT$ on $\Gamma$, or $T' = T$ if the line touches $\Gamma$. By @prop:rax-power, $\overline{PT} \cdot \overline{PT'} = \overline{PA} \cdot \overline{PB} = \overline{PT} \cdot \overline{PT}$. As $T \ne P$, we get $\overline{PT'} = \overline{PT}$, so $T' = T$. The line $PT$ meets $\Gamma$ only at $T$, so it is the tangent at $T$.

(b) A circle that touches $PS$ at $S$ and $PT$ at $T$ has its centre on the perpendiculars to $PS$ at $S$ and to $PT$ at $T$ (@thm:cir-tangent-radius (b)). These perpendiculars are not parallel, since $PS$ and $PT$ are not parallel (@cor:pll-perp-to-parallel), so they meet at one point $O$, and there is at most one such circle. The point $O$ is not $S$: otherwise the triangle $PTS$ has a right angle at $T$, and $\lvert PS \rvert > \lvert PT \rvert$. In the same way $O \ne T$. By @thm:pyt-similar in the right triangles $OSP$ and $OTP$, $\lvert OS \rvert^2 = \lvert OP \rvert^2 - \lvert PS \rvert^2 = \lvert OT \rvert^2$. So the circle with the centre $O$ through $S$ passes through $T$, and it touches both lines by @thm:cir-tangent-radius (a).
:::

Part (b) is the converse with $A = B = S$ and $C = D = T$: the equation gives a circle that touches two lines.

## Two circles and a point on their chord

::: example ex:rax-two-chords (Four points on a circle from two circles)
Two circles $\Gamma_1$ and $\Gamma_2$ meet at two points $X$ and $Y$. Let $P$ be a point of the line $XY$ other than $X$ and $Y$. A line through $P$ meets $\Gamma_1$ at two points $A$ and $B$, and a second line through $P$ meets $\Gamma_2$ at two points $C$ and $D$. Prove that $A$, $B$, $C$, $D$ lie on one circle.
:::

*How the figure leads to the idea.* The line $XY$ passes through $P$ and meets both circles, so the product along $XY$ links them. Draw also $P$ between $X$ and $Y$: then $P$ is between $A$ and $B$ and between $C$ and $D$, and the signs agree, as the converse needs.

::: proof
The line $XY$ meets $\Gamma_1$ only at $X$ and $Y$ (@cor:cir-line-twice), so $P$ is not on $\Gamma_1$, and in the same way $P$ is not on $\Gamma_2$. So none of $A$, $B$, $C$, $D$ is $P$. By @prop:rax-power for three lines,
$$ \overline{PA} \cdot \overline{PB} = \operatorname{pow}(P, \Gamma_1) = \overline{PX} \cdot \overline{PY} = \operatorname{pow}(P, \Gamma_2) = \overline{PC} \cdot \overline{PD} . $$
The lines $AB$ and $CD$ are different, so by @thm:rax-power-converse the four points lie on one circle.
:::

The proof used one fact about $P$: it has the same power for both circles. @sec:rax-axis finds all such points.

::: check chk:rax-power
1. A circle has the centre $O$ and the radius $5$, and $\lvert OP \rvert = 3$. A chord through $P$ has $\lvert PA \rvert = 2$. Find $\overline{PA} \cdot \overline{PB}$ and $\lvert PB \rvert$.
2. Points $A$, $B$, $C$, $D$ lie on two lines through $P$, with $\overline{PA} = 2$, $\overline{PB} = 6$ on one line and $\overline{PC} = -3$, $\overline{PD} = -4$ on the other. Are they concyclic? What if $\overline{PD} = 4$?
3. In @ex:rax-two-chords, can $P$ be inside $\Gamma_1$ and outside $\Gamma_2$?
:::
