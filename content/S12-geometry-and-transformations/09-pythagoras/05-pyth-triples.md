---
title: Triples, roots and the shortest way
---

The triangle with the sides 3, 4 and 5 is rare: all three sides are whole numbers. Most right triangles with whole legs have a hypotenuse that is not whole, such as $\sqrt{13}$ for the legs 2 and 3. This section finds more triangles of the rare kind. Then it uses the theorem in the other direction, to draw the lengths $\sqrt{n}$, and to show that the perpendicular is the shortest way to a line.

## Pythagorean triples

::: definition def:pyth-triple (Pythagorean triple)
A **Pythagorean triple** is a list of three whole numbers $a$, $b$, $c$, all more than 0, with $a^2 + b^2 = c^2$.
:::

By @thm:pyth-converse, the numbers of a Pythagorean triple are the sides of a right triangle with the hypotenuse $c$. The triple 3, 4, 5 is the smallest one: $9 + 16 = 25$. The triple 5, 12, 13 is another: $25 + 144 = 169$.

::: proposition prop:pyth-multiple (Multiples of a triple)
If $a$, $b$, $c$ is a Pythagorean triple and $k$ is a whole number more than 0, then $ka$, $kb$, $kc$ is also a Pythagorean triple.
:::

::: proof
$(ka)^2 + (kb)^2 = k^2 a^2 + k^2 b^2 = k^2 (a^2 + b^2) = k^2 c^2 = (kc)^2$.
:::

So 3, 4, 5 gives 6, 8, 10 and 9, 12, 15 and 30, 40, 50. These triangles all have the same shape. Each one is the 3, 4, 5 triangle with all its sides multiplied by the same number.

## A rule for odd numbers

The triples 3, 4, 5 and 5, 12, 13 have a pattern. The hypotenuse is one more than the longer leg. Can we find more triples like this?

Look at @fig:pyth-odd-triple. A square of $5 \times 5$ cells is a square of $4 \times 4$ cells with a strip of $4 + 4 + 1 = 9$ cells around two sides. The strip has 9 cells, and 9 is the square $3^2$. So $3^2 + 4^2 = 5^2$.

::: figure fig:pyth-odd-triple {fig=s12-pyth-odd-triple width=0.32}
A square of $5 \times 5$ cells. The light square has 16 cells, and the dark strip around it has $4 + 4 + 1 = 9$ cells.
:::

In the same way, a square of side $b + 1$ is a square of side $b$ and a strip of $2b + 1$ cells:
$$
(b + 1)^2 = b^2 + 2b + 1 .
$$
If the strip $2b + 1$ is a square number $a^2$, then $a^2 + b^2 = (b + 1)^2$ and we have a triple. The number $2b + 1$ is odd, so $a$ must be odd.

::: proposition prop:pyth-odd (Triples from odd numbers)
Let $a$ be an odd number, 3 or more. Put $b = \dfrac{a^2 - 1}{2}$ and $c = b + 1$. Then $a$, $b$, $c$ is a Pythagorean triple.
:::

::: proof
The number $a^2$ is odd, so $a^2 - 1$ is even, and $b$ is a whole number. Also $2b + 1 = a^2$. So $c^2 = (b + 1)^2 = b^2 + 2b + 1 = b^2 + a^2$.
:::

The rule gives a new triple for each odd number:

| $a$ | $b = (a^2 - 1)/2$ | $c = b + 1$ | check |
| --- | --- | --- | --- |
| 3 | 4 | 5 | $9 + 16 = 25$ |
| 5 | 12 | 13 | $25 + 144 = 169$ |
| 7 | 24 | 25 | $49 + 576 = 625$ |
| 9 | 40 | 41 | $81 + 1600 = 1681$ |
| 11 | 60 | 61 | $121 + 3600 = 3721$ |

So there are infinitely many Pythagorean triples, and infinitely many shapes of right triangle with whole sides. Not every triple comes from this rule. In the triple 8, 15, 17, the hypotenuse is two more than the longer leg. Exercise @exr:pyth-even-rule finds a rule for triples of this kind.

## A spiral of roots

Chapter 8 showed that $\sqrt{2}$ is the diagonal of a square of side 1 (@prop:irr-diagonal). The Pythagorean theorem lets us draw every root $\sqrt{n}$ as a length in the same way.

Start with a right triangle with the legs 1 and 1. Its hypotenuse is $\sqrt{1 + 1} = \sqrt{2}$. On this hypotenuse, draw a new right triangle: the hypotenuse $\sqrt{2}$ is one leg, and a segment of length 1 at a right angle to it is the other leg. The new hypotenuse is
$$
\sqrt{(\sqrt{2})^2 + 1^2} = \sqrt{2 + 1} = \sqrt{3} .
$$
Do this again and again. Each step adds 1 to the number under the root, so the hypotenuses are $\sqrt{2}$, $\sqrt{3}$, $\sqrt{4} = 2$, $\sqrt{5}$, and so on. The triangles turn around the first corner and make a spiral, as in @fig:pyth-spiral.

::: figure fig:pyth-spiral {fig=s12-pyth-spiral width=0.5}
A spiral of right triangles. Each outer side has length 1, and the hypotenuses are $\sqrt{2}$, $\sqrt{3}$, up to $\sqrt{10}$.
:::

To draw only one root, a shorter way is often possible. For $\sqrt{13}$, draw a right triangle with the legs 2 and 3, because $4 + 9 = 13$. For $\sqrt{8}$, use the legs 2 and 2.

## The shortest way to a line

Let $P$ be a point and $l$ a line that does not go through $P$. By @prop:apl-one-perpendicular-through, there is exactly one line through $P$ at a right angle to $l$. Let it meet $l$ at the point $H$, as in @fig:pyth-shortest. The segment $PH$ is the perpendicular from $P$ to $l$.

::: figure fig:pyth-shortest {fig=s12-pyth-shortest width=0.5}
A point $P$, a line $l$ and the foot $H$ of the perpendicular from $P$. For any other point $Q$ on $l$, the triangle $PHQ$ has a right angle at $H$.
:::

::: proposition prop:pyth-shortest (The perpendicular is the shortest)
Let $H$ be the foot of the perpendicular from $P$ to the line $l$. For every point $Q$ on $l$ other than $H$, $PQ > PH$.
:::

::: proof
The triangle $PHQ$ has a right angle at $H$, so $PQ$ is its hypotenuse. By @thm:pyth-theorem,
$$
PQ^2 = PH^2 + HQ^2 .
$$
Since $Q \ne H$, the length $HQ$ is more than 0, so $PQ^2 > PH^2$. Both lengths are positive, so $PQ > PH$ (@prop:sqr-root-order).
:::

So the length $PH$ is the shortest distance from $P$ to the line $l$. We call it the distance from the point to the line. A walker on a field who wants to get to a straight road as fast as possible walks along the perpendicular.

::: check chk:pyth-triples
1. Is 20, 21, 29 a Pythagorean triple?
2. Use the odd rule with $a = 13$ to find a triple.
3. Which right triangle with whole legs has the hypotenuse $\sqrt{10}$? How many steps of the spiral does it save?
4. A tap is 6 m from a straight fence. Can a hose of 5 m reach from the tap to the fence?
:::
