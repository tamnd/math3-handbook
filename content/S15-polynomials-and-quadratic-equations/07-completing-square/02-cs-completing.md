---
title: Completing the square
---

Section 1 solved $(x + h)^2 = k$. Most equations do not come in this form. The equation $x^2 + 6x = 7$ has an $x^2$ and an $x$, and no square of a bracket. We now learn to make such a square.

## The missing corner

Take a square tile of side $x$ and six strips of $x$ by 1. Their area is $x^2 + 6x$. Put three strips along the right side of the square and three along the top (@fig:cs-tiles). The result is almost a square of side $x + 3$. Only the corner is missing, and the corner is a square of $3$ by $3$.

::: figure fig:cs-tiles {fig=s15-cs-tiles width=0.8}
(a) The tiles of $x^2 + 6x$: a square of side $x$, three strips on the right and three on top. The corner of $3$ by $3$ is empty. (b) Nine unit squares fill the corner, and the tiles form a square of side $x + 3$. So $x^2 + 6x + 9 = (x + 3)^2$.
:::

With nine unit squares in the corner, the tiles form a square of side $x + 3$:
$$ x^2 + 6x + 9 = (x + 3)^2. $$
So $x^2 + 6x + 9$ is a [[perfect-square-trinomial|perfect square trinomial]], as in Chapter 5. Without the nine unit squares, the area is 9 less:
$$ x^2 + 6x = (x + 3)^2 - 9. $$
This is the identity we need. It turns $x^2 + 6x$ into a square of a bracket minus a number. The number 3 is half of 6, and $9 = 3^2$.

For a general coefficient $b$, cut the $bx$ into two strips of $\frac{b}{2}$ by $x$. Put one strip on the right and one on top. The missing corner is a square of side $\frac{b}{2}$, with the area $\left(\frac{b}{2}\right)^2$.

::: definition def:cs-complete (Completing the square)
**Completing the square** is the step that writes $x^2 + bx$ as the square of a bracket minus a number:
$$ x^2 + bx = \left(x + \frac{b}{2}\right)^2 - \left(\frac{b}{2}\right)^2. $$
The added number $\left(\frac{b}{2}\right)^2$ is the square of half the coefficient of $x$.
:::

We also say that we *complete the square* in $x^2 + bx$, or in $x^2 + bx + c$ when a constant term is present. The picture needs $b > 0$ and $x > 0$, because lengths are positive. The algebra works for all numbers, and we prove it now.

::: theorem thm:cs-complete (Completing the square)
For all numbers $b$ and $x$,
$$ x^2 + bx = \left(x + \frac{b}{2}\right)^2 - \frac{b^2}{4}. $$
So for all numbers $b$, $c$ and $x$,
$$ x^2 + bx + c = \left(x + \frac{b}{2}\right)^2 + c - \frac{b^2}{4}. $$ {#eq:cs-complete}
:::

::: proof
| Step | Reason |
|---|---|
| $\left(x + \frac{b}{2}\right)^2 = x^2 + 2 \cdot x \cdot \frac{b}{2} + \left(\frac{b}{2}\right)^2$ | the square of a sum (@thm:sp-square-sum) |
| $= x^2 + bx + \frac{b^2}{4}$ | $2 \cdot \frac{b}{2} = b$ and $\left(\frac{b}{2}\right)^2 = \frac{b^2}{4}$ |
| $\left(x + \frac{b}{2}\right)^2 - \frac{b^2}{4} = x^2 + bx$ | subtract $\frac{b^2}{4}$ from both sides |
| $x^2 + bx + c = \left(x + \frac{b}{2}\right)^2 + c - \frac{b^2}{4}$ | add $c$ to both sides |
:::

The proof is two lines, and it works for negative $b$ and for fractions. To check a completed square, expand it: the result must be the polynomial we started with.

::: example ex:cs-complete
(a) $x^2 + 8x$. Half of 8 is 4, and $4^2 = 16$. So $x^2 + 8x = (x + 4)^2 - 16$.

(b) $x^2 - 10x + 3$. Half of $-10$ is $-5$, and $(-5)^2 = 25$. So $x^2 - 10x + 3 = (x - 5)^2 - 25 + 3 = (x - 5)^2 - 22$.

(c) $x^2 + 5x$. Half of 5 is $\frac{5}{2}$, and $\left(\frac{5}{2}\right)^2 = \frac{25}{4}$. So $x^2 + 5x = \left(x + \frac{5}{2}\right)^2 - \frac{25}{4}$.

(d) $x^2 - x + 1$. Half of $-1$ is $-\frac{1}{2}$, and $\left(-\frac{1}{2}\right)^2 = \frac{1}{4}$. So $x^2 - x + 1 = \left(x - \frac{1}{2}\right)^2 + \frac{3}{4}$.

Check (b): $(x - 5)^2 - 22 = x^2 - 10x + 25 - 22 = x^2 - 10x + 3$.
:::

When $b$ is odd, the strips have the width $\frac{b}{2}$, which is not a whole number. The picture does not change (@fig:cs-odd). The corner is a square of side $\frac{5}{2}$ and area $\frac{25}{4} = 6\frac{1}{4}$, and six unit squares and a quarter of one fill it.

::: figure fig:cs-odd {fig=s15-cs-odd width=0.55}
Completing the square in $x^2 + 5x$. Two strips of $\frac{5}{2}$ by $x$ go on two sides of the square of side $x$. The corner has the side $\frac{5}{2}$ and the area $\frac{25}{4}$, so $x^2 + 5x + \frac{25}{4} = \left(x + \frac{5}{2}\right)^2$.
:::

## Back to al-Khwarizmi

Now we solve the equation of the opening with algebra. In $x^2 + 10x = 39$, half of 10 is 5, so we add $5^2 = 25$ to both sides:
$$ x^2 + 10x + 25 = 39 + 25, \quad\text{so}\quad (x + 5)^2 = 64. $$
By @prop:cs-shifted-square, $x + 5 = 8$ or $x + 5 = -8$. So $x = 3$ or $x = -13$.

Al-Khwarizmi gave only the positive solution $x = 3$. In his time a solution was a length or an amount of money, and negative numbers were not accepted. His own figure is a little different from ours [@oconnor1999a]. He cut the $10x$ into four strips of $\frac{10}{4} = 2\frac{1}{2}$ by $x$ and put one strip on each side of the square (@fig:cs-four-strips). Then four corners are missing, each of area $\left(2\frac{1}{2}\right)^2 = 6\frac{1}{4}$, so together 25. The completed square has the area $39 + 25 = 64$ and the side 8. Its side is also $x + 2\frac{1}{2} + 2\frac{1}{2} = x + 5$, so $x = 3$.

::: figure fig:cs-four-strips {fig=s15-cs-four-strips width=0.55}
The figure of al-Khwarizmi for $x^2 + 10x = 39$. A strip of $2\frac{1}{2}$ by $x$ lies on each side of the square. The four corners of $2\frac{1}{2}$ by $2\frac{1}{2}$ have the total area 25. The large square has the area $39 + 25 = 64$ and the side $x + 5 = 8$.
:::

The two figures give the same added area 25. In both, the added area is the square of half the coefficient of $x$: four corners of side $\frac{b}{4}$ have the area $4 \cdot \frac{b^2}{16} = \frac{b^2}{4}$.

::: pitfall pit:cs-one-side
When we complete the square in an equation, we must add the number to both sides. From $x^2 + 6x = 7$ the step $(x + 3)^2 = 7$ is false: the left side grew by 9, so the right side must grow by 9 too. The correct step is $(x + 3)^2 = 16$, which gives $x = 1$ or $x = -7$.
:::

::: pitfall pit:cs-half
The number in the bracket is half of $b$, not $b$. The square $(x + 6)^2 = x^2 + 12x + 36$ completes $x^2 + 12x$, not $x^2 + 6x$. And the added number is $\left(\frac{b}{2}\right)^2$, not $\frac{b}{2}$ or $b^2$. A check by expansion finds both errors.
:::

## Completing the square with a minus sign

When $b$ is negative, the picture cuts instead of adding. Take the square of side $x$, with $x > 3$, and look at $x^2 - 6x + 9 = (x - 3)^2$ (@fig:cs-minus). Cut a strip of width 3 from the right side and a strip of width 3 from the top. Each strip has the area $3x$. The two strips overlap in a corner of $3$ by $3$, so together they cover $3x + 3x - 9 = 6x - 9$. What is left is a square of side $x - 3$:
$$ (x - 3)^2 = x^2 - (6x - 9) = x^2 - 6x + 9. $$

::: figure fig:cs-minus {fig=s15-cs-minus width=0.55}
The square of side $x$ with two strips of width 3 removed. The strips overlap in a corner of $3$ by $3$, which is removed twice. So $(x - 3)^2 = x^2 - 6x + 9$: the $+9$ puts back the corner that was taken twice.
:::

The algebra of @thm:cs-complete covers this case with $b = -6$: $x^2 - 6x = (x - 3)^2 - 9$. With numbers, $x = 10$ gives $100 - 60 = 40$ on the left and $49 - 9 = 40$ on the right.

## Completing the square in other letters

The letter $x$ plays no special part. The theorem holds for any letter, and also for an expression in the place of $x$. Two uses of this follow.

::: example ex:cs-letters
(a) $t^2 - 3t = \left(t - \frac{3}{2}\right)^2 - \frac{9}{4}$.

(b) $x^2 + 4xy$. Treat $y$ as a number. Then $b = 4y$, half of it is $2y$, and $x^2 + 4xy = (x + 2y)^2 - 4y^2$.

(c) $x^4 + 6x^2 + 5$. Put $u = x^2$. Then $u^2 + 6u + 5 = (u + 3)^2 - 4$, so $x^4 + 6x^2 + 5 = \left(x^2 + 3\right)^2 - 4$.

(d) $4x^2 + 12x$. Here $4x^2 = (2x)^2$ and $12x = 6 \cdot (2x)$. Put $u = 2x$. Then $u^2 + 6u = (u + 3)^2 - 9$, so $4x^2 + 12x = (2x + 3)^2 - 9$.
:::

In (c) the completed square factors further, because $4 = 2^2$: $\left(x^2 + 3\right)^2 - 2^2 = \left(x^2 + 1\right)\left(x^2 + 5\right)$. Completing the square is sometimes a road to a factorization. @exr:cs-quartic uses this road for a polynomial that the methods of Chapter 5 do not factor.

::: check chk:cs-completing
1. Complete the square: (a) $x^2 + 12x$ (b) $x^2 - 4x + 7$ (c) $x^2 + 3x - 1$.
2. Which number must be added to $x^2 - 14x$ to give a perfect square? Write the square.
3. Solve $x^2 + 8x = 20$ by completing the square.
4. A student writes $x^2 - 6x = (x - 6)^2 - 36$. Find the error with a value of $x$.
:::
