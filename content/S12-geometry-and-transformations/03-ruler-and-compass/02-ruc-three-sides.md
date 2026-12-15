---
title: A triangle from three sides
---

The gardeners of the opening built a triangle from three lengths. On paper you do the same with compasses in place of ropes, and you find out which three lengths make no triangle at all.

## Three sides, three steps

Suppose you want a triangle with sides of 6 cm, 5 cm and 4 cm. @fig:ruc-sss-steps shows the steps.

::: figure fig:ruc-sss-steps {fig=s12-ruc-sss-steps width=0.95}
(a) Draw the side AB of 6 cm. (b) Draw an arc about A with the radius 5 cm. (c) Draw an arc about B with the radius 4 cm. The arcs cross at C. Join C to A and to B.
:::

::: example ex:ruc-sss (A triangle with sides 6 cm, 5 cm and 4 cm)
Step 1. Draw a line, mark a point $A$ on it, and copy the length 6 cm from $A$ along the line. Call the end $B$.

Step 2. Open the compasses to 5 cm. Put the point on $A$ and draw an arc above the line.

Step 3. Open the compasses to 4 cm. Put the point on $B$ and draw an arc that cuts the first arc. Call the crossing $C$.

Step 4. Draw the segments $AC$ and $BC$.

Why it works: $C$ is on the circle with the centre $A$ and the radius 5 cm, so $AC = 5$ cm. It is also on the circle with the centre $B$ and the radius 4 cm, so $BC = 4$ cm. And $AB = 6$ cm from Step 1.
:::

Measure the angles of your triangle with a protractor. You should find about $83^\circ$, $56^\circ$ and $41^\circ$, and the three add up to $180^\circ$, as Chapter 2 proves for every triangle.

The two circles cross twice: once above the line $AB$ and once below it. @fig:ruc-two-triangles shows both crossings, $C$ and $C'$.

::: figure fig:ruc-two-triangles {fig=s12-ruc-two-triangles width=0.55}
The arcs cross at C above AB and at C' below AB. The triangles ABC and ABC' have the same three sides. If you fold the paper along AB, one lies on the other.
:::

If you fold the paper along the line $AB$, the point $C'$ falls on $C$, and the two triangles cover each other. So the second crossing gives the same triangle in a new place. Chapter 4 calls such a fold a flip, and Chapter 5 proves that two triangles with the same three sides always have the same angles too. So three lengths fix the shape and size of a triangle.

## Euclid's first construction

The Greek mathematician Euclid wrote the *Elements* about 2300 years ago. Its first construction builds a triangle with three equal sides on a given segment [@joyce1996c]. @fig:ruc-equilateral shows it.

::: figure fig:ruc-equilateral {fig=s12-ruc-equilateral width=0.6}
The circle about A through B and the circle about B through A cross at C. The three sides AB, BC and CA have the same length, the radius of both circles.
:::

::: proposition prop:ruc-equilateral (An equilateral triangle on a segment)
Let $AB$ be a segment. Draw the circle with the centre $A$ through $B$ and the circle with the centre $B$ through $A$, and let $C$ be a point where they cross. Then the triangle $ABC$ is equilateral.
:::

::: proof
The point $C$ is on the circle with the centre $A$ and the radius $AB$. So $AC = AB$. The point $C$ is also on the circle with the centre $B$ and the radius $BA$. So $BC = BA$. Thus $AC$, $BC$ and $AB$ all have the length $AB$, and the triangle $ABC$ is equilateral.
:::

The proof uses only the meaning of a circle, two times. With @prop:ruc-equilateral you get an angle of $60^\circ$ with no protractor, because each angle of an equilateral triangle is $60^\circ$. Chapter 2 proves this, and @sec:ruc-perpendiculars uses it.

## When there is no triangle

Now try the lengths 2 cm, 3 cm and 6 cm. Draw $AB = 6$ cm, an arc about $A$ with the radius 2 cm, and an arc about $B$ with the radius 3 cm. The arcs never meet, as in @fig:ruc-no-triangle (a). The two short sides together are 5 cm, and they cannot reach across 6 cm.

::: figure fig:ruc-no-triangle {fig=s12-ruc-no-triangle width=0.9}
(a) With AB = 6 cm and radii of 2 cm and 3 cm, the circles do not meet. (b) With AB = 7 cm and radii of 3 cm and 4 cm, the circles touch at one point T of the segment AB.
:::

Next try 3 cm, 4 cm and 7 cm. The circles about $A$ and $B$ touch at one point $T$, and $T$ lies on the segment $AB$, as in @fig:ruc-no-triangle (b). The three points $A$, $T$ and $B$ are on one line. That is a segment of 7 cm with a point in it, not a triangle.

These two tests suggest a rule: a straight way is shorter than a detour. We take the next fact as a basic fact of geometry, with no proof, as many school books do.

::: proposition prop:ruc-shortest-path (The shortest path, a basic fact)
Of all the paths from a point $A$ to a point $B$, the segment $AB$ is the shortest. Every other path, such as a path through a point that is not on the segment $AB$, is longer.
:::

::: theorem thm:ruc-triangle-inequality (The triangle inequality)
In every triangle $ABC$,
$$AB < AC + CB, \qquad AC < AB + BC, \qquad BC < BA + AC.$$
Each side is shorter than the sum of the other two sides.
:::

::: proof
We prove $AB < AC + CB$. The other two parts follow in the same way, with the letters in another order. Go from $A$ to $C$ along a straight line, and then from $C$ to $B$. This is a path from $A$ to $B$ of length $AC + CB$. The point $C$ is a corner of the triangle, so it is not on the segment $AB$. By @prop:ruc-shortest-path, the path through $C$ is longer than $AB$. So $AB < AC + CB$.
:::

The statement of @thm:ruc-triangle-inequality is the **triangle inequality**.

When you test three lengths, you need not check all three parts. It is enough to check the longest length.

::: proposition prop:ruc-longest-test (Test the longest side)
Let $a$, $b$ and $c$ be three lengths, and let $c$ be the longest of them. If $c < a + b$, then also $a < b + c$ and $b < a + c$.
:::

::: proof
Because $c$ is the longest length, $a \le c$, and $c < b + c$ because $b$ is more than $0$. So $a < b + c$. In the same way, $b \le c < a + c$.
:::

Euclid also built a triangle from three lengths, in his Book I, Proposition 22, and he asked for the same condition [@joyce1996c]. For the construction, the two circles must cross. Euclid took this from the picture and did not say so. We take it as a second basic fact.

::: proposition prop:ruc-circles-cross (When two circles cross, a basic fact)
Let two circles have the radii $r$ and $s$, and let $d$ be the distance between their centres. If $d < r + s$, and $d$ is more than the difference of $r$ and $s$, then the circles cross in two points, one on each side of the line through the centres.
:::

With this fact, the test of the longest side tells us exactly when a triangle exists.

::: proposition prop:ruc-sss-exists (Three lengths that make a triangle)
Let $a$, $b$ and $c$ be lengths, and let $c$ be the longest. There is a triangle with these three sides if $c < a + b$, and there is no such triangle if $c \ge a + b$.
:::

If $c \ge a + b$, a triangle with these sides would break @thm:ruc-triangle-inequality, so there is none. If $c < a + b$, draw $AB = c$ and the circles about $A$ and $B$ with the radii $b$ and $a$. The distance $c$ between the centres is less than $a + b$. It is also more than the difference of $a$ and $b$, because $c$ is the longest length. So the circles cross by @prop:ruc-circles-cross, and the construction of @ex:ruc-sss works.

::: example ex:ruc-test-lengths (Which lengths make a triangle?)
Test the lengths 4 cm, 7 cm and 10 cm. The longest is 10 cm, and $4 + 7 = 11$. Since $10 < 11$, there is a triangle.

Test 4 cm, 6 cm and 10 cm. The longest is 10 cm, and $4 + 6 = 10$. Since 10 is not less than 10, there is no triangle. The circles touch on the segment, as in @fig:ruc-no-triangle (b).
:::

::: pitfall pit:ruc-any-three (Not every three lengths make a triangle)
A learner says that every three sticks make a triangle if you push them together hard enough. The sticks of 5 cm, 2 cm and 1 cm show the error. The two short sticks together reach only 3 cm, and the gap of 2 cm stays open. So the gardeners of the opening cannot make a bed with sides of 5 m, 2 m and 1 m.
:::

::: check chk:ruc-three-sides
1. Which of these make a triangle: 3, 5 and 7 cm; 2, 4 and 6 cm; 1, 1 and 1 cm?
2. A triangle has two sides of 5 cm and 8 cm. Can the third side be 2 cm? Can it be 12 cm?
3. In @prop:ruc-equilateral, why is $AC = AB$?
:::
