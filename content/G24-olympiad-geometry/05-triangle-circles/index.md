---
title: The circles of a triangle
---

Draw a triangle $ABC$ with three different sides and its orthocentre $H$. Mark nine points: the midpoints of the three sides, the feet of the three altitudes, and the midpoints of $AH$, $BH$ and $CH$. A compass finds one circle through all nine. Now draw the incircle. It seems to touch the first circle at one point (@fig:tcc-opening). Why do nine points lie on one circle, and why do the two circles touch?

::: figure fig:tcc-opening {fig=g24-tcc-opening width=0.62}
A triangle with its nine points: the midpoints of the sides (black dots), the feet of the altitudes (coloured dots) and the midpoints of $AH$, $BH$, $CH$ (rings). One circle passes through all nine. The dashed incircle seems to touch it.
:::

S16 stated the first fact and gave its proof as an exercise. @sec:tcc-nine-point proves it with vectors. Then the proof holds for every triangle, acute, right or obtuse. The second fact is the theorem of Feuerbach. This chapter collects the circles and the lengths that a proof of it needs. Chapter 12 proves it.

A triangle has more circles than the circumcircle and the incircle. Three more circles touch the three side lines from outside (@sec:tcc-excircles). Their centres form a triangle with $I$ as its orthocentre (@sec:tcc-excentral). The distance from $O$ to $I$ comes from the power of a point (@sec:tcc-euler-relation). The feet of the perpendiculars from a point to the side lines lie on a line exactly when the point is on the circumcircle (@sec:tcc-simson). @sec:tcc-olympiad solves two olympiad problems with these tools.

## Goals

After this chapter you can:

1. prove that nine points lie on one circle, and find its centre and radius from $O$ and $H$;
2. find the tangent lengths, the radii and the touch points of the incircle and the three excircles from $a$, $b$, $c$;
3. use the triangle of the excentres, with $I$ as its orthocentre and the circumcircle as its nine-point circle;
4. prove Euler's relation $\lvert OI \rvert^2 = R^2 - 2Rr$ and the inequality $R \ge 2r$;
5. compute the sides of a pedal triangle, and prove that the feet are collinear exactly for points of the circumcircle;
6. solve olympiad problems with excircles and pedal triangles, with all cases of the figure.

## What you need

From S16 you need the centres of a triangle (@thm:ctr-incentre, @thm:ctr-orthocentre, @thm:ctr-euler-line). You also need the theorems on circles and tangents (@cor:cir-semicircle, @thm:cir-tangent-radius, @thm:cir-equal-tangents, @prop:cir-line-distance, @lem:cir-inside). You need vectors from S23 (@def:coord-position-vector, @prop:midpoint-vector, @cor:dot-perpendicular) and the law of sines with the circumradius from S19 (@thm:law-sines-circle). From Chapter 1 you need directed angles (@prop:dan-laws, @thm:dan-concyclic, @prop:dan-tangent). From Chapter 2 you need the reflections of $H$ (@thm:cyq-reflect-orthocentre) and the midpoint of the arc (@thm:cyq-arc-midpoint). From Chapter 3 you need the power of a point (@prop:rax-power).

::: note {for=teachers}
The chapter is a catalogue, and each item has a full proof. Insist on the vector proof of @prop:tcc-ah-om: it needs no figure and covers obtuse triangles. The excircles in @sec:tcc-excircles are built from their tangent lengths, so the students see why the excircle touches the side between the vertices. @sec:tcc-nine-point, @sec:tcc-excircles and @sec:tcc-excentral fit one meeting each. @sec:tcc-euler-relation and @sec:tcc-simson fit one meeting together, and @sec:tcc-olympiad fits two. A good activity is to let the students find the Simson line with a set square before they read the proof. The numbers of the triangle with the sides 13, 14 and 15 (@exr:tcc-numbers) make a good test of every formula. Coxeter and Greitzer [@coxeter1967] treat the same circles with ordinary angles.
:::
