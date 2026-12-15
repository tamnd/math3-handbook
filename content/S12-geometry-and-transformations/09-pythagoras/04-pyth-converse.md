---
title: The converse
---

The Pythagorean theorem says: if a triangle has a right angle at $C$, then $a^2 + b^2 = c^2$. Now turn the sentence round: if $a^2 + b^2 = c^2$, does the triangle have a right angle at $C$? This new sentence is the converse of the theorem. A converse is a new claim, and it needs its own proof. For example, "if a shape is a square, then it has four equal sides" is true, but its converse is false, because a rhombus has four equal sides too.

## The rope with twelve knots

In the opening of Chapter 3, two gardeners made a triangle with sides of 3 m, 4 m and 5 m with ropes. Builders use the same idea. They take a loop of rope with 12 knots at equal distances and pull it tight round three pegs, with 3, 4 and 5 parts on the sides, as in @fig:pyth-rope. The corner between the sides of 3 and 4 parts is a right angle. Why?

::: figure fig:pyth-rope {fig=s12-pyth-rope width=0.45}
A loop of rope with 12 knots at equal distances, pulled tight into a triangle with 3, 4 and 5 parts on its sides. The angle between the sides of 3 and 4 parts is a right angle.
:::

The sides have the lengths 3, 4 and 5, and $3^2 + 4^2 = 9 + 16 = 25 = 5^2$. So the converse, if it is true, explains the rope.

::: theorem thm:pyth-converse (The converse of the Pythagorean theorem)
If the sides of a triangle $ABC$ have $a^2 + b^2 = c^2$, then the angle at $C$ is a right angle.
:::

::: proof
Build a second triangle $A'B'C'$ with a right angle at $C'$, with the leg $C'B' = a$ and the leg $C'A' = b$. Chapter 3 showed how to draw a right angle and copy a length with ruler and compasses. Let $d$ be its hypotenuse $A'B'$, as in @fig:pyth-converse.

By @thm:pyth-theorem, $d^2 = a^2 + b^2$. By the condition, $a^2 + b^2 = c^2$. So $d^2 = c^2$. The lengths $d$ and $c$ are positive and have the same square, so $d = c$ by @thm:sqr-one-root.

Now the two triangles have the same three sides: $a$, $b$ and $c = d$. By the [[sss-test|SSS test]] (@thm:cng-sss), they are congruent. So their angles opposite the side $c$ are equal (@prop:cng-parts). The angle at $C'$ is a right angle, so the angle at $C$ is a right angle too.
:::

::: figure fig:pyth-converse {fig=s12-pyth-converse width=0.85}
(a) A triangle $ABC$ with $a^2 + b^2 = c^2$; the angle at $C$ is not yet known. (b) A triangle $A'B'C'$ with a right angle at $C'$ and the legs $a$ and $b$. Its hypotenuse $d$ is equal to $c$, so the two triangles are congruent.
:::

The proof uses the theorem to prove its converse. This happens often in geometry.

::: example ex:pyth-test (Right or not?)
Which of these triangles have a right angle? (a) The sides 6, 8 and 10. (b) The sides 5, 6 and 8.

Solution. Test the longest side, because only the hypotenuse can be the longest side (@prop:pyth-longest). (a) $6^2 + 8^2 = 36 + 64 = 100 = 10^2$. By @thm:pyth-converse, the triangle has a right angle, opposite the side 10. (b) $5^2 + 6^2 = 25 + 36 = 61$, but $8^2 = 64$. The sum is not equal to the square of the longest side. If the triangle had a right angle, the theorem would give $61 = 64$. So it has no right angle.
:::

## Acute or obtuse

What happens when $a^2 + b^2$ is not equal to $c^2$? The two triangles of @fig:pyth-not-right suggest an answer. With the acute angle at $C$, the sum $a^2 + b^2$ was more than $c^2$. With the obtuse angle, it was less. To prove this, draw the perpendicular from $B$ to the line $CA$, with its foot $H$, as in @fig:pyth-acute-obtuse. It exists and is unique by @prop:apl-one-perpendicular-through. Let $h = BH$ and $x = CH$.

::: figure fig:pyth-acute-obtuse {fig=s12-pyth-acute-obtuse width=0.95}
The perpendicular from $B$ to the line $CA$ meets it at $H$. (a) The angle at $C$ is acute, and $H$ lies on the same side of $C$ as $A$. (b) The angle at $C$ is obtuse, and $H$ lies on the other side of $C$.
:::

::: proposition prop:pyth-acute-obtuse (The angle at C and the squares)
In a triangle $ABC$:

1. if the angle at $C$ is acute, then $c^2 = a^2 + b^2 - 2bx$, so $c^2 < a^2 + b^2$;
2. if the angle at $C$ is obtuse, then $c^2 = a^2 + b^2 + 2bx$, so $c^2 > a^2 + b^2$.
:::

::: proof
First, where is $H$? It is not $C$, because the angle at $C$ is not right. So $BHC$ is a triangle with a right angle at $H$, and its angle at $C$ is acute, because the angle sum is $180^\circ$ (@thm:asum-triangle-sum). If $H$ is on the ray from $C$ through $A$, this acute angle is the angle $ACB$. If $H$ is on the other side of $C$, the angle $ACB$ is the supplement of this acute angle, so it is obtuse. So an acute angle at $C$ gives the case (a), and an obtuse angle gives the case (b). In both cases $x > 0$.

Use the theorem in the right triangle $BHC$: $a^2 = x^2 + h^2$.

(1) The distance from $H$ to $A$ is $b - x$ or $x - b$, and its square is $(b - x)^2$ in both cases. In the right triangle $BHA$ (if $H = A$, then $c = h$ and the line still holds),
$$
c^2 = (b - x)^2 + h^2 = b^2 - 2bx + x^2 + h^2 = b^2 - 2bx + a^2 .
$$
Here $(b - x)^2 = b^2 - 2bx + x^2$ is the rule for the square of a difference, which you can check with a picture as in @sec:pyth-proof. Because $2bx > 0$, we get $c^2 < a^2 + b^2$.

(2) The distance from $H$ to $A$ is $b + x$. In the right triangle $BHA$,
$$
c^2 = (b + x)^2 + h^2 = b^2 + 2bx + x^2 + h^2 = b^2 + 2bx + a^2 ,
$$
so $c^2 > a^2 + b^2$.
:::

Each angle is acute, right or obtuse, and each case gives a different result. So the results also go the other way.

::: theorem thm:pyth-angle-test (The test for the angle at C)
In a triangle $ABC$, the angle at $C$ is

- acute exactly when $c^2 < a^2 + b^2$;
- right exactly when $c^2 = a^2 + b^2$;
- obtuse exactly when $c^2 > a^2 + b^2$.
:::

::: proof
The three cases of the angle exclude each other, and so do the three cases of the comparison. By @thm:pyth-theorem and @prop:pyth-acute-obtuse, each case of the angle gives the case of the comparison on its line. Now let $c^2 < a^2 + b^2$. If the angle were right, then $c^2 = a^2 + b^2$; if it were obtuse, then $c^2 > a^2 + b^2$. Both are false, so the angle is acute. The other two lines go in the same way.
:::

To find the kind of a whole triangle, use the test on its longest side $c$. The other two angles are always acute. For the angle at $A$, the side $a$ is not longer than $c$, so $a^2 \le c^2 < b^2 + c^2$, and @thm:pyth-angle-test with the letters in another order says that the angle at $A$ is acute. The same holds at $B$.

::: check chk:pyth-converse
1. Is the triangle with the sides 9, 40 and 41 a right triangle?
2. A triangle has the sides 4, 5 and 6. Is it an acute, a right or an obtuse triangle?
3. A learner says: "The triangle 2, 3, 4 has $2^2 + 3^2 = 13$, and 13 is not 16, so it has no right angle. So it is acute." What is wrong?
:::
