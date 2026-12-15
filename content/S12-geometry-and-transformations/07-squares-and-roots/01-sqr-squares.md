---
title: Squares
---

The square of a number $x$ is $x^2 = x \cdot x$, the power of $x$ with the exponent 2. The name comes from geometry. A square with the side $s$ has the area $s \cdot s = s^2$. @fig:sqr-area shows the squares with the sides 1 to 5, cut into unit squares. A square of side 4 is 4 rows of 4 unit squares, so its area is $4^2 = 16$.

::: figure fig:sqr-area {fig=s12-sqr-area width=0.85}
The squares with the sides 1, 2, 3, 4 and 5. A square of side $n$ is $n$ rows of $n$ unit squares, so its area is $n^2$.
:::

The squares of the whole numbers are the square numbers $0, 1, 4, 9, 16, 25, 36$ and so on. You use them in each section of this chapter, so it helps to know them. The table gives the squares from $11^2$ to $20^2$.

| $n$ | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $n^2$ | 121 | 144 | 169 | 196 | 225 | 256 | 289 | 324 | 361 | 400 |

Two facts make the table longer at no cost. First, $(10n)^2 = 100\, n^2$, so $30^2 = 900$ and $120^2 = 14\,400$. Second, $\left(\frac{n}{10}\right)^2 = \frac{n^2}{100}$, so $1.3^2 = 1.69$ and $0.7^2 = 0.49$. When a number gets one more zero, its square gets two more zeros.

## Squares of negative numbers

A negative number also has a square. By the rule of signs, the product of two negative numbers is positive, so $(-3)^2 = (-3) \cdot (-3) = 9$. Take care with brackets: $-3^2$ means $-(3^2) = -9$, because the power comes before the minus sign.

::: proposition prop:sqr-square-nonneg (No square is negative)
For every number $x$, $x^2 \ge 0$. Also $x^2 = 0$ only for $x = 0$.
:::

::: proof
If $x > 0$, then $x \cdot x$ is a product of two positive numbers, so it is positive. If $x < 0$, then $x \cdot x$ is a product of two negative numbers, so it is positive too. If $x = 0$, then $x^2 = 0 \cdot 0 = 0$.
:::

A number and its opposite have the same square, because $(-x)^2 = (-x) \cdot (-x) = x \cdot x = x^2$. @fig:sqr-negative shows squaring as arrows from one number line to another. The arrows from $-3$ and from $3$ end at the same point, 9.

::: figure fig:sqr-negative {fig=s12-sqr-negative width=0.85}
Each number $x$ on the top line goes to its square $x^2$ on the bottom line. The arrows from $-3$ and $3$ end at 9, and the arrows from $-2$ and $2$ end at 4. No arrow ends to the left of 0.
:::

## Squares of fractions and decimals

To square a fraction, square the top and the bottom: $\left(\frac{p}{q}\right)^2 = \frac{p}{q} \cdot \frac{p}{q} = \frac{p^2}{q^2}$. @fig:sqr-fraction shows this with areas. In (a), a unit square is cut into 3 rows of 3 equal parts. The square with the side $\frac{2}{3}$ covers 2 rows of 2 parts, which is 4 of the 9 parts. So $\left(\frac{2}{3}\right)^2 = \frac{4}{9}$.

::: figure fig:sqr-fraction {fig=s12-sqr-fraction width=0.7}
(a) The square of side $\frac{2}{3}$ covers 4 of the 9 parts of the unit square. (b) The square of side $0.3$ covers 9 of the 100 parts of the unit square.
:::

A decimal is a fraction with the bottom 10, 100 or 1000. In @fig:sqr-fraction (b), the side is $0.3 = \frac{3}{10}$, so the area is $\frac{9}{100} = 0.09$. The square has twice as many decimal places as the number.

::: example ex:sqr-squares (Squares of fractions and decimals)
$$
\left(\frac{3}{4}\right)^2 = \frac{9}{16}, \qquad \left(-\frac{5}{2}\right)^2 = \frac{25}{4}, \qquad 0.4^2 = 0.16, \qquad 1.2^2 = 1.44, \qquad 0.05^2 = 0.0025.
$$
:::

::: pitfall pit:sqr-decimal (The square of 0.3 is not 0.9)
Learners often write $0.3^2 = 0.9$. But $0.9$ is $3 \cdot 0.3$, not $0.3 \cdot 0.3$. @fig:sqr-fraction (b) shows that the square of side $0.3$ covers only 9 small parts of 100. For a number between 0 and 1, the square is smaller than the number.
:::

The last sentence of the pitfall is true for every number $x$ with $0 < x < 1$. Multiply both sides of $x < 1$ by the positive number $x$. You get $x \cdot x < x \cdot 1$, that is $x^2 < x$. For $x > 1$, the same step gives $x^2 > x$.

## A bigger number has a bigger square

For numbers that are 0 or positive, the order of the squares is the order of the numbers. This fact is the base of the whole chapter.

::: proposition prop:sqr-order (Squares keep the order)
Let $0 \le x < y$. Then $x^2 < y^2$.
:::

@fig:sqr-bigger shows the reason. The square of side $y$ contains the square of side $x$, and a strip is left over. The strip has an area that is more than 0. The proof says the same thing in numbers.

::: figure fig:sqr-bigger {fig=s12-sqr-bigger width=0.4}
The square of side $y$ is the square of side $x$ and a strip, so $y^2$ is more than $x^2$.
:::

::: proof
Multiply both sides of $x < y$ by the number $x \ge 0$. You get $x \cdot x \le x \cdot y$. The sign is $\le$ and not $<$, because $x$ can be 0. Next, $y > 0$, because $y > x \ge 0$. Multiply both sides of $x < y$ by $y$. You get $x \cdot y < y \cdot y$. Put the two results together:
$$
x^2 = x \cdot x \le x \cdot y < y \cdot y = y^2.
$$
So $x^2 < y^2$.
:::

The condition $0 \le x$ is necessary. For $x = -5$ and $y = 2$, we have $x < y$, but $x^2 = 25$ is more than $y^2 = 4$.

::: check chk:sqr-squares
1. Compute $(-6)^2$, $-6^2$, $\left(\frac{2}{5}\right)^2$ and $0.6^2$.
2. Which two numbers have the square 64?
3. Is $0.1^2$ more or less than $0.1$? Explain without a calculator.
4. Without computing, say which is bigger: $3.9^2$ or $4.1^2$. Which result of this section did you use?
:::
