---
title: Exercises
---

In @exr:pbf-polar-pascal and @exr:pbf-four-tangents, $\omega$ is a circle with the centre $O$, as in @sec:pbf-brianchon. In the other exercises the letters are those of @sec:pbf-feuerbach, with the circumcircle $\Gamma$ and the orthocentre $H$. The last ten exercises are a mixed set, and they do not say which tool to use.

::: exercise exr:pbf-menelaus {level=3}
Prove @thm:pbf-pascal (a) with Menelaus's theorem when the lines $AB$, $CD$, $EF$ form a triangle $PQR$, with $P = AB \cap CD$, $Q = CD \cap EF$ and $R = EF \cap AB$. Apply @thm:cev-menelaus to $PQR$ and each of the lines $DE$, $BC$, $FA$. Multiply the three products, and use the powers of $P$, $Q$, $R$.
:::

::: exercise exr:pbf-three-tangents {level=2}
Let $ABC$ be a triangle with $b \ne c$, and let the tangent to $\Gamma$ at $A$ meet $BC$ at $X$. Prove that $\lvert XB \rvert / \lvert XC \rvert = c^2/b^2$. Deduce that if $a$, $b$, $c$ are different, the tangents at $A$, $B$, $C$ meet the opposite side lines at three points of one line.
:::

::: exercise exr:pbf-conic {level=2}
Pascal's theorem holds for six points of an ellipse, a parabola or a hyperbola, the *conics*; this book only names these curves. Prove it for the ellipse $x^2/p^2 + y^2/q^2 = 1$ with the map $\varphi(x, y) = (x, qy/p)$, which takes the circle $x^2 + y^2 = p^2$ to the ellipse.
:::

::: exercise exr:pbf-polar-pascal {level=3}
Let $A$, $B$, $C$, $D$ be four different points of $\omega$. The lines $AB$ and $CD$ do not pass through $O$ and meet at $P$. Let $AD$ and $BC$ meet at $X$, and $AC$ and $BD$ at $Y$. The tangents at $A$ and $B$ meet at $U$, and those at $C$ and $D$ at $V$. Use @ex:pbf-tangents twice to show that $U$, $V$, $X$, $Y$ lie on one line. Prove that this line is the polar of $P$.
:::

::: exercise exr:pbf-four-tangents {level=3}
A convex quadrilateral $ABCD$ has an incircle $\omega$, which touches $AB$, $BC$, $CD$, $DA$ at $K$, $L$, $M$, $N$. The lines $KL$ and $MN$ meet at $X$. Prove that $X$ lies on the line $AC$. Use @ex:pbf-tangents twice.
:::

::: exercise exr:pbf-distance {level=3}
This exercise finds the distances of @thm:pbf-feuerbach from coordinates.

(a) Show that $a(a - b)(a - c) + b(b - c)(b - a) + c(c - a)(c - b) = abc - 8(s - a)(s - b)(s - c)$.

(b) Use the proof of @prop:bry-incircle-nine-point at $I = \tfrac{1}{2s}(a, b, c)$, the area $K = rs = abc/(4R)$ and Heron's formula (@exr:tcc-heron). Show that $\operatorname{pow}(I, \nu) = r^2 - Rr$, and deduce $\lvert NI \rvert = \tfrac12 R - r$.

(c) The powers of $A$, $B$, $C$ for $\omega_a$ are $s^2$, $(s - c)^2$, $(s - b)^2$. Show in the same way that $\operatorname{pow}(I_a, \nu) = r_a^2 + Rr_a$, and deduce $\lvert NI_a \rvert = \tfrac12 R + r_a$.
:::

::: exercise exr:pbf-four-points {level=2}
Let $a = 14$, $b = 15$, $c = 13$. Find $F_a$, and the points $F_b$ and $F_c$ where $\nu$ touches the excircles opposite $B$ and $C$. Check with @eq:bry-circle that $F$ lies on $\nu$. Which of the four points lie inside the triangle?
:::

::: exercise exr:pbf-simson {level=2}
Let $ABC$ be a triangle that is not equilateral, and let $P = 2F - H$, so $F$ is the midpoint of $HP$. Prove that $P$ lies on $\Gamma$. If $P$ is not a vertex, prove that the Simson line of $P$ passes through $F$. Show the same for $F_a$.
:::

::: exercise exr:pbf-pappus-ratios {level=2}
Two lines meet at $O$. The points $A$, $C$, $E$ of the first line and $B$, $D$, $F$ of the second are different, and none of them is $O$. If $AB \parallel DE$ and $BC \parallel EF$, prove with ratios of lengths that $CD \parallel FA$.
:::

::: exercise exr:pbf-ruler-tangent {level=2}
Five different points $A$, $B$, $C$, $D$, $E$ of a circle are drawn, but not the circle. Construct the tangent at $A$ with a ruler only. Which lines must meet for your construction to work?
:::

::: exercise exr:pbf-incentre-line {level=3}
The bisectors from $B$ and $C$ meet $\Gamma$ again at $B_1$ and $C_1$. Let $P$ be a point of $\Gamma$ other than $A$, $B$, $C$, $B_1$, $C_1$. The line $PC_1$ meets $AB$ at $X$, and $PB_1$ meets $AC$ at $Y$. Prove that $X$, $I$, $Y$ lie on one line.
:::

::: exercise exr:pbf-common-tangent {level=2}
Let $a$, $b$, $c$ be different. Show that the common tangent of $\omega$ and $\nu$ at $F$ meets $BC$ at $(0 : c - a : b - a)$ if $b + c \ne 2a$, and that it is parallel to $BC$ if $b + c = 2a$. What happens for $a = 14$, $b = 15$, $c = 13$?
:::

::: exercise exr:pbf-feuerbach-line {level=2}
Let $b \ne c$, and let $T$ be the reflection of $D$ in the line $AI$. Prove that $M$, $T$, $F$ lie on one line, with $\overline{MT} \cdot \overline{MF} = \tfrac14 (b - c)^2$. Prove that $S$, $H_a$, $T$, $F$ lie on one circle.
:::

::: exercise exr:pbf-midpoint-distances {level=3}
Let $ABC$ be a triangle that is not equilateral, and let $M_a = M$. Prove that one of the distances $\lvert FM_a \rvert$, $\lvert FM_b \rvert$, $\lvert FM_c \rvert$ is the sum of the other two.
:::

::: exercise exr:pbf-simson-antipodes {level=3}
Let $PP'$ be a diameter of $\Gamma$, with neither end a vertex. Prove that the Simson lines of $P$ and $P'$ are perpendicular and meet on $\nu$.
:::

::: exercise exr:pbf-imo2019 {level=4 source=imo2019}
(IMO 2019, Problem 2.) The points $A_1$ and $B_1$ lie on the sides $BC$ and $AC$ of a triangle $ABC$. Take $P$ on the segment $AA_1$ and $Q$ on the segment $BB_1$ with $PQ \parallel AB$. The point $P_1$ lies on the line $PB_1$, with $B_1$ strictly between $P$ and $P_1$, and $\angle PP_1C = \angle BAC$. The point $Q_1$ lies on the line $QA_1$, with $A_1$ strictly between $Q$ and $Q_1$, and $\angle CQ_1Q = \angle CBA$. Prove that $P$, $Q$, $P_1$, $Q_1$ lie on one circle.
:::

::: exercise exr:pbf-imo2021 {level=4 source=imo2021}
(IMO 2021, Problem 4.) A convex quadrilateral $ABCD$ has an incircle with the centre $I$. The circle $\Omega$ passes through $A$, $I$ and $C$. It meets the line $AB$ beyond $A$ at $X$, and the line $BC$ beyond $C$ at $Z$. It meets the line $AD$ beyond $D$ at $Y$, and the line $CD$ beyond $D$ at $T$. Prove that $\lvert AD \rvert + \lvert DT \rvert + \lvert TX \rvert + \lvert XA \rvert = \lvert CD \rvert + \lvert DY \rvert + \lvert YZ \rvert + \lvert ZC \rvert$.
:::

::: exercise exr:pbf-imo2011 {level=4 source=imo2011}
(IMO 2011, Problem 6.) The triangle $ABC$ is acute, and the line $\ell$ touches its circumcircle $\Gamma$. Reflect $\ell$ in the lines $BC$, $CA$ and $AB$ to get the lines $\ell_a$, $\ell_b$ and $\ell_c$. Show that the circumcircle of the triangle formed by $\ell_a$, $\ell_b$, $\ell_c$ touches $\Gamma$.
:::

## Talk about it

- Pascal's theorem has three cases, but its proof treats them at once. Explain to a partner how the point $\infty$ makes this possible.
- In Chapter 5 the figures showed that the nine-point circle touches four circles. How sure were you before the proof? Draw a figure in which two circles miss each other by a gap too small to see.
- Feuerbach's theorem has two proofs in this chapter. Which one tells you more, and which one would you use in a contest?
