---
title: The rules and the circle axiom
---

## What the tools may do

S12, Chapter 3, defined a construction with ruler and compasses. We repeat the rules here, because in this chapter they are exact. At the start some points are given. Then each step does one of these things:

1. draw the line through two points that we already have (the ruler has no marks, so it only draws lines);
2. draw the circle with a centre that we already have and a radius equal to the distance between two points that we already have;
3. mark a point where two of the lines and circles drawn so far meet.

Only the points of step 3 are new points that we may use later. We may also choose a point "at random" on a line or circle, or in the plane, when the result does not depend on the choice. A construction ends after a finite number of steps. To construct a figure is to give such steps, and then to prove that the result has the required property.

The second rule lets the compasses carry a length from one place to another. Euclid's third postulate only draws a circle with a given centre through a given point. Readers often say that his compasses "collapse" when they leave the paper [@joyce1996i2]. His second proposition shows that such collapsing compasses can still carry a length, so the two sets of rules construct the same points. We use the modern rule.

Step 3 hides a question: when do two circles meet? For a line and a circle, Chapter 8 gave the answer with the theorem of Pythagoras. A line at distance $d$ from the centre of a circle of radius $r$ meets it at two points when $d < r$ (@prop:cir-line-distance). In particular a line through a point inside a circle meets the circle at two points. For two circles we take the answer as an axiom.

## The circle axiom

::: definition def:cns-axiom-circles (Axiom 8: two circles)
Let two circles have the centres $A$ and $B$ and the radii $r$ and $s$, and let $d = AB$. If
$$ |r - s| < d < r + s , $$
then the two circles have a common point on each side of the line $AB$.
:::

The condition says that the three numbers $d$, $r$ and $s$ satisfy the triangle inequality: each is less than the sum of the other two. Indeed, $|r - s| < d$ means that $r < s + d$ and $s < r + d$. @fig:cns-two-circles shows the axiom and the two ways in which it can fail.

::: figure fig:cns-two-circles {fig=s16-cns-two-circles width=0.95}
Two circles with the centres $A$ and $B$, the radii $r$ and $s$, and $d = AB$. (a) The circles are too far apart: $d > r + s$. (b) Here $|r - s| < d < r + s$, and the axiom gives the common points $P$ and $Q$, one on each side of $AB$. (c) One circle lies inside the other: $d < |r - s|$.
:::

::: proposition prop:cns-two-circles (When two circles meet)
Let two circles have the centres $A \ne B$, the radii $r$ and $s$, and let $d = AB$.

(a) If $|r - s| < d < r + s$, the circles have exactly two common points, one on each side of the line $AB$.

(b) If $d > r + s$ or $d < |r - s|$, the circles have no common point.
:::

::: proof
(a) By the axiom there is at least one common point on each side of $AB$. Suppose that $P$ and $Q$ are common points on the same side. The triangles $ABP$ and $ABQ$ have $AP = AQ = r$, $BP = BQ = s$ and the common side $AB$, so by SSS (@thm:cgr-sss), $\angle BAP = \angle BAQ$. The rays $AP$ and $AQ$ lie on the same side of the line $AB$, so by the protractor axiom they are the same ray. On this ray there is only one point at distance $r$ from $A$, by the ruler axiom. So $P = Q$. A common point $X$ on the line $AB$ is not possible either. Put the ruler on this line with $A$ at 0 and $B$ at $d$. Then $X$ has a number $x$ with $|x| = r$ and $|x - d| = s$, and so $d = r + s$ or $d = |r - s|$.

(b) Let $X$ be a common point, so that $XA = r$ and $XB = s$. If $X$ is not on the line $AB$, the triangle inequality and @cor:iso-difference in the triangle $ABX$ give $|r - s| < d < r + s$. If $X$ is on the line $AB$, the ruler gives $d = r + s$ or $d = |r - s|$, as in (a). In both cases $|r - s| \le d \le r + s$, against the assumption of (b). So there is no common point.
:::

In the cases $d = r + s$ and $d = |r - s|$, which the proposition leaves out, the circles touch at one point of the line $AB$ (@exr:cns-touching).

::: remark rem:cns-axiom-provable (Why an axiom?)
Euclid used the meeting of circles without a word. Hilbert's axioms of 1899 [@hilbert1902] do not give it without a further axiom of continuity [@greenberg2010]. Our system is stronger, because the ruler axiom brings in all the real numbers. In fact, with the ruler axiom, perpendiculars and the theorem of Pythagoras, Axiom 8 can be proved, in the way that @prop:cir-line-distance was proved for a line: @exr:cns-prove-axiom shows how. We still list it as an axiom, so that this chapter starts from the same rules as Euclid's constructions, and the proofs of the constructions do not depend on that long computation.
:::

## Euclid's first proposition

The first proposition of Euclid's *Elements* constructs an equilateral triangle on a given segment, as in @fig:cns-triangles (a).

::: proposition prop:cns-equilateral (An equilateral triangle on a segment)
Let $AB$ be a segment. Draw the circle with centre $A$ through $B$ and the circle with centre $B$ through $A$, and let $C$ be a common point of the two circles. Then $ABC$ is an equilateral triangle.
:::

::: figure fig:cns-triangles {fig=s16-cns-triangles width=0.85}
(a) Euclid's first construction: the two circles of radius $AB$ meet at $C$. (b) A triangle from three lengths. The circle with centre $B$ and radius $c$ meets the circle with centre $C$ and radius $b$ at $A$, and at a second point $A'$ on the other side of $BC$.
:::

::: proof
Let $d = AB$. Both circles have the radius $d$, and $|d - d| = 0 < d < 2d$. So by Axiom 8 they have a common point $C$, on either side of $AB$, and $C$ is not on the line $AB$ (@fig:cns-triangles (a)). As $C$ is on the first circle, $AC = AB$. As it is on the second, $BC = BA$. So $AB = BC = CA$.
:::

::: pitfall pit:cns-euclid-gap (Euclid's first gap)
Euclid's proof is the one above without the second sentence. He takes the point $C$ from the figure. A figure cannot prove that two circles meet. Here is a "plane" in which they do not: take only the points $(x, y)$ whose coordinates are both fractions, with the usual distance. The circles with radius 1 about $(0, 0)$ and $(1, 0)$ would meet at $(\frac12, \frac{\sqrt3}{2})$, but this point is not in the plane, because $\frac{\sqrt3}{2}$ is not a fraction. Many facts about lines still hold in this plane of fractions. So a proof that two circles meet must use something more, and for us this is Axiom 8. Do not read a point of intersection from the figure: say which axiom or theorem gives it.
:::

The same idea constructs a triangle from three given lengths. Chapter 4 proved that the sides of a triangle satisfy the triangle inequality, and it promised that the converse needs the circle axiom. Here it is.

::: proposition prop:cns-sss-exists (A triangle from three sides)
Let $a$, $b$ and $c$ be positive numbers, each less than the sum of the other two. Let $BC$ be a segment of length $a$. Draw the circle with centre $B$ and radius $c$, and the circle with centre $C$ and radius $b$. They meet at a point $A$, and $ABC$ is a triangle with $BC = a$, $CA = b$ and $AB = c$. Every triangle with these sides is congruent to $ABC$.
:::

::: proof
The condition $b < a + c$ and $c < a + b$ gives $|b - c| < a$, and $a < b + c$ is given. So with $d = BC = a$ and the radii $c$ and $b$, Axiom 8 gives a common point $A$ that is not on the line $BC$ (@fig:cns-triangles (b)). Then $AB = c$ and $AC = b$, and $A$, $B$, $C$ are not collinear, so $ABC$ is a triangle with the required sides. Each other triangle with the sides $a$, $b$ and $c$ is congruent to it by SSS.
:::

If one of the three numbers is at least the sum of the other two, no triangle has these sides, by the triangle inequality. So the test of Chapter 4 is now complete: three lengths make a triangle exactly when the longest is less than the sum of the other two. The construction gives two points, $A$ and $A'$, one on each side of $BC$. The triangles $ABC$ and $A'BC$ are congruent, so the two points give "the same" triangle in two positions.

::: check chk:cns-rules
1. Two circles have the radii 7 and 4. How many common points do they have when the distance of their centres is 2, 12, 5?
2. In @prop:cns-two-circles, why can two different common points not lie on the same side of $AB$?
3. Do the lengths 3, 4 and 8 make a triangle? Do 5, 5 and 9?
:::
