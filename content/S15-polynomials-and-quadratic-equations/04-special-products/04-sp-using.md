---
title: Using the identities
---

The special products of this chapter are tools. In this section we use them in three ways: to compute in our heads, to prove that two expressions are equal, and to prove that one expression is never less than another.

## Choosing the identity

Before you expand, look at the form of the product. A square of a sum or a difference, a sum times a difference, a cube: each has its own identity. If none fits, use the grid of Chapter 3.

::: example ex:sp-choose
(a) $(3x - 4)^2 = 9x^2 - 24x + 16$, by the square of a difference.

(b) $(3x - 4)(3x + 4) = 9x^2 - 16$, by the difference of two squares.

(c) $(3x - 4)(4 + 3x) = 9x^2 - 16$ too: the second factor is $3x + 4$ with the terms in the other order.

(d) $(3x - 4)(4 - 3x) = -(3x - 4)^2 = -9x^2 + 24x - 16$, since $4 - 3x = -(3x - 4)$.

(e) $(x + 1)^2 - (x - 1)^2 = \left(x^2 + 2x + 1\right) - \left(x^2 - 2x + 1\right) = 4x$. The difference of two squares gives the same faster: $\left((x + 1) + (x - 1)\right)\left((x + 1) - (x - 1)\right) = 2x \cdot 2 = 4x$.
:::

## Proving identities

To prove that an equality is an identity, we show that both sides have the same standard form. Often we expand one side and reach the other. A numerical test is not a proof: it can only find an error (Chapter 3, Section 5).

::: example ex:sp-identity
Prove that $(a + b)^2 - (a - b)^2 = 4ab$ for all numbers $a$ and $b$.

Proof. By @thm:sp-square-sum, the left side is $\left(a^2 + 2ab + b^2\right) - \left(a^2 - 2ab + b^2\right) = 4ab$.

So a product $ab$ is a difference of two squares: $ab = \left(\frac{a + b}{2}\right)^2 - \left(\frac{a - b}{2}\right)^2$. For example $47 \cdot 53 = 50^2 - 3^2 = 2491$.
:::

::: example ex:sp-brahmagupta
Prove that for all numbers $a$, $b$, $c$ and $d$,
$$ \left(a^2 + b^2\right)\left(c^2 + d^2\right) = (ac - bd)^2 + (ad + bc)^2. $$

Proof. The left side is $a^2c^2 + a^2d^2 + b^2c^2 + b^2d^2$. On the right side, $(ac - bd)^2 = a^2c^2 - 2abcd + b^2d^2$ and $(ad + bc)^2 = a^2d^2 + 2abcd + b^2c^2$. Their sum is $a^2c^2 + b^2d^2 + a^2d^2 + b^2c^2$, since the terms $\pm 2abcd$ cancel. The two sides are equal.

So a product of two sums of two squares is again a sum of two squares. For example $5 = 1^2 + 2^2$ and $13 = 2^2 + 3^2$, so $65 = (2 - 6)^2 + (3 + 4)^2 = 16 + 49$. Diophantus of Alexandria used this identity in his Arithmetica, about 250, and the Indian mathematician Brahmagupta found a more general form in the 600s [@stillwell2010].
:::

## A square is never negative

The square of every number is 0 or positive: $t^2 \ge 0$, and $t^2 = 0$ only for $t = 0$. With the square of a difference, this simple fact gives our first inequality.

::: proposition prop:sp-square-nonneg-sum (The sum of two squares and twice the product)
For all numbers $a$ and $b$,
$$ a^2 + b^2 \ge 2ab, $$
with equality exactly when $a = b$.
:::

::: proof
| Step | Reason |
| --- | --- |
| $a^2 + b^2 - 2ab = (a - b)^2$ | @thm:sp-square-sum |
| $(a - b)^2 \ge 0$ | a square is never negative |
| $a^2 + b^2 - 2ab \ge 0$ | the first two lines |
| $a^2 + b^2 \ge 2ab$ | add $2ab$ to both sides |

Equality holds exactly when $(a - b)^2 = 0$, that is, when $a - b = 0$, or $a = b$.
:::

@fig:sp-four-rect gives a picture of a form of this inequality for positive $a$ and $b$. Four rectangles $a$ by $b$ fit inside a square of side $a + b$, around a small square hole of side $a - b$. So $4ab \le (a + b)^2$, with equality only when the hole has no size, that is, when $a = b$. Since $(a + b)^2 - 4ab = a^2 - 2ab + b^2$, this is the same inequality.

::: figure fig:sp-four-rect {fig=s15-sp-four-rect width=0.45}
Four rectangles $a$ by $b$ (shaded) placed around a square of side $a + b$. In the middle stays a square hole of side $a - b$. So $(a + b)^2 = 4ab + (a - b)^2 \ge 4ab$.
:::

::: example ex:sp-mean
Let $x$ and $y$ be positive numbers. Put $a = \sqrt{x}$ and $b = \sqrt{y}$ in @prop:sp-square-nonneg-sum. Then $x + y \ge 2\sqrt{xy}$, that is,
$$ \frac{x + y}{2} \ge \sqrt{xy}, $$
with equality exactly when $x = y$. The left side is the mean of $x$ and $y$. The right side is their geometric mean, the side of a square with the same area as the rectangle $x$ by $y$. For $x = 4$ and $y = 9$: the mean is 6.5, and the geometric mean is $\sqrt{36} = 6$.
:::

The inequality answers a question about rectangles. Of all rectangles with the perimeter 20 cm, which has the largest area? The sides $x$ and $y$ have the sum 10, so $\sqrt{xy} \le 5$ and the area $xy \le 25$ cm². The area 25 cm² is reached only for $x = y = 5$, the square. Chapter 10 comes back to this question.

::: example ex:sp-reciprocal
For every positive number $x$, $x + \frac{1}{x} \ge 2$, with equality only for $x = 1$. Proof: by @ex:sp-mean with $y = \frac{1}{x}$, we get $\frac{1}{2}\left(x + \frac{1}{x}\right) \ge \sqrt{x \cdot \frac{1}{x}} = 1$. For example $3 + \frac{1}{3} = 3\frac{1}{3} > 2$.
:::

::: pitfall pit:sp-inequality-sign
The inequality $a^2 + b^2 \ge 2ab$ holds for all numbers. The inequality $x + y \ge 2\sqrt{xy}$ needs $x \ge 0$ and $y \ge 0$, because $\sqrt{xy}$ needs $xy \ge 0$ and the proof needs $\sqrt{x}$ and $\sqrt{y}$. For $x = y = -1$ it fails: $-2 \ge 2$ is false.
:::

::: check chk:sp-using
1. Expand $(2x + 5)^2 - (2x - 5)^2$ in two ways.
2. Prove that $(x + 2)(x - 2) + 4 = x^2$.
3. For which numbers $a$ is $a^2 + 9 = 6a$?
4. Show that $a^2 + 4 \ge 4a$ for every number $a$.
:::
