---
title: Cyclic quadrilaterals and angle chasing
---

Draw a triangle $ABC$ and its three altitudes $AD$, $BE$ and $CF$, with the feet $D$, $E$, $F$ on the lines $BC$, $CA$, $AB$. The altitudes meet at the orthocentre $H$. Now there are seven points: $A$, $B$, $C$, $D$, $E$, $F$ and $H$. They give $35$ groups of four points. Which of these groups lie on one circle?

::: figure fig:cyq-opening {fig=g24-cyq-opening width=0.62}
An acute triangle with its altitudes $AD$, $BE$, $CF$ and the orthocentre $H$. The solid circles have the diameters $BC$, $CA$, $AB$, and the dashed circles have the diameters $AH$, $BH$, $CH$. Each solid circle and the dashed circle of the same colour pass through the same two feet.
:::

@fig:cyq-opening shows six such groups. The circle with the diameter $BC$ passes through $E$ and $F$, because the angles $\angle BEC$ and $\angle BFC$ are right angles. The circle with the diameter $AH$ passes through $E$ and $F$ for the same reason. There are four more circles of this kind.

This chapter is about the work that comes after the circles are found. You join equal angles from one circle to the next until you reach the angle that you want. This is called angle chasing. With the directed angles of Chapter 1 a chase is one proof for every picture. @sec:cyq-altitudes to @sec:cyq-method build the tools and the habits of a chase, and @sec:cyq-olympiad solves a harder problem of the International Mathematical Olympiad.

## Goals

After this chapter you can:

1. find the six circles of the altitudes, and use the reflections of the orthocentre in the sides;
2. prove that the orthocentre is the incentre of the triangle of the feet when the triangle is acute, and say what happens when it is obtuse;
3. recognise antiparallel lines, and use them with the line from a vertex to the circumcentre;
4. use the midpoint of an arc as the centre of a circle through two vertices and the incentre;
5. prove Miquel's theorem for a triangle and for four lines, and find the Miquel point of a figure;
6. plan a chase from the given to the wanted, look for the fourth point of a circle, and introduce an extra point when the direct chase stops;
7. write a complete solution of an olympiad problem, with all positions and all cases where points coincide.

## What you need

You need all of Chapter 1, and above all the directed angle (@def:dan-directed-angle) with its laws (@prop:dan-laws). You need the test for four points on a circle (@thm:dan-concyclic), the tangent (@prop:dan-tangent) and Reim's theorem (@thm:dan-reim). From S16 you need the circle theorems of Chapter 8, among them the angle in a semicircle (@cor:cir-semicircle). The centres of a triangle come from S16 Chapter 9: the circumcentre, the incentre and the orthocentre (@thm:ctr-circumcentre, @thm:ctr-incentre, @thm:ctr-orthocentre). Some problems use similar triangles (@thm:smr-aa, @thm:smr-sas) and the law of sines (@thm:law-sines-circle).

::: note {for=teachers}
Each proof here is one chase that covers all pictures, and the facts of position come separately. Show the students that both parts are needed. @sec:cyq-altitudes and @sec:cyq-antiparallel fit two meetings, @sec:cyq-arc-midpoint and @sec:cyq-miquel one each, and @sec:cyq-method and @sec:cyq-olympiad two. Let the students try each olympiad problem for twenty minutes before they read the solution.
:::
