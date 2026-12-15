---
title: The proof
---

Here is the rule that the table of @sec:pyth-squares suggests. Its proof uses only areas, and you can do it with scissors.

::: theorem thm:pyth-theorem (The Pythagorean theorem)
In a right triangle with the legs $a$ and $b$ and the hypotenuse $c$,
$$
a^2 + b^2 = c^2 .
$$
The square on the hypotenuse has the same area as the two squares on the legs together.
:::

The statement of @thm:pyth-theorem is the **Pythagorean theorem**. It is also called the theorem of Pythagoras.

## Cut and move

Cut four copies of the right triangle out of paper. Then draw two squares with the side $a + b$. Put the four triangles into each square in the two ways of @fig:pyth-proof.

::: figure fig:pyth-proof {fig=s12-pyth-proof width=0.95}
Two squares of side $a + b$ with the same four right triangles. (a) The triangles sit in the four corners and leave a shape of side $c$ in the middle. (b) The triangles make two rectangles of $a$ by $b$ and leave a square of side $a$ and a square of side $b$.
:::

In (a), each side of the big square is cut into a part $a$ and a part $b$, in the same order as you go round. The four triangles fit into the corners, and their hypotenuses make a shape in the middle with four sides of length $c$. In (b), the triangles make two rectangles in two corners. What is left is a square of side $a$ and a square of side $b$.

::: proof
The two big squares have the same area, $(a + b)^2$. Each of them holds the four triangles, with the same area. Take the four triangles away from both. In (a), the inner shape is left. In (b), the two squares with the areas $a^2$ and $b^2$ are left. Equal areas less equal areas are equal. So the inner shape of (a) has the area $a^2 + b^2$.

The inner shape has four sides of length $c$. Below, we show that its angles are right angles. Then it is a square of side $c$, and its area is $c^2$. So $a^2 + b^2 = c^2$.
:::

## The inner shape is a square

A shape with four equal sides is not always a square. A rhombus has four equal sides and no right angle. So the proof must show that each angle of the inner shape is a right angle. A picture that looks square is not enough.

Call the acute angles of the right triangle $\alpha$ and $\beta$, with $\alpha$ opposite the leg $a$ and $\beta$ opposite the leg $b$. By the angle sum of a triangle (@thm:asum-triangle-sum), $\alpha + \beta + 90^\circ = 180^\circ$. So
$$
\alpha + \beta = 90^\circ .
$$
@fig:pyth-corner shows the corner $P$ of the inner shape on the bottom side of the big square.

::: figure fig:pyth-corner {fig=s12-pyth-corner width=0.45}
At the point $P$ of the bottom side, the left triangle has the angle $\beta$ and the right triangle has the angle $\alpha$. The corner of the inner shape is between them.
:::

The left triangle meets $P$ with its angle opposite the leg $b$, so with $\beta$. The right triangle meets $P$ with its angle opposite the leg $a$, so with $\alpha$. The three angles at $P$ fill the straight angle of the bottom side. So the corner of the inner shape is
$$
180^\circ - (\alpha + \beta) = 180^\circ - 90^\circ = 90^\circ .
$$
The other three corners are the same, with the next side of the big square. So all four angles are right angles, and the inner shape is a square. This completes the proof.

::: note {for=teachers}
A quarter turn about the centre of the big square takes each triangle of @fig:pyth-proof (a) to the next one (Chapter 4, @def:mov-turn). This explains why the pieces fit. The proof above does not need it: it uses only the lengths of the sides and the angle sum.
:::

## The proof with algebra

The same proof can be written with numbers only. In (a), the big square is the inner square and four triangles:
$$
(a + b)^2 = c^2 + 4 \cdot \tfrac{1}{2}ab = c^2 + 2ab .
$$
In (b), the big square is two squares and two rectangles:
$$
(a + b)^2 = a^2 + b^2 + 2ab .
$$
The left sides are equal, so $c^2 + 2ab = a^2 + b^2 + 2ab$. Take $2ab$ away from both sides, and $c^2 = a^2 + b^2$.

The second line is a rule for the square of a sum, read off a picture. S15 proves it for all numbers with algebra. Here we only need it for lengths, and the picture (b) is its proof.

## The park

Now we can answer the question of the opening. The path along two sides and the way across make a right triangle with the legs 40 m and 30 m. Let $d$ be the way across, in metres. By @thm:pyth-theorem,
$$
d^2 = 40^2 + 30^2 = 1600 + 900 = 2500 .
$$
The length $d$ is 0 or positive, so $d = \sqrt{2500} = 50$. The way across is 50 m, and it is 20 m shorter than the path.

::: check chk:pyth-proof
1. In @fig:pyth-proof, take $a = 2$ and $b = 5$. Compute the area of the big square, the area of the four triangles, and the area of the inner square.
2. Why is it not enough to say that the inner shape has four sides of length $c$?
3. A rectangle has the sides 12 cm and 5 cm. How long is its diagonal?
:::
