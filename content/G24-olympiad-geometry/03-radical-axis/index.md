---
title: The power of a point and the radical axis
---

Draw three circles so that every two of them meet at two points. Each pair has a common chord, so there are three common chords. Extend them to lines. In every picture that you draw, the three lines pass through one point, or they are parallel, or they are one line. Why?

::: figure fig:rax-opening {fig=g24-rax-opening width=0.6}
Three circles, and the three lines through their common points. The three lines meet at one point $R$. The tangents from $R$ to the three circles have the same length.
:::

The angles of Chapter 2 do not answer the question. The ends of two of the chords lie on one circle, but the angles in this circle do not show where the third line goes. The answer comes from lengths. For a point $P$ and a circle, take a line through $P$ that meets the circle. The product of the two distances from $P$ to the circle along this line does not depend on the line. Up to its sign, this number is the power of $P$ of S16. The points that have the same power for two circles fill a line, and for two circles that meet this line is the line of the common chord. Three such lines meet at the point of equal power for all three circles, and this answers the question.

@sec:rax-directed-lengths gives lengths a sign, so that one formula covers all positions of the points. @sec:rax-power recalls the power and turns it into a test for four points on a circle. @sec:rax-axis studies the line of equal power for two circles, and @sec:rax-centre the point of equal power for three. @sec:rax-coaxal studies families of circles that share one such line. @sec:rax-olympiad solves two problems of the International Mathematical Olympiad with these tools.

## Goals

After this chapter you can:

1. compute with directed lengths on a line, and find the point that divides a segment in a given signed ratio;
2. find the power of a point as a product of directed lengths, and use the converse to prove that four points are concyclic or that a line touches a circle;
3. find the radical axis of two circles in every position, and prove that a point lies on it;
4. use the radical centre to prove that three lines are concurrent, and find the circle that cuts three circles at right angles;
5. describe the three kinds of coaxal sets and their limit points;
6. write an olympiad solution with the power of a point, with all cases where points coincide.

## What you need

You need the power of a point from S16 (@def:cir-power, @prop:cir-power), with the theorems on chords and tangents of that chapter (@thm:cir-chord-perp, @thm:cir-tangent-radius, @prop:cir-line-distance, @prop:cir-three-points). You also need the ruler of S16 (@prop:prf-between-numbers), the theorem of Pythagoras and its converse (@thm:pyt-similar, @thm:pyt-converse) and the midpoint theorem (@thm:pgm-midpoint). From Chapter 1 you need the directed angle (@def:dan-directed-angle), the test for four points on a circle (@thm:dan-concyclic) and the tangent (@prop:dan-tangent). Some proofs also use @cor:cir-semicircle, @prop:cns-two-circles and the triangle inequality (@thm:iso-triangle-inequality) from S16. They also use the law of sines from S19 (@thm:law-sines-circle) and @prop:dan-signed from Chapter 1.

::: note {for=teachers}
The chapter changes the tool from angles to lengths. Chapter 2 proved concyclicity with angles; here the same conclusion comes from a product of lengths, and concurrence comes from the radical centre. Insist on directed lengths from the start: they remove the cases of the figure in the same way that directed angles did. @sec:rax-directed-lengths and @sec:rax-power fit one meeting each, @sec:rax-axis and @sec:rax-centre one meeting together, @sec:rax-coaxal one meeting, and @sec:rax-olympiad two. A good activity is to let the students draw three circles with a compass and look for the radical centre before they read @sec:rax-centre. Coxeter and Greitzer [@coxeter1967] treat the power of a point, the radical axis and coaxal circles in their Chapter 2, also with directed segments, and a comparison is instructive.
:::
