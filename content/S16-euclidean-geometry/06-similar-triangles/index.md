---
title: Similar triangles and the intercept theorem
---

An old story says that Thales of Miletus measured the height of the Great Pyramid without climbing it. He put a stick upright in the sand and waited. When the shadow of the stick was as long as the stick, he measured the shadow of the pyramid. At that moment the shadow, counted from the centre of the base, was as long as the pyramid was high (@fig:smr-opening). The old reports do not say how he reached the centre. A later version of the story uses any time of day: the height of the pyramid is to its shadow as the height of the stick is to its shadow.

::: figure fig:smr-opening {fig=s16-smr-opening width=0.83}
The rays of the sun are parallel. The pyramid of height $H$ throws the shadow $L$, measured from the centre of its base, and the stick of height $h$ throws the shadow $\ell$ at the same time. Then $H : L = h : \ell$.
:::

Why does this work? The two dashed rays are parallel, and the pyramid and the stick both stand at right angles to the ground. So the two right triangles have the same angles, and the story claims that their sides are then in the same ratio. In S12, Chapter 6, you met similar figures as enlargements and you used this fact. In this chapter we prove it.

Everything rests on the intercept theorem: a line parallel to one side of a triangle cuts the other two sides in the same ratio. The theorem on equal intercepts of Chapter 5 gives it when the ratio is a fraction. Section 1 proves it for every ratio with the areas of triangles. Sections 2 to 4 prove the converse, define similar triangles and prove the three tests AA, SAS and SSS. Section 5 measures heights and distances and proves the angle bisector theorem. Section 6 shows that areas change by the square of the ratio.

From this chapter on, most proofs are in sentences. Each sentence still has its reason inside it, and you can turn it into a two-column proof if you want.

## Goals

After this chapter you can:

1. state and prove the intercept theorem and its converse, and use them to find lengths;
2. divide a segment in a given ratio with a ruler and compasses;
3. say what it means for two triangles to be similar, and name the matching of vertices and the similarity ratio;
4. prove that two triangles are similar by AA, SAS or SSS, and explain why SSA and the test of equal angles for other polygons fail;
5. find heights and distances with similar triangles, and prove the angle bisector theorem;
6. prove that the areas of similar triangles are in the ratio $k^2$.

## What you need

From this book you need the ruler axiom (@def:prf-axiom-ruler). You need the tests SAS, ASA and SSS for congruent triangles (@def:cgr-axiom-sas, @thm:cgr-asa and @thm:cgr-sss), the angles at parallel lines (@thm:pll-parallel-alternate) and the facts from the angle sum (@cor:pll-angle-facts). From Chapter 4 you need that equal angles give equal sides (@thm:iso-converse), and from Chapter 5 the properties of a parallelogram (@thm:pgm-properties) and the theorem on equal intercepts (@thm:pgm-equal-intercepts). From S7, Chapter 7, you need the area of a triangle, half the base times the height. From S9 you need ratios and proportions.

::: note {for=teachers}
The chapter rests on one theorem, the intercept theorem (@thm:smr-intercept). We prove it as Euclid did, with the areas of triangles and the formula of S7, Chapter 7. Chapter 10 proves that formula from the area axioms, so the order is safe. @rem:smr-not-fractions explains why we do not stop at the proof by equal intercepts of Chapter 5: it covers only ratios that are fractions. The three tests for similar triangles all use one method, a copy of the smaller triangle placed inside the larger one at a common vertex. Students who follow it once in @thm:smr-aa can often write the proofs of @thm:smr-sas and @thm:smr-sss themselves. The most common errors are a wrong matching of the vertices (@pit:smr-matching) and the ratio $AD : DB$ in place of $AD : AB$ for the third side (@pit:smr-wrong-ratio). Section 5 suits an outdoor lesson with a metre stick and a tape measure.
:::
