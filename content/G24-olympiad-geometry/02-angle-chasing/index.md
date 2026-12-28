---
title: Cyclic quadrilaterals and angle chasing
---

Draw a triangle $ABC$ and its three altitudes $AD$, $BE$ and $CF$, with the feet $D$, $E$, $F$ on the lines $BC$, $CA$, $AB$. The altitudes meet at the orthocentre $H$. Now there are seven points: $A$, $B$, $C$, $D$, $E$, $F$ and $H$. They give $35$ groups of four points. Which of these groups lie on one circle?

::: figure fig:cyq-opening {fig=g24-cyq-opening width=0.62}
An acute triangle with its altitudes $AD$, $BE$, $CF$ and the orthocentre $H$. The solid circles have the diameters $BC$, $CA$, $AB$, and the dashed circles have the diameters $AH$, $BH$, $CH$. Each solid circle and the dashed circle of the same colour pass through the same two feet.
:::

@fig:cyq-opening shows six such groups. The circle with the diameter $BC$ passes through $E$ and $F$, because the angles $\angle BEC$ and $\angle BFC$ are right angles. The circle with the diameter $AH$ passes through $E$ and $F$ for the same reason. There are four more circles of this kind. Thus one triangle with its altitudes holds six cyclic quadrilaterals, and each of them gives equal angles. An olympiad problem about altitudes is often a problem about these six circles.

This chapter is about the work that comes after the circles are found. You join equal angles from one circle to the next until you reach the angle that you want. This is called angle chasing. With the directed angles of Chapter 1 a chase is one proof for every picture. @sec:cyq-altitudes proves the six circles and their consequences. @sec:cyq-antiparallel studies the line through two feet, and @sec:cyq-arc-midpoint finds a circle with its centre on the circumcircle. @sec:cyq-miquel proves Miquel's theorem, which makes circles meet at one point. @sec:cyq-method collects the habits of a good chase, and @sec:cyq-olympiad uses all the tools on problems of the International Mathematical Olympiad.

## Goals

After this chapter you can:

1. find the six circles of the altitudes, and use the reflections of the orthocentre in the sides;
2. prove that the orthocentre is the incentre of the triangle of the feet when the triangle is acute, and say what happens when it is obtuse;
3. recognise antiparallel lines, and use them to find the angle between a side and the line from a vertex to the circumcentre;
4. use the midpoint of an arc as the centre of a circle through two vertices and the incentre;
5. prove Miquel's theorem for a triangle and for four lines, and find the Miquel point of a figure;
6. plan a chase from the given to the wanted, look for the fourth point of a circle, and introduce an extra point when the direct chase stops;
7. write a complete solution of an olympiad problem, with all positions and all cases where points coincide.

## What you need

You need all of Chapter 1, and above all the directed angle (@def:dan-directed-angle) with its laws (@prop:dan-laws), the test for four points on a circle (@thm:dan-concyclic), the tangent (@prop:dan-tangent) and Reim's theorem (@thm:dan-reim). From S16 you need the circle theorems of Chapter 8, among them the angle in a semicircle (@cor:cir-semicircle). You also need the centres of a triangle from S16 Chapter 9: the circumcentre, the incentre and the orthocentre (@thm:ctr-circumcentre, @thm:ctr-incentre, @thm:ctr-orthocentre). Some problems use similar triangles (@thm:smr-aa, @thm:smr-sas) and the law of sines (@thm:law-sines-circle).

::: note {for=teachers}
The chapter turns the directed angle of Chapter 1 into a working tool. Each proof here is one chase that covers all pictures, and the facts of position are proved separately, when a problem asks for an ordinary angle or for a point inside a segment. Show the students that both parts are needed. @sec:cyq-altitudes and @sec:cyq-antiparallel fit two meetings, @sec:cyq-arc-midpoint and @sec:cyq-miquel one each, and @sec:cyq-method and @sec:cyq-olympiad two or three. Let the students try each olympiad problem for twenty minutes before they read the solution. A good exercise for a club is to take a solution of the book and find every place where a point could coincide with another. Coxeter and Greitzer [@coxeter1967] treat the orthic triangle and Miquel's theorem in the classical way, with ordinary angles, and a comparison with this chapter is instructive.
:::
