---
title: Finding a side
---

The Pythagorean theorem joins three lengths. If you know two sides of a right triangle, you can find the third. First decide which side is the hypotenuse: it is opposite the right angle.

## The hypotenuse from the legs

If the legs are $a$ and $b$, then $c^2 = a^2 + b^2$. The hypotenuse $c$ is positive, so by @thm:sqr-one-root,
$$
c = \sqrt{a^2 + b^2} .
$$

::: example ex:pyth-hypotenuse (A turned triangle)
Find the hypotenuse of the triangle in @fig:pyth-which (a).

Solution. The right angle is at the top right corner. The two sides that make it, 15 and 8, are the legs. The side opposite the right angle is the hypotenuse $c$. So $c^2 = 15^2 + 8^2 = 225 + 64 = 289$, and $c = \sqrt{289} = 17$.
:::

::: figure fig:pyth-which {fig=s12-pyth-which width=0.85}
Two right triangles in turned positions. (a) The legs are 15 and 8, and the hypotenuse is unknown. (b) The hypotenuse is 10 and one leg is 6, and the other leg is unknown.
:::

The answer is often not a whole number. A right triangle with the legs 2 and 3 has the hypotenuse $\sqrt{4 + 9} = \sqrt{13}$. Chapter 8 showed that $\sqrt{13}$ is not a fraction (@thm:irr-whole-root). So the exact answer is $\sqrt{13}$, and $3.61$ is only a value close to it. Give the exact answer with a root, and add a decimal value when the question asks for a measure.

## A leg from the hypotenuse

If the hypotenuse $c$ and the leg $a$ are known, then $b^2 = c^2 - a^2$, and
$$
b = \sqrt{c^2 - a^2} .
$$
Subtract the square of the leg from the square of the hypotenuse, not the other way round.

::: example ex:pyth-leg (The missing leg)
Find the unknown leg in @fig:pyth-which (b).

Solution. The right angle is at the right corner, and the side opposite it, 10, is the hypotenuse. The legs are 6 and the unknown $b$. So $6^2 + b^2 = 10^2$, and $b^2 = 100 - 36 = 64$. Then $b = \sqrt{64} = 8$.
:::

::: example ex:pyth-ladder (A ladder on a wall)
A ladder of 5 m leans on a wall, and its foot is 1.4 m from the wall, as in @fig:pyth-ladder. The wall is at a right angle to the ground. How high up the wall does the ladder reach?

Solution. The ladder is the hypotenuse, 5 m. The legs are the distance 1.4 m on the ground and the height $h$ on the wall. So $1.4^2 + h^2 = 5^2$, which gives $h^2 = 25 - 1.96 = 23.04$. Then $h = \sqrt{23.04} = 4.8$, because $4.8^2 = 23.04$. The ladder reaches 4.8 m up the wall.
:::

::: figure fig:pyth-ladder {fig=s12-pyth-ladder width=0.32}
A ladder of 5 m with its foot 1.4 m from a wall. It reaches the height $h$ on the wall.
:::

## The diagonal of a rectangle

A diagonal cuts a rectangle into two right triangles. So a rectangle with the sides $a$ and $b$ has a diagonal of length $\sqrt{a^2 + b^2}$. For a square of side $s$, this gives $\sqrt{s^2 + s^2} = \sqrt{2s^2} = \sqrt{2} \cdot s$, as in Chapter 8.

::: example ex:pyth-screen (A screen)
The size of a television screen is the length of its diagonal. A screen is 89 cm wide and 50 cm high. What is its size?

Solution. The diagonal is $\sqrt{89^2 + 50^2} = \sqrt{7921 + 2500} = \sqrt{10\,421}$ cm. Now $102^2 = 10\,404$ and $103^2 = 10\,609$, so the diagonal is a little more than 102 cm. To one decimal place it is $102.1$ cm.
:::

## Two errors

::: pitfall pit:pyth-sum (The hypotenuse is not the sum of the legs)
A learner writes $\sqrt{3^2 + 4^2} = 3 + 4 = 7$. This is wrong: $\sqrt{9 + 16} = \sqrt{25} = 5$. The root of a sum is not the sum of the roots (@pit:sqr-sum). The picture shows it too: the way along the two legs is longer than the way along the hypotenuse.
:::

The last sentence is the triangle inequality of Chapter 3 (@thm:ruc-triangle-inequality): $c < a + b$. The theorem gives more. From $c^2 = a^2 + b^2$ and $b^2 > 0$, we get $c^2 > a^2$, so $c > a$ by @prop:sqr-root-order. In the same way, $c > b$.

::: proposition prop:pyth-longest (The hypotenuse is the longest side)
In a right triangle, the hypotenuse is longer than each leg, and shorter than the two legs together.
:::

::: pitfall pit:pyth-no-right-angle (No right angle, no theorem)
The rule $a^2 + b^2 = c^2$ is only for a right triangle, and $c$ must be the side opposite the right angle. The triangles of @fig:pyth-not-right have no right angle, and the rule is false for them. Before you use the rule, find the right angle. If a triangle has no right angle, the rule does not give its third side.
:::

::: check chk:pyth-finding
1. A right triangle has the legs 7 and 24. Find the hypotenuse.
2. A right triangle has the hypotenuse 13 and a leg 12. Find the other leg.
3. A right triangle has the legs 1 and 3. Give the exact hypotenuse, and a value to two decimal places.
4. A learner says: "The sides are 5, 12 and 13, so $5^2 + 13^2 = 12^2$." What is wrong?
:::
