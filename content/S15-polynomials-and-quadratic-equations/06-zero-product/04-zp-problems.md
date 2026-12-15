---
title: Problems that lead to quadratic equations
---

Many problems about numbers, areas and motion give quadratic equations. The method is always the same. We give a name to the unknown quantity, we write the facts of the problem as an equation, and we solve it by factoring. At the end, we go back to the problem: a quadratic equation can have two roots, and the problem can accept one, both or neither of them.

## Numbers

::: example ex:zp-consecutive
The product of two consecutive whole numbers is 156. Find them.

Let the numbers be $n$ and $n + 1$. Then $n(n + 1) = 156$, so $n^2 + n - 156 = 0$. We need two numbers with the product $-156$ and the sum 1. Since $156 = 12 \cdot 13$, they are 13 and $-12$:
$$ (n + 13)(n - 12) = 0. $$
So $n = 12$ or $n = -13$. If the numbers must be positive, they are 12 and 13. If negative numbers are allowed, $-13$ and $-12$ are a second answer, since $(-13) \cdot (-12) = 156$.
:::

The two roots belong to the problem, not only to the equation. Read the question again to decide which roots answer it.

## Areas

::: example ex:zp-frame
A picture is 30 cm wide and 20 cm high. A frame of the same width on all four sides goes around it. The picture and the frame together cover 1200 square centimetres. How wide is the frame?

Let the frame be $x$ cm wide. The picture with its frame is $30 + 2x$ cm wide and $20 + 2x$ cm high (@fig:zp-frame), so
$$ (30 + 2x)(20 + 2x) = 1200. $$
Expand the left side: $600 + 100x + 4x^2 = 1200$. So $4x^2 + 100x - 600 = 0$. Divide both sides by 4, which is safe because 4 is a nonzero number:
$$ x^2 + 25x - 150 = 0, \qquad (x + 30)(x - 5) = 0. $$
So $x = 5$ or $x = -30$. A width is positive, so the frame is 5 cm wide. Check: $40 \cdot 30 = 1200$.
:::

::: figure fig:zp-frame {fig=s15-zp-frame width=0.6}
A picture of 30 cm by 20 cm in a frame of width $x$ cm. The outer rectangle is $30 + 2x$ cm by $20 + 2x$ cm.
:::

::: example ex:zp-paths
A field is 20 m long and 15 m wide. Two straight paths of the same width cross it, one parallel to each side. The rest of the field, 234 square metres, is grass. How wide are the paths?

Let the paths be $x$ m wide. The paths cut the grass into four pieces. In panel (b) of @fig:zp-paths, we push the four pieces together. They make one rectangle, $20 - x$ m long and $15 - x$ m wide. So
$$ (20 - x)(15 - x) = 234. $$
Expand: $300 - 35x + x^2 = 234$, so $x^2 - 35x + 66 = 0$. We need two numbers with the product 66 and the sum $-35$: they are $-2$ and $-33$. So
$$ (x - 2)(x - 33) = 0, $$
and $x = 2$ or $x = 33$. A path of 33 m is wider than the field, so we reject this root. The paths are 2 m wide. Check: $18 \cdot 13 = 234$.
:::

::: figure fig:zp-paths {fig=s15-zp-paths width=0.75}
(a) Two paths of width $x$ m cross a field of 20 m by 15 m. (b) The four pieces of grass, pushed together, make a rectangle of $20 - x$ m by $15 - x$ m.
:::

In this example, both roots are positive, and still only one of them answers the problem. The equation does not know that the path is inside the field. We must bring this fact back at the end.

## Motion

When you throw a ball straight up, it goes up, slows down, stops for a moment at the top, and falls back. Physics books give its height with a quadratic polynomial in the time. For a ball that leaves the hand at 20 metres per second, a simple model gives the height after $t$ seconds as
$$ h = 20t - 5t^2 $$
metres above the hand. The number 5 is half of 10, a rounded value of the acceleration of a falling body near the surface of the Earth. The true value is close to 9.8 metres per second per second, and we use 10 to keep the numbers small.

::: example ex:zp-throw
When is the ball of the model 15 m above the hand? When does it come back to the hand?

For the first question, $20t - 5t^2 = 15$. Move all terms to the right side, which makes the coefficient of $t^2$ positive: $5t^2 - 20t + 15 = 0$. Divide by 5:
$$ t^2 - 4t + 3 = 0, \qquad (t - 1)(t - 3) = 0. $$
So $t = 1$ or $t = 3$ (@fig:zp-throw). Both roots answer the question: the ball is 15 m high after 1 second, on the way up, and again after 3 seconds, on the way down.

For the second question, $h = 0$, so $20t - 5t^2 = 0$, and $5t(4 - t) = 0$. So $t = 0$ or $t = 4$. The root 0 is the moment when the ball leaves the hand, and the root 4 is the moment when it comes back.
:::

::: figure fig:zp-throw {fig=s15-zp-throw width=0.55}
The height $h = 20t - 5t^2$ of the ball. It is 15 m at $t = 1$ and $t = 3$, it is highest at $t = 2$, and it comes back to the hand at $t = 4$.
:::

@fig:zp-throw shows the two questions. The line $h = 15$ meets the curve twice. The top of the curve is at $t = 2$, halfway between 1 and 3. This is no accident: by @eq:zp-sum-of-roots the two roots have the sum $-\frac{b}{a} = 4$, and Chapter 9 shows that the top is always halfway between them.

::: pitfall pit:zp-forget-problem (Go back to the problem)
The roots of the equation are not yet the answer. Ask, for each root, whether it fits the problem: lengths and times are positive, and a path is not wider than its field. Then write the answer in words, with its unit.
:::

::: check chk:zp-problems
1. A rectangle has an area of 40 square metres, and its length is 3 m more than its width. Find its sides.
2. The sum of a number and its square is 42. Find all such numbers.
3. In the model $h = 20t - 5t^2$, when is the ball 20 m above the hand?
:::
