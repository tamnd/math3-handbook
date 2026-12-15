---
title: Parallel lines and the angle sum, now with proof
---

In the 1820s Carl Friedrich Gauss led the survey of the kingdom of Hanover. One of the triangles of the survey joined three mountain tops: the Brocken, the Hohenhagen and the Inselsberg (@fig:pll-opening). Its sides are between 60 km and 110 km long. Gauss measured its three angles with great care. After allowing for the curve of the Earth, their sum was $180^\circ$, within the error of his instruments [@scholz2004]. A famous story says that he did this to test whether the angle sum of a real triangle is exactly $180^\circ$.

::: figure fig:pll-opening {fig=s16-pll-opening width=0.49}
The triangle of the three mountain tops of the survey of Hanover. The arcs mark its three angles.
:::

Why would a mathematician test a fact that every school book proves? Look at the proof in S12, Chapter 2. It draws a line through one vertex parallel to the opposite side, and it uses the fact that parallel lines make equal alternate angles with a third line. S12 took that fact from pictures. In this chapter we ask which of our axioms it needs. The answer is surprising: Axioms 1 to 5 of Chapters 1 and 2 cannot prove it. We need one more axiom, the axiom of parallel lines. With it, the angle sum of every triangle is exactly $180^\circ$, and Gauss's measurement is a test of the axiom, not of the proof.

The chapter has two halves. Sections 1 and 2 prove what Axioms 1 to 5 give by themselves. An exterior angle of a triangle is larger than each angle of the triangle at the other two vertices, and equal alternate angles make parallel lines. Section 3 adds the new axiom, Axiom 6. Sections 4 to 6 prove the angle sum, the angle sum of a polygon and the last test for congruent triangles, AAS.

## Goals

After this chapter you can:

1. prove the exterior angle inequality and use it to show that a triangle has at most one angle that is not acute;
2. prove that two lines are parallel from equal alternate angles, equal corresponding angles or co-interior angles with the sum $180^\circ$;
3. state Axiom 6 and use it to prove that parallel lines make equal alternate angles;
4. prove that the angles of a triangle add up to $180^\circ$, and that an exterior angle is the sum of the two remote interior angles;
5. find the angle sum of a convex polygon and the size of each angle of a regular polygon;
6. prove that two triangles are congruent by AAS, and explain why SSA is not a test;
7. tell which theorems of the chapter need Axiom 6 and which do not.

## What you need

From this book you need the axioms of Chapter 1 (@def:prf-axiom-incidence, @def:prf-axiom-ruler, @def:prf-axiom-plane and @def:prf-axiom-protractor), the theorem on vertically opposite angles (@thm:prf-vertical-angles), the axiom SAS (@def:cgr-axiom-sas) and the test ASA (@thm:cgr-asa) of Chapter 2. From S12, Chapters 1 and 2, you need the names of the angles at two lines and a transversal, and the angle sum as a fact. This chapter proves that fact.

::: note {for=teachers}
The chapter separates the theorems that need the parallel axiom from those that do not. The exterior angle inequality (@thm:pll-exterior-inequality) and the test for parallel lines (@thm:pll-alternate-parallel) hold with Axioms 1 to 5. Their converse, @thm:pll-parallel-alternate, needs Axiom 6. Students who learnt in S12 that "parallel lines make equal angles" often use the two directions as one fact, and @pit:pll-converse-direction addresses this. The second common error is circular reasoning: a proof of the angle sum that uses the exterior angle theorem, which itself came from the angle sum (@pit:pll-circular and @exr:pll-find-error). Sections 1 and 3 need the most time. Section 6 is short; AAS appears here because its proof uses the angle sum. The four-star exercises go into neutral geometry, the geometry of Axioms 1 to 5, and suit a club.
:::
