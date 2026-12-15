---
title: The Pythagorean theorem
---

A park has the shape of a rectangle, 40 m long and 30 m wide. A path goes along two of its sides, from the gate $A$ to the gate $C$, as in @fig:pyth-opening. The way along the path is $40 + 30 = 70$ m. Many people walk straight across the grass instead. How long is the way across? Is it 50 m, 60 m, or some other length?

::: figure fig:pyth-opening {fig=s12-pyth-opening width=0.55}
A park of 40 m by 30 m. The path goes along the bottom and up the right side, 70 m in all. The dashed way across the grass from $A$ to $C$ has an unknown length.
:::

You could draw the park to scale and measure the diagonal. A drawing gives about 50 m, but a drawing cannot tell whether the length is exactly 50 m. In this chapter you prove a rule that gives the exact length from the two sides. The rule is the Pythagorean theorem, one of the oldest theorems of geometry. It joins the squares of Chapter 7 to the right triangles of S7.

::: note {for=teachers}
The chapter proves the Pythagorean theorem with four copies of a right triangle in a square, a proof that learners can cut out of paper. It then checks that the inner shape is a square, with the angle sum of a triangle; many books skip this step. The converse is proved with SSS, and the test for acute and obtuse angles with two uses of the theorem. Two errors are common: learners use the rule in a triangle with no right angle, and they write $\sqrt{a^2 + b^2}$ as $a + b$. Each has a pitfall box. Kodaira [@kodaira1992b] puts the theorem in grade 9 of the Japanese course.
:::

## Goals

After this chapter you can:

- name the legs and the hypotenuse of a right triangle, also when the triangle is turned;
- find the area of a tilted square on squared paper;
- state and prove the Pythagorean theorem, and explain each step of the proof;
- find the third side of a right triangle from the other two sides, and give the answer exactly with a root;
- decide from its three sides whether a triangle has a right angle, an obtuse angle or only acute angles;
- make Pythagorean triples, and draw $\sqrt{n}$ as a length for each whole number $n$.

## Before you start

You need [[right-triangle|right triangles]] and the [[area]] of a rectangle and a triangle from S7. A right triangle with the legs $a$ and $b$ is half of a rectangle of $a$ by $b$, so its area is $\frac{1}{2}ab$. You need [[square-number|square numbers]] and the [[square-root]] from Chapter 7 (@sec:sqr-roots). By @thm:sqr-one-root, two lengths with the same square are equal. Chapter 8 showed that some roots, such as $\sqrt{2}$, are not fractions (@thm:irr-root-two). From Chapter 2 you need the [[angle-sum-of-triangle|angle sum of a triangle]], $180^\circ$ (@thm:asum-triangle-sum). From Chapter 5 you need the SSS test (@thm:cng-sss): two triangles with the same three sides are congruent.
