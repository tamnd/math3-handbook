---
title: Complex numbers as coordinates
---

Draw any triangle $ABC$. On each side, draw an equilateral triangle outside $ABC$, and mark its centre. The three centres seem to form an equilateral triangle (@fig:cxg-opening). A proof by angles has to follow the figure through many cases. Is there a short proof that holds for every triangle?

::: figure fig:cxg-opening {fig=g24-cxg-opening width=0.6}
Equilateral triangles on the three sides of a triangle, all outside it. Their centres $P$, $Q$, $R$ seem to form an equilateral triangle, drawn dashed.
:::

There is. Write each point as a complex number. An equilateral triangle is then one linear equation, and a centre is an average. The statement becomes an identity between polynomials of degree one, and @sec:cxg-similar checks it. The same proof gives a second triangle, when each equilateral triangle is drawn on the same side of its line as $ABC$. That triangle is one point when $ABC$ is equilateral.

S23 builds the complex numbers, the conjugate, the modulus, the argument and the roots of unity. This chapter uses them as coordinates for olympiad geometry.

## Goals

After this chapter you can:

1. translate midpoints, parallel and perpendicular lines, collinear points, directed angles and four points on a circle into equations with conjugates;
2. compute on the unit circle the chord, the tangent, the foot of a perpendicular, the meeting points of two chords and of two tangents, and the orthocentre;
3. write the incentre with square roots of the vertices, and choose the square roots right;
4. use the maps $z \mapsto \alpha z + \beta$ for similar and equilateral triangles;
5. decide when complex numbers fit, write such a solution with all its cases, and test a guess with a program.

## What you need

From S23 you need the conjugate, the modulus, the polar form and the roots of unity (@prop:cx-conj-rules, @prop:plane-modulus-rules, @thm:plane-triangle, @def:moivre-exp-i-theta, @prop:moivre-exp-rules, @prop:polar-equal, @prop:polar-quotient, @prop:polar-rotate-about, @thm:uni-nth-roots, @eq:uni-polygon, @prop:uni-equilateral). From S16 you need the tangent and the inscribed angle (@thm:cir-tangent-radius, @thm:cir-inscribed, @cor:cir-semicircle). From Chapter 1 you need directed angles (@def:dan-directed-angle, @prop:dan-laws, @def:dan-orientation, @lem:dan-orientation, @prop:dan-signed, @thm:dan-concyclic). From Chapter 2 you need the midpoint of the arc (@thm:cyq-arc-midpoint). From Chapter 5 you need the orthocentre and the nine-point circle (@prop:tcc-ah-om, @thm:tcc-nine-point). From Chapter 6 you need the quotient for a directed angle (@eq:hmt-arg), spiral similarities (@def:hmt-spiral) and triangles similar with the same sense (@sec:hmt-same-sense). The exercises also use @thm:fta-factor of S23 and @cor:tcc-incentre-excentre of Chapter 5.

::: note {for=teachers}
Let the students derive each formula of @sec:cxg-dictionary and @sec:cxg-unit-circle once before they use it. @sec:cxg-incentre is the hard part. Give the class @ex:cxg-imo2020 and let half of it try complex numbers: the comparison teaches more than either proof. Ask for every denominator and the case where it is 0.
:::
