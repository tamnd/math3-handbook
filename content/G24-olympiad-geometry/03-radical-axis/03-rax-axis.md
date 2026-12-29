---
title: The radical axis
---

The proof of @ex:rax-two-chords needed only a point with the same power for two circles. We now find all such points. Two different circles with one centre have none. At every point, the difference of the powers is the difference of the squares of the radii, and it is not zero. For different centres the difference is a linear function of the position.

## The difference of two powers

::: lemma lem:rax-difference (The difference of the powers) {lean="none: G24 writes no Lean"}
Let $\Gamma_1$ and $\Gamma_2$ be circles with the centres $O_1 \ne O_2$ and the radii $\rho_1$ and $\rho_2$, and let $d = \lvert O_1 O_2 \rvert$. On the line $O_1 O_2$, directed from $O_1$ to $O_2$, let $K$ be the point with
$$ \overline{O_1 K} = \frac{d^2 + \rho_1^2 - \rho_2^2}{2d} , $$
and let $\ell$ be the line through $K$ perpendicular to $O_1 O_2$. For a point $P$, let $F$ be the foot of the perpendicular from $P$ to $O_1 O_2$, and put $\delta(P) = \overline{KF}$. Then
$$ \operatorname{pow}(P, \Gamma_1) - \operatorname{pow}(P, \Gamma_2) = 2d \, \delta(P) . $$
:::

The number $\delta(P)$ is the distance from $P$ to $\ell$ with a sign: it is positive on the side of $\ell$ towards which $O_2$ lies from $O_1$.

::: proof
By @thm:pyt-similar in the triangles $PFO_1$ and $PFO_2$, which have a right angle at $F$, we get $\lvert PO_i \rvert^2 = \lvert PF \rvert^2 + \lvert FO_i \rvert^2$ for $i = 1, 2$. This holds also when $P = F$ or $F = O_i$. So the difference of the powers is $\lvert FO_1 \rvert^2 - \lvert FO_2 \rvert^2 - \rho_1^2 + \rho_2^2$. Take the ruler on $O_1 O_2$ with $O_1$ at $0$ and $O_2$ at $d$, and let $F$ be at $x$. Then $\lvert FO_1 \rvert^2 - \lvert FO_2 \rvert^2 = x^2 - (x - d)^2 = 2dx - d^2$. With $k = \overline{O_1 K}$ the right side becomes $2dx - (d^2 + \rho_1^2 - \rho_2^2) = 2d(x - k)$, and $x - k = \overline{KF}$.
:::

## The axis in each position

::: definition def:rax-radical-axis (Radical axis) {lean="none: G24 writes no Lean; the radical axis is not in Mathlib"}
Let $\Gamma_1$ and $\Gamma_2$ be circles with different centres. The set of points $P$ with $\operatorname{pow}(P, \Gamma_1) = \operatorname{pow}(P, \Gamma_2)$ is the **radical axis** of $\Gamma_1$ and $\Gamma_2$.
:::

Two circles *touch* when they have exactly one common point.

::: theorem thm:rax-radical-axis (The radical axis) {lean="none: G24 writes no Lean; the radical axis is not in Mathlib"}
Let $\Gamma_1$ and $\Gamma_2$ be circles with different centres.

(a) The radical axis is the line $\ell$ of @lem:rax-difference. It is perpendicular to the line of the centres.

(b) If the circles meet at two points $X$ and $Y$, the radical axis is the line $XY$.

(c) If the circles touch at $T$, then $T$ is on the line of the centres, and the radical axis is the common tangent at $T$.

(d) If the circles have no common point, every point of the radical axis is outside both circles.

(e) From a point of the radical axis outside the circles, the tangents to the two circles have equal lengths.
:::

@fig:rax-axis shows the three positions.

::: figure fig:rax-axis {fig=g24-rax-axis width=1.0}
The radical axis, dashed, for two circles that meet, that touch, and that have no common point. In each panel it is perpendicular to the line of the centres. In the third panel it passes between the circles.
:::

::: proof
(a) By @lem:rax-difference, the two powers are equal exactly when $\delta(P) = 0$, that is, when the foot $F$ is $K$. This holds exactly for the points of $\ell$.

(b) The points $X$ and $Y$ have the power $0$ for both circles, so they are on $\ell$. Two different points fix a line, so $\ell = XY$.

(c) Suppose that $T$ is not on the line $O_1 O_2$. Let $F$ be the foot of the perpendicular from $T$, and let $T'$ be the point with $F$ the midpoint of $TT'$. By @thm:pyt-similar, $\lvert O_i T' \rvert^2 = \lvert O_i F \rvert^2 + \lvert FT' \rvert^2 = \lvert O_i T \rvert^2$ for $i = 1, 2$, so $T' \ne T$ is a second common point. This is false, so $T$ is on $O_1 O_2$. The point $T$ has the power $0$ for both circles, so $T$ is on $\ell$, and $T = K$. Thus $\ell$ is perpendicular to the radii $O_1 T$ and $O_2 T$ at $T$, and by @thm:cir-tangent-radius (a) it touches both circles at $T$.

(d) A point of $\ell$ on $\Gamma_1$ has the power $0$ for $\Gamma_1$, so also for $\Gamma_2$, and it is a common point. So $\ell$ does not meet $\Gamma_1$. The distance from $O_1$ to $\ell$ is $\lvert O_1 K \rvert$, so by @prop:cir-line-distance, $\lvert O_1 K \rvert > \rho_1$. For $P$ on $\ell$, @thm:pyt-similar gives $\lvert O_1 P \rvert^2 = \lvert O_1 K \rvert^2 + \lvert KP \rvert^2 > \rho_1^2$. The same holds for $\Gamma_2$.

(e) By @prop:rax-power, the square of each tangent is the power of the point for its circle.
:::

Two circles with different centres and no common point have no common chord, but they still have a radical axis. The reason is @lem:rax-difference: the difference of the powers is a linear function of the position, and it is zero on a whole line. @exr:rax-construct-axis builds this line with ruler and compass.

::: pitfall pit:rax-tangent-circles (Tangent circles)
For two circles that touch at $T$, the phrase "the line through the common points" has no meaning, because there is only one common point. A proof that names the radical axis $XY$ must treat this case separately. By part (c) the axis is the common tangent at $T$, and a product $\overline{PX} \cdot \overline{PY}$ becomes $\lvert PT \rvert^2$.
:::

## The midpoint of a common tangent

::: example ex:rax-tangent-midpoint (The common chord halves a common tangent)
Two circles $\Gamma_1$ and $\Gamma_2$ meet at two points $X$ and $Y$. A common tangent touches $\Gamma_1$ at $S$ and $\Gamma_2$ at $T$, with $S \ne T$. Prove that the line $XY$ passes through the midpoint of $ST$.
:::

*How the figure leads to the idea.* The line $XY$ is the radical axis. From the midpoint $M$ of $ST$, the tangents $MS$ and $MT$ to the two circles have equal lengths. Part (e) read backwards puts $M$ on the axis.

::: proof
Let $M$ be the midpoint of $ST$. The line $MS$ touches $\Gamma_1$ at $S$, so @prop:rax-power gives $\operatorname{pow}(M, \Gamma_1) = \lvert MS \rvert^2$. In the same way $\operatorname{pow}(M, \Gamma_2) = \lvert MT \rvert^2$. These are equal, so $M$ is on the radical axis, which is the line $XY$ by @thm:rax-radical-axis (b).
:::

@exr:rax-tangent-midpoints treats all common tangents of two circles.

::: check chk:rax-axis
1. Find the radical axis of the circles $x^2 + y^2 = 9$ and $(x - 5)^2 + y^2 = 1$. Do the circles meet?
2. Two circles have the radii $5$ and $3$, and their centres are $8$ apart. Where is $K$? Explain the answer with part (c).
3. Two circles have no common point. Can a point inside one of them have equal powers for both?
:::
