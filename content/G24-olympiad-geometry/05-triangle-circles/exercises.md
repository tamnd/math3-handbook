---
title: Exercises
---

Say in each proof which points may coincide, and treat the right and the isosceles triangles.

::: exercise exr:tcc-four-triangles {level=1}
The triangle $ABC$ has no right angle, and $H$ is its orthocentre. Prove that the triangles $ABC$, $HBC$, $HCA$, $HAB$ have the same nine-point circle.
:::

::: exercise exr:tcc-numbers {level=1}
Let $a = 14$, $b = 15$, $c = 13$. Find $s$, the area $K$, $r$, $R$, $r_a$, $r_b$, $r_c$ and $\lvert OI \rvert$. Check that $r_a + r_b + r_c = 4R + r$ and $1/r = 1/r_a + 1/r_b + 1/r_c$.
:::

::: exercise exr:tcc-antipode {level=1}
The triangle $ABC$ has no right angle at $B$ or $C$. Let $P$ be the point of $\Gamma$ opposite to $A$. Find the feet $P_b$, $P_c$ and the Simson line of $P$. Check @prop:tcc-simson-midpoint for this point.
:::

::: exercise exr:tcc-right-radii {level=1}
The triangle $ABC$ has the right angle at $C$. Prove that $r = s - c$, $r_a = s - b$, $r_b = s - a$ and $r_c = s$. Test the result on $a = 3$, $b = 4$, $c = 5$.
:::

::: exercise exr:tcc-exradii-area {level=2}
Prove that $\dfrac1r = \dfrac1{r_a} + \dfrac1{r_b} + \dfrac1{r_c}$.
:::

::: exercise exr:tcc-heron {level=2}
Put $B$ at the origin and $C$ at $(a, 0)$, with $A$ above the $x$-axis. Show that $I = (s - b, r)$ and $I_a = (s - c, -r_a)$. Use $BI \perp BI_a$ to prove $r r_a = (s - b)(s - c)$. Deduce Heron's formula $K^2 = s(s - a)(s - b)(s - c)$ and $K^2 = r r_a r_b r_c$.
:::

::: exercise exr:tcc-sum-exradii {level=2}
Prove that $r_a + r_b + r_c = 4R + r$. Use $(s - b)(s - c) + s(s - a) = bc$ and $K = abc/(4R)$.
:::

::: exercise exr:tcc-from-oha {level=2}
The points $O$, $H$ and $A$ of a triangle are given. Prove that $M_a = O + \tfrac12 (H - A)$. If $H \ne A$, prove that the three points fix the triangle, up to the names of $B$ and $C$. If $H = A$, prove that they do not.
:::

::: exercise exr:tcc-orthic-sides {level=2}
The triangle $ABC$ is acute, with the orthic triangle $DEF$. Prove $\lvert EF \rvert = R \sin 2A$ in two ways: (a) with @prop:tcc-pedal-sides for the point $H$; (b) with the circle with the diameter $BC$.
:::

::: exercise exr:tcc-ai-aia {level=3}
Prove that $\lvert AI \rvert \cdot \lvert AI_a \rvert = bc$. Use the power of $A$ for the circle with the centre $L$ of @cor:tcc-incentre-excentre.
:::

::: exercise exr:tcc-pedal-centres {level=3}
Find the sides of the pedal triangles of $O$ and of $I$ with @prop:tcc-pedal-sides. Prove that the pedal triangle of $I$ has the angles $90^\circ - \tfrac12 A$, $90^\circ - \tfrac12 B$, $90^\circ - \tfrac12 C$.
:::

::: exercise exr:tcc-poncelet {level=3}
The triangle $ABC$ has the circumcircle $\Gamma$ and the incircle $\omega$. Let $P$ be any point of $\Gamma$. Prove that there are points $Q$, $Q'$ of $\Gamma$ such that $\omega$ is the incircle of the triangle $PQQ'$.
:::

::: exercise exr:tcc-simson-angle {level=3}
Let $P$ and $Q$ be points of $\Gamma$, not vertices, with the Simson lines $s_P$ and $s_Q$. Prove that $\measuredangle(s_P, BC) \equiv \measuredangle ACP + 90^\circ$ and $\measuredangle(s_P, s_Q) \equiv \measuredangle QCP$. Deduce that the Simson lines of the two ends of a diameter are perpendicular.
:::

::: exercise exr:tcc-fagnano {level=3}
The triangle $ABC$ is acute. Let $X$, $Y$, $Z$ be points of the sides $BC$, $CA$, $AB$. Prove that the perimeter of $XYZ$ is at least the perimeter of the orthic triangle.
:::

::: exercise exr:tcc-imo2002 {level=4 source=imo2002}
(IMO 2002, Problem 2.) The segment $BC$ is a diameter of a circle with the centre $O$. Let $A$ be a point of the circle, other than $B$, with $\angle AOC > 60^\circ$. The chord $EF$ is the perpendicular bisector of $AO$. Let $D$ be the midpoint of the minor arc $AB$. The line through $O$ parallel to $AD$ meets $AC$ at $J$. Prove that $J$ is the incentre of the triangle $CEF$.
:::

::: exercise exr:tcc-imo1994 {level=4 source=imo1994}
(IMO 1994, Problem 2.) The triangle $ABC$ has $\lvert AB \rvert = \lvert AC \rvert$, and $M$ is the midpoint of $BC$. The point $O$ of the line $AM$ has $OB \perp AB$. Let $Q$ be a point of the segment $BC$, other than $B$ and $C$. The points $E$ of the line $AB$ and $F$ of the line $AC$ are such that $E$, $Q$, $F$ are different and collinear. Prove that $OQ \perp EF$ exactly when $\lvert QE \rvert = \lvert QF \rvert$.
:::

## Talk about it

- The nine-point circle has nine points, but a right triangle has fewer. Explain to a partner which points coincide, and why the theorem still holds.
- The excircle opposite $A$ touches the side $BC$ but lies outside the triangle. Which length in this chapter would you guess wrong without a figure, and why?
- @thm:tcc-simson needs three cases. Could one directed angle chase cover all of them? Try it with a partner.
