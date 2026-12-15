---
title: Fences and areas
---

Many problems of maximum ask for the largest area with a given length of fence. We solve the pen of the chapter opening first, and then we prove two general facts about rectangles.

## The pen against the wall

::: example ex:mm-pen
Find the pen of the chapter opening with the largest area.

The width $x$ must be positive, and the length $40 - 2x$ must be positive, so $0 < x < 20$. The area is
$$ A(x) = x(40 - 2x) = -2x^2 + 40x. $$
The roots of $A$ are $0$ and $20$, so the vertex is at $x = 10$ by @prop:par-factored-axis. The vertex is in the allowed range, and $a = -2 < 0$. By @thm:mm-quadratic-extreme the greatest area is $A(10) = 10 \cdot 20 = 200\ \text{m}^2$. The best pen is 10 m wide and 20 m long (@fig:mm-pen-graph).
:::

::: figure fig:mm-pen-graph {fig=s15-mm-pen-graph width=0.8}
The area $A(x) = x(40 - 2x)$ of the pen against the width $x$, for $0 < x < 20$. The highest point is $(10, 200)$. The dots are the five widths of the table in the chapter opening.
:::

The best pen is not a square. Its length is twice its width. The wall gives one side for free, so it pays to make that side long.

Every problem in this chapter has the same three steps.

1. Choose a variable, and find its allowed values.
2. Write the quantity to make largest or smallest as a function of the variable.
3. Find the vertex, check that it is allowed, and answer with the value and the place.

## The square has the largest area

Without the wall, all four sides need fence. Then the square is best.

::: proposition prop:mm-square-largest (The square has the largest area)
Of all rectangles with the perimeter $P$, the square with the side $\frac{P}{4}$ has the largest area. Its area is $\frac{P^2}{16}$, and every other rectangle with the perimeter $P$ has a smaller area.
:::

::: proof
*First proof.* Let one side be $x$. The two sides add up to half the perimeter, so the other side is $\frac{P}{2} - x$. The area is
$$ x\left(\frac{P}{2} - x\right) = -x^2 + \frac{P}{2}x = -\left(x - \frac{P}{4}\right)^2 + \frac{P^2}{16}. $$
By @prop:cs-least the area is at most $\frac{P^2}{16}$, with equality only for $x = \frac{P}{4}$. Then the other side is also $\frac{P}{4}$, and the rectangle is a square.

*Second proof.* Let the sides be $a$ and $b$, so $a + b = \frac{P}{2}$. Then
$$ (a + b)^2 - 4ab = a^2 - 2ab + b^2 = (a - b)^2 \ge 0, $$
so $4ab \le (a + b)^2 = \frac{P^2}{4}$, and $ab \le \frac{P^2}{16}$. Equality holds only for $a = b$.
:::

The second proof is @prop:sp-square-nonneg-sum in a new form. It leads to a famous inequality.

::: proposition prop:mm-mean (The mean and the root of the product)
For all numbers $a \ge 0$ and $b \ge 0$,
$$ \frac{a + b}{2} \ge \sqrt{ab}, $$
with equality exactly when $a = b$.
:::

::: proof
The numbers $\sqrt a$ and $\sqrt b$ exist, because $a, b \ge 0$. A square is never negative:
$$ 0 \le \left(\sqrt a - \sqrt b\right)^2 = a - 2\sqrt a \sqrt b + b = a + b - 2\sqrt{ab}. $$
So $a + b \ge 2\sqrt{ab}$. Equality holds exactly when $\sqrt a - \sqrt b = 0$, that is, when $\sqrt a = \sqrt b$, and this is the case exactly when $a = b$.
:::

The number $\frac{a + b}{2}$ is the mean of $a$ and $b$, and $\sqrt{ab}$ is the side of the square with the same area as the rectangle $a \times b$. So @prop:mm-mean also answers the opposite question about rectangles.

::: example ex:mm-least-perimeter
Of all rectangles with the area $36\ \text{m}^2$, which has the least perimeter?

Let the sides be $a$ and $b$, with $ab = 36$. By @prop:mm-mean, $a + b \ge 2\sqrt{36} = 12$, so the perimeter $2(a + b)$ is at least 24 m. Equality holds only for $a = b = 6$. The square with the side 6 m has the least perimeter.
:::

## A field with a fence inside

::: example ex:mm-field
A farmer has 120 m of fence. He makes a rectangular field and divides it into two parts by one more fence, parallel to two of the sides (@fig:mm-field). Which field has the largest area?

Let $x$ be the length of the three parallel fences, and $y$ the length of the other two sides. Then $3x + 2y = 120$, so $y = 60 - \frac{3}{2}x$, with $0 < x < 40$. The area is
$$ A = xy = x\left(60 - \frac32 x\right) = -\frac32 x^2 + 60x. $$
The roots are $0$ and $40$, so the vertex is at $x = 20$. Then $y = 60 - 30 = 30$, and the greatest area is $20 \cdot 30 = 600\ \text{m}^2$.
:::

::: figure fig:mm-field {fig=s15-mm-field width=0.7}
A field divided by one inner fence. The three fences of length $x$ are parallel, and the two sides of length $y$ are at right angles to them. In total $3x + 2y = 120$.
:::

In @ex:mm-field the fence is used equally: the three sides of length $x$ use 60 m, and the two sides of length $y$ use 60 m. This also happens in the pen against the wall: two widths of 10 m use 20 m, and the length uses 20 m. @exr:mm-half-half asks why.

::: pitfall pit:mm-always-square
The best rectangle is a square only when all four sides cost the same fence. With a wall, an inner fence, or a different price for some sides, the best shape is not a square. Set up the function each time.
:::

::: check chk:mm-fences
1. Of all rectangles with the perimeter 30 cm, which has the largest area? What is the area?
2. A pen against a wall uses 60 m of fence for three sides. Find the largest area.
3. Show with @prop:mm-mean that $x + \frac{1}{x} \ge 2$ for every $x > 0$. When does equality hold?
4. Two numbers have the sum 10. Find the least value of the sum of their squares.
:::
