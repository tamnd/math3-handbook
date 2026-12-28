---
title: "What the school course gives you, and directed angles"
---

Two circles meet at the points $A$ and $B$. A line through $A$ meets the first circle again at $C$ and the second circle again at $D$. A line through $B$ meets the first circle again at $E$ and the second circle again at $F$. Let $C \ne E$ and $D \ne F$. Then the lines $CE$ and $DF$ are parallel. @fig:dan-opening shows two pictures of this fact.

::: figure fig:dan-opening {fig=g24-dan-opening width=0.85}
One problem, two pictures. In (a) the point $A$ is between $C$ and $D$; in (b) it is not. In both pictures $CE$ and $DF$ are parallel.
:::

For picture (a) the school proof is short. The points $A$, $C$, $E$, $B$ lie in this order on the first circle, so the opposite angles of the quadrilateral $ACEB$ add up to $180^\circ$, and $\angle ACE = 180^\circ - \angle ABE$. The point $B$ is between $E$ and $F$, so $180^\circ - \angle ABE = \angle ABF$. The quadrilateral $ABFD$ is cyclic, so $\angle ABF = 180^\circ - \angle ADF$. Together, $\angle ACE + \angle CDF = 180^\circ$, and the lines are parallel by the test with co-interior angles.

Now try the same proof on picture (b). The points lie on the first circle in the order $A$, $C$, $B$, $E$, so $ACEB$ is not a convex quadrilateral, and the same is true for $ABFD$. Both circle steps now give equal angles where picture (a) gave supplementary ones, and the last step needs alternate angles instead of co-interior ones. With more points the number of pictures grows fast, and a proof must treat each of them. Is there one proof for all pictures?

There is. @sec:dan-lines measures the angle between two lines in a new way, as a turn modulo $180^\circ$. @sec:dan-circle proves the circle theorem in this language, once and with all cases. @sec:dan-one-proof then proves the opening fact in three lines, for every picture. Before that, @sec:dan-toolbox collects what the school course gives you, because every chapter of this volume uses it.

## Goals

After this chapter you can:

1. find a fact of school geometry in its home volume, quote it exactly, and tell where the foot of an altitude lies;
2. compute with directed angles of lines: the addition law, perpendicular and parallel lines, the sum in a triangle;
3. change between $\measuredangle ABC$ and the ordinary angle $\angle ABC$ when you know the orientation of $A$, $B$, $C$;
4. prove that four points lie on a circle, and use the tangent and the angle at the centre, with directed angles and in every position of the points;
5. prove Reim's theorem and solve olympiad problems with it;
6. go from an exact figure to a written solution that says what happens when points coincide.

## What you need

You need the school course. S12 gives triangles, and S16 gives the axioms of the plane (@def:prf-axiom-plane, @def:prf-axiom-protractor) and the circle theorems (@thm:cir-inscribed). You also need the angle of inclination from S19 (@def:uci-inclination), slopes from S14 and the dot product from S23 (@thm:dot-cosine). @sec:dan-toolbox lists these facts with their labels.

::: note {for=teachers}
R. A. Johnson brought the idea into elementary geometry in 1917 [@johnson1917], because he wanted proofs that do not depend on the figure. Chapter 2 uses it on every page. Plan two meetings for @sec:dan-lines and @sec:dan-circle, and begin with the opening problem in both pictures with ordinary angles. Insist on two habits: never divide an equation of directed angles by 2 (@pit:dan-halving), and say in each solution which points may coincide.
:::
