---
title: Euclid's proof with squares
---

Euclid did not multiply lengths. For him the theorem of Pythagoras was a statement about squares: the square drawn on the hypotenuse is equal in area to the two squares drawn on the legs. It is Proposition 47 of Book I of the *Elements* [@heath1908], and its figure is one of the best known pictures in mathematics. The proof in this section follows Euclid. It uses these facts about area from S7, Chapter 7:

1. congruent triangles have equal areas;
2. if a figure is cut into two pieces, its area is the sum of the areas of the pieces;
3. a rectangle with the sides $x$ and $y$ has the area $xy$;
4. a triangle has the area $\tfrac12 \cdot \text{base} \cdot \text{height}$, where the base is any side, and the height is the distance from the opposite vertex to the line of that side.

Chapter 10 takes some of these facts as the axioms of area and proves the others from them. Its proofs do not use the theorem of Pythagoras, so we may use the facts here.

## The figure

Draw the squares on the three sides of the right triangle $ABC$, each on the side of the line away from the triangle, as in @fig:pyt-euclid. The square on $AB$ is $ABDE$, the square on $AC$ is $ACFG$, and the square on $BC$ is $BCMN$. Let $H$ be the foot of the perpendicular from $C$ to $AB$, and let the line $CH$ meet $ED$ at $L$. By @lem:pyt-foot-between, $H$ lies between $A$ and $B$. The lines $AE$, $HL$ and $BD$ are all perpendicular to $AB$, so they are parallel (@thm:pll-alternate-parallel), and $HL$ cuts the square $ABDE$ into the two rectangles $AHLE$ and $HBDL$.

::: figure fig:pyt-euclid {fig=s16-pyt-euclid width=0.95}
(a) The squares on the three sides. The triangles $GAB$ and $CAE$ are congruent: turn one a quarter turn about $A$ and it covers the other. (b) The square $ACFG$ and the rectangle $AHLE$ have the same area, and so do the square $BCMN$ and the rectangle $HBDL$.
:::

::: theorem thm:pyt-euclid (Euclid I.47)
In the figure above, the square $ACFG$ has the same area as the rectangle $AHLE$, and the square $BCMN$ has the same area as the rectangle $HBDL$. So the square on the hypotenuse has the same area as the two squares on the legs together.
:::

::: proof
We prove the first statement in four steps. The second has the same proof with $B$ in the place of $A$.

*Step 1: the points $B$, $C$ and $F$ are collinear.* The angles $\angle ACB$ and $\angle ACF$ are right angles, and $B$ and $F$ lie on opposite sides of the line $AC$. So the two angles together make a straight angle, and $F$ lies on the ray opposite to $CB$. In the same way $A$, $C$ and $M$ are collinear.

*Step 2: the triangles $GAB$ and $CAE$ are congruent.* We have $GA = CA$ and $AB = AE$, because they are sides of the same squares. The angle $\angle GAB$ is made of the right angle $\angle GAC$ and the angle $\angle CAB$. The angle $\angle CAE$ is made of the angle $\angle CAB$ and the right angle $\angle BAE$. So $\angle GAB = 90^\circ + \angle A = \angle CAE$, and SAS (@def:cgr-axiom-sas) gives $\triangle GAB \cong \triangle CAE$. In particular the two triangles have the same area.

*Step 3: the triangle $GAB$ is half the square $ACFG$.* Take $AG$ as its base. The line $BF$ is perpendicular to $AC$ by Step 1, so it is parallel to $AG$. So the distance from $B$ to the line $AG$ is the distance between the parallel lines $AG$ and $CF$, which is $AC$ (@cor:pgm-parallel-segments). The area of the triangle is $\tfrac12 \cdot AG \cdot AC = \tfrac12 b^2$, half the area of the square.

*Step 4: the triangle $CAE$ is half the rectangle $AHLE$.* Take $AE$ as its base. The point $C$ lies on the line $HL$, which is parallel to $AE$. So the distance from $C$ to the line $AE$ is the distance $AH$ between these parallel lines. The area of the triangle is $\tfrac12 \cdot AE \cdot AH$, half the area of the rectangle $AHLE$.

By Steps 2 to 4, the square $ACFG$ and the rectangle $AHLE$ are both twice the same area, so they are equal. With the second statement, the square $ABDE$, which is made of the two rectangles, has the area of the two squares $ACFG$ and $BCMN$ together.
:::

In numbers, the rectangle $AHLE$ has the sides $AE = c$ and $AH = q$, so the proof shows $b^2 = qc$, and in the same way $a^2 = pc$. These are the two equations of @thm:pyt-altitude. The two proofs reach the same equations by different routes: one with ratios of similar triangles, the other with areas. Adding the equations gives $a^2 + b^2 = (p + q)c = c^2$, which is @eq:pyt-main.

::: example ex:pyt-euclid-numbers (The rectangles in numbers)
Let $a = 6$ and $b = 8$, in centimetres, so $c = 10$. The square on $AC$ has the area $64$, and the rectangle $AHLE$ has the side $AE = 10$, so $AH = 6.4$. In the same way $BH = 36 / 10 = 3.6$. The line $CL$ cuts the square of area 100 into rectangles of 64 and 36.
:::

::: remark rem:pyt-euclid-steps (Why the proof turns a triangle)
Step 2 is the heart of the proof. The square on $AC$ and the rectangle $AHLE$ have different shapes, and no single move of the plane takes one onto the other. The proof passes through two triangles. Each triangle is half of one of the shapes, because it has the same base and the same height as that shape. And the two triangles are congruent: the quarter turn about $A$ that takes $C$ to $G$ takes $E$ to $B$. Chapter 10 makes this idea general: triangles with the same base between the same parallel lines have the same area.
:::

::: check chk:pyt-euclid
1. In @fig:pyt-euclid, name the triangle that is congruent to $\triangle CBD$, and the turn that takes one onto the other.
2. A right triangle has the legs $BC = 5$ cm and $CA = 12$ cm. Find the areas of the two rectangles $AHLE$ and $HBDL$, and the length $AH$.
3. Which of the four facts about area does Step 3 of the proof use?
:::
