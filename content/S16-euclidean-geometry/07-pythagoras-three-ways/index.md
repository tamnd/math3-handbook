---
title: Pythagoras proved three ways
---

Take a rope and tie 12 knots in it at equal distances, so that it has 12 equal pieces when you close it into a loop. Hold it at three knots so that the sides of the triangle have 3, 4 and 5 pieces, and pull it tight (@fig:pyt-opening). The angle between the sides 3 and 4 is a right angle. Builders use the same trick today with a tape measure. They mark 3 m along one wall and 4 m along the other, and the walls meet at a right angle when the two marks are 5 m apart. Why does this work? And why does it work for 3, 4 and 5, and not for 4, 5 and 6?

::: figure fig:pyt-opening {fig=s16-pyt-opening width=0.6}
A loop of rope with 12 equal pieces, pulled tight at three knots into a triangle with the sides 3, 4 and 5. The angle between the sides 3 and 4 is a right angle.
:::

The answer is the theorem of Pythagoras and its converse. In S12, Chapter 9, you met the theorem: in a right triangle, the square of the hypotenuse is the sum of the squares of the two legs. There you checked it with squares of paper and saw one proof. This chapter proves it from our axioms, in three ways. The first uses similar triangles from Chapter 6. The second is Euclid's proof with squares and areas. The third, by an American congressman who later became president, uses a trapezoid. Then the chapter proves the converse, which explains the rope, and it applies the theorem to distances, to special triangles and to whole-number triangles.

Why prove one theorem three times? Each proof shows a different reason for the fact, and each uses a different part of the theory. A proof by similar triangles shows that the theorem is a fact about ratios. A proof by areas shows that it is a fact about pieces of the plane. And the three proofs lead to different extensions in later chapters.

## Goals

After this chapter you can:

1. prove the theorem of Pythagoras with similar triangles, and use the relations between the sides, the height and the pieces of the hypotenuse of a right triangle;
2. follow Euclid's proof with squares and Garfield's proof with a trapezoid, and say which facts about area each one uses;
3. prove the converse of the theorem, and decide from the three sides if a triangle is acute, right or obtuse;
4. find the distance between two points from their coordinates;
5. find the sides of the triangles with the angles $45^\circ$, $45^\circ$, $90^\circ$ and $30^\circ$, $60^\circ$, $90^\circ$, and make Pythagorean triples with Euclid's formula.

## What you need

From this book you need the congruence tests SAS and SSS (@def:cgr-axiom-sas and @thm:cgr-sss), the angle sum of a triangle (@thm:pll-angle-sum) and its corollaries (@cor:pll-angle-facts). You also need the facts on equilateral triangles (@cor:iso-equilateral), the properties of a parallelogram (@thm:pgm-properties) and the test AA for similar triangles (@thm:smr-aa). From S7, Chapter 7, you need the areas of a rectangle, a triangle and a trapezoid. From S10, Chapter 11, you need points with coordinates, and from S12, Chapters 7 to 9, square roots and the theorem of Pythagoras as a fact.

::: note {for=teachers}
The three proofs rest on different parts of the theory. The proof in @sec:pyt-similar uses the test AA of Chapter 6 and needs no area at all, except inside the proof of the intercept theorem. Euclid's proof in @sec:pyt-euclid and Garfield's proof in @sec:pyt-garfield use the area formulas of S7, Chapter 7. Chapter 10 proves those formulas from the axioms of area, and its proofs do not use this chapter, so the order is safe. Say this in class: students should see that a proof is only as good as the facts it cites. The converse in @sec:pyt-converse is the theorem behind the rope of the opening, and it is a good place to recall @pit:prf-converse-used. Sections 1 and 4 need a lesson each. Sections 2 and 3 fit one lesson, if students build the figure of Euclid's proof with ruler and set square first. Sections 5 and 6 fit one lesson.
:::
