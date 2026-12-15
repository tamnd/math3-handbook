---
title: "What can ruler and compass do? Constructions"
---

In S12 you bisected an angle with a ruler and a pair of compasses. Draw an arc about the vertex $A$ that cuts the arms at $B$ and $C$. Draw two arcs of the same radius about $B$ and $C$, and let them cross at $D$. The ray $AD$ cuts the angle into two equal halves (@fig:cns-opening (a)). Three arcs and one line are enough for each angle.

::: figure fig:cns-opening {fig=s16-cns-opening width=0.8}
(a) Three arcs find the bisector $AD$ of the angle $\angle BAC$. (b) The two rays that cut an angle of $60^\circ$ into three angles of $20^\circ$. No construction with ruler and compasses finds them.
:::

Now try to cut an angle into three equal parts with the same tools. For some angles this is easy: an angle of $90^\circ$ has the parts $30^\circ$, and an equilateral triangle gives $60^\circ$, which you can bisect. But for an angle of $60^\circ$ no one finds a way (@fig:cns-opening (b)). Greek geometers tried this problem, and two others like it, about 2400 years ago. In 1837 a young French mathematician, Pierre Wantzel, proved that there is no way [@oconnor1997w]. A construction that trisects every angle with ruler and compasses does not exist.

How can anyone prove that something cannot be done? First we must say exactly what the tools may do. Then we must find a property that all constructions share and that a trisection of $60^\circ$ does not have. This chapter does the first part fully. It proves that the usual constructions work, from the axioms, and it finds which lengths ruler and compasses can make. The second part needs algebra of a later volume, so the chapter states the result and explains where it comes from.

## Goals

After this chapter you can:

1. state the circle axiom, and decide from the radii and the distance of the centres whether two circles meet;
2. carry out the basic constructions (copy a segment and an angle, bisect a segment and an angle, draw perpendiculars and parallels) and prove that each one works;
3. construct a triangle from three sides, from two sides and the angle between them, and from a side and two angles, and count the triangles that two sides and another angle give;
4. construct the two tangents from a point outside a circle, and prove that there are exactly two;
5. divide a segment into equal parts, and construct $a + b$, $a - b$, $ab$, $a / b$ and $\sqrt{a}$ from given lengths $a$, $b$ and a unit;
6. state the three problems of antiquity and say which results show that ruler and compasses cannot solve them.

## What you need

From Chapter 1 you need the axioms of the ruler, of the two sides of a line and of the protractor. From Chapters 2 to 5 you need SAS and SSS (@def:cgr-axiom-sas, @thm:cgr-sss), the isosceles triangle (@thm:cgr-base-angles, @cor:cgr-isosceles-half), the tests for parallel lines (@thm:pll-alternate-parallel), the triangle inequality (@thm:iso-triangle-inequality) and the perpendicular bisector (@thm:iso-perp-bisector). @sec:cns-lengths uses equal intercepts (@thm:pgm-equal-intercepts), the intercept theorem (@thm:smr-intercept) and the height to the hypotenuse (@thm:pyt-altitude). From Chapter 8 you need the line and the circle (@prop:cir-line-distance), the tangent (@thm:cir-tangent-radius) and the angle in a semicircle (@cor:cir-semicircle). From S12, Chapter 3, you need the constructions themselves, as drawings.

::: note {for=teachers}
S12 taught the constructions as drawings with short reasons. This chapter proves them, and for this it needs one more axiom: two circles meet when their radii and the distance of their centres satisfy the triangle inequality. Euclid uses this fact in his first proposition without stating it, and @pit:cns-euclid-gap tells the story. The chapter then turns to lengths: with a unit, ruler and compasses can add, subtract, multiply, divide and take square roots, and nothing else. The impossibility of the three classical problems is stated honestly as a theorem whose proof comes later (A5, Chapter 3). A class should hear that "impossible" here is a proved fact and not the absence of a clever idea. Sections 1 and 2 fit two lessons, Section 3 one, Section 4 two and Section 5 one. The drawings are part of the work: each construction in the chapter should be done once on paper.
:::
