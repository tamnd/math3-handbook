---
title: Ceva and Menelaus
---

Draw a triangle $ABC$ and one line through each vertex. Most often the three lines make a small triangle in the middle. But the medians meet at one point, and so do the bisectors of the angles and the altitudes. So do the lines from the vertices to the points where the incircle touches the sides (@fig:cev-opening). S16 proves the first three facts with three different ideas. Is there one test that decides when three lines through the vertices meet?

::: figure fig:cev-opening {fig=g24-cev-opening width=0.8}
Four triples of lines through the vertices that meet at one point. (a) The medians. (b) The bisectors of the angles. (c) The altitudes. (d) The lines from the vertices to the touch points $X$, $Y$, $Z$ of the incircle.
:::

The test is one number. A line from $A$ that is not parallel to $BC$ meets the line $BC$ at a point $D$, and the signed ratio $\overline{BD}/\overline{DC}$ of Chapter 3 fixes $D$. Ceva's theorem says that the three lines meet at one point, or are parallel, exactly when the product of the three ratios is $1$. Menelaus's theorem says that three points of the side lines are collinear exactly when the product is $-1$.

## Goals

After this chapter you can:

1. compute signed areas, and read the ratio of a cevian from them;
2. test three cevians with Ceva's theorem, also when they are parallel;
3. test three points of the side lines with Menelaus's theorem;
4. tell from the signs of the ratios how many points lie inside the sides;
5. prove again that the medians, the bisectors and the altitudes meet, and find the Gergonne point;
6. prove the Newton line and the theorem of Desargues with Menelaus's theorem;
7. solve an olympiad problem on points of lines with the two theorems.

## What you need

From Chapter 3 you need the directed length (@def:rax-directed-length), its rules (@lem:rax-directed-rules) and the signed ratio (@prop:rax-signed-ratio). From Chapter 1 you need the orientation of three points (@def:dan-orientation, @lem:dan-orientation) and the toolbox of coordinates, with the area formula (@prop:cop-triangle-area). You also need the direction of a line (@lem:dan-direction), the foot of an altitude (@lem:dan-foot) and the laws of directed angles (@prop:dan-laws). @sec:cev-lines uses the complete quadrilateral of Chapter 2 (@def:cyq-complete-quadrilateral). From S16 you need the centres of a triangle (@thm:ctr-centroid, @thm:ctr-incentre, @thm:ctr-orthocentre), the angle bisector theorem (@thm:smr-angle-bisector), the two tangents from a point (@thm:cir-equal-tangents) and similar triangles (@thm:smr-aa). From S23 you need the dot product with the cosine (@thm:dot-cosine).

::: note {for=teachers}
The chapter has one method: replace "the lines meet" or "the points are collinear" by a product of ratios. The proofs are short, and the work lies in the positions and the parallel cases. Ask the students for the sign of each ratio before they compute it. @sec:cev-ratios and @sec:cev-ceva fit one meeting, @sec:cev-menelaus and @sec:cev-uses one meeting, and @sec:cev-lines and @sec:cev-olympiad one meeting each.
:::
