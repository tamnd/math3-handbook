---
title: Barycentric coordinates
---

A light frame has the shape of a triangle $ABC$ with the sides $a$, $b$, $c$. We hang weights of $a$, $b$ and $c$ grams at the vertices $A$, $B$, $C$ (@fig:bry-opening). At which point does the frame balance on a needle? The weights at $B$ and $C$ balance at the point $D$ of $BC$ with $b \lvert BD \rvert = c \lvert DC \rvert$. So $D$ is the foot of the bisector from $A$, and the balance point is on the bisector $AD$. The same holds at $B$ and $C$, so the frame balances at the incentre $I$.

::: figure fig:bry-opening {fig=g24-bry-opening width=0.55}
The weights $a$, $b$, $c$ at the vertices. The weights at $B$ and $C$ balance at the foot $D$ of the bisector, and the frame balances at the incentre $I$.
:::

The balance point of the weights $x$, $y$, $z$ is the point $(xA + yB + zC)/(x + y + z)$. In this chapter the three weights are the coordinates of a point. They come from three signed areas, so Ceva's theorem and Menelaus's theorem become determinants. The dot product gives distances, right angles and circles. At the end we use the coordinates on two olympiad problems, and we say when another method is better.

## Goals

After this chapter you can:

1. find the barycentric coordinates of a point from three areas, and those of the centres of a triangle;
2. write the equation of a line, test three points for a line and three lines for a point, and compute an area;
3. compute a distance and test a right angle;
4. write the equation of a circle from the powers of the vertices;
5. find the isogonal conjugate of a point and the radical axis of the incircle and the nine-point circle;
6. decide when coordinates are the right tool for an olympiad problem.

## What you need

From S23 you need vectors and the dot product (@thm:two-directions, @prop:dot-rules, @prop:dot-self, @cor:dot-perpendicular, @prop:line-normal-equation). From S16 you need the centroid and the incentre (@thm:ctr-centroid, @thm:ctr-incentre), similar triangles and the bisector (@thm:smr-aa, @thm:smr-angle-bisector), circles (@prop:cir-three-points, @def:cir-tangent, @thm:cir-tangent-radius, @cor:cir-semicircle) and the power of a point (@def:cir-power). From S12 you need @thm:pyth-theorem, from S19 @prop:law-area and @thm:law-sines-circle, and from S24 @thm:ieq-mean-three. From Chapter 3 you need the power and the radical axis (@prop:rax-power, @def:rax-radical-axis, @thm:rax-radical-axis). From Chapter 4 you need the signed area and the Gergonne point (@def:cev-signed-area, @lem:cev-signed-rules, @prop:cev-centres). From Chapter 5 you need the incircle, the excircles and the nine-point circle (@prop:tcc-tangent-lengths, @prop:tcc-touch-points, @prop:tcc-excentres, @prop:tcc-exradius, @def:tcc-nagel, @thm:tcc-nine-point, @prop:tcc-ah-om). From Chapter 7 you need isogonal conjugates (@def:lgt-isogonal, @thm:lgt-isogonal, @prop:lgt-symmedian-ratio).

::: note {for=teachers}
@sec:bry-areas and @sec:bry-lines fit one meeting, @sec:bry-distance and @sec:bry-circles one meeting, and @sec:bry-conjugates and @sec:bry-choice one meeting. Let the students compute each formula on the triangle with the sides $13$, $14$, $15$ before they prove it. Then they see the size of the numbers that a solution with coordinates must carry.
:::
