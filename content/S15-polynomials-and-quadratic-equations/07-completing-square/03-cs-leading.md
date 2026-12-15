---
title: When the leading coefficient is not 1
---

The theorem of Section 2 starts with $x^2$. Many polynomials start with $2x^2$ or $-x^2$ or $\frac{1}{2}x^2$. Can we complete the square in $2x^2 + 12x + 5$?

## Take out the leading coefficient

The idea is to take the leading coefficient out of the first two terms. Then the bracket starts with $x^2$, and Section 2 applies:
$$ 2x^2 + 12x + 5 = 2\left(x^2 + 6x\right) + 5. $$
Complete the square in the bracket: $x^2 + 6x = (x + 3)^2 - 9$. So
$$ 2x^2 + 12x + 5 = 2\left[(x + 3)^2 - 9\right] + 5 = 2(x + 3)^2 - 18 + 5 = 2(x + 3)^2 - 13. $$
Take care with the number that comes out of the bracket. The $-9$ inside the bracket is multiplied by 2, so it is $-18$ outside. @fig:cs-two-squares shows this step with areas.

::: figure fig:cs-two-squares {fig=s15-cs-two-squares width=0.85}
The area $2x^2 + 12x$ as two copies of $x^2 + 6x$. Each copy has a square of side $x$ and two strips of $3$ by $x$, with an empty corner of $3$ by $3$. Two full squares of side $x + 3$ need $2 \cdot 9 = 18$ more, so $2x^2 + 12x = 2(x + 3)^2 - 18$.
:::

In the figure, the area $2x^2 + 12x$ is two copies of $x^2 + 6x$. Each copy lacks a corner of 9 to be a full square of side $x + 3$. So two corners are missing, of area 18 together.

## The general form

The same steps work for every quadratic polynomial. Let $a \ne 0$. Take $a$ out of the first two terms:
$$ ax^2 + bx + c = a\left(x^2 + \frac{b}{a}x\right) + c. $$
Half of $\frac{b}{a}$ is $\frac{b}{2a}$. Complete the square in the bracket, and multiply out. The result is the next proposition.

::: proposition prop:cs-general-form (The completed square of $ax^2 + bx + c$)
Let $a$, $b$ and $c$ be numbers with $a \ne 0$. Put
$$ h = -\frac{b}{2a} \quad\text{and}\quad k = c - \frac{b^2}{4a}. $$
Then for every number $x$,
$$ ax^2 + bx + c = a(x - h)^2 + k. $$ {#eq:cs-general}
:::

::: proof
| Step | Reason |
|---|---|
| $ax^2 + bx + c = a\left(x^2 + \frac{b}{a}x\right) + c$ | distributive law, $a \cdot \frac{b}{a} = b$ as $a \ne 0$ |
| $= a\left[\left(x + \frac{b}{2a}\right)^2 - \frac{b^2}{4a^2}\right] + c$ | @thm:cs-complete with $\frac{b}{a}$ in the place of $b$ |
| $= a\left(x + \frac{b}{2a}\right)^2 - \frac{b^2}{4a} + c$ | distributive law, $a \cdot \frac{b^2}{4a^2} = \frac{b^2}{4a}$ |
| $= a(x - h)^2 + k$ | $x + \frac{b}{2a} = x - h$ and $c - \frac{b^2}{4a} = k$ |
:::

We call $a(x - h)^2 + k$ the *completed square form* of $ax^2 + bx + c$. We write the bracket as $x - h$ and not $x + h$, because then $h$ is the number where the bracket is 0. Chapter 9 uses this form to draw graphs. There it gets the name vertex form.

The number $k$ has a second form that will matter in Chapter 8:
$$ k = c - \frac{b^2}{4a} = \frac{4ac - b^2}{4a} = -\frac{b^2 - 4ac}{4a}. $$
The number $b^2 - 4ac$ appears again and again in the rest of this volume.

::: example ex:cs-general
(a) $3x^2 - 12x + 7 = 3\left(x^2 - 4x\right) + 7 = 3\left[(x - 2)^2 - 4\right] + 7 = 3(x - 2)^2 - 5$.

(b) $-x^2 + 4x + 1 = -\left(x^2 - 4x\right) + 1 = -\left[(x - 2)^2 - 4\right] + 1 = -(x - 2)^2 + 5$.

(c) $2x^2 + 3x - 2 = 2\left(x^2 + \frac{3}{2}x\right) - 2 = 2\left[\left(x + \frac{3}{4}\right)^2 - \frac{9}{16}\right] - 2 = 2\left(x + \frac{3}{4}\right)^2 - \frac{25}{8}$.

Check (c) with the formulas of @prop:cs-general-form: $h = -\frac{3}{4}$ and $k = -2 - \frac{9}{8} = -\frac{25}{8}$.
:::

In (b) the leading coefficient is $-1$. The minus sign in front of the bracket changes the sign of every term inside, so $-\left[(x - 2)^2 - 4\right] = -(x - 2)^2 + 4$.

::: pitfall pit:cs-forget-a
After we take $a$ out, the number $\left(\frac{b}{2a}\right)^2$ that we subtract inside the bracket is multiplied by $a$ outside. In (a), $3\left[(x - 2)^2 - 4\right] + 7$ is $3(x - 2)^2 - 12 + 7$, not $3(x - 2)^2 - 4 + 7$. The test $x = 0$ finds the error: the polynomial gives 7, and the wrong form gives $3 \cdot 4 + 3 = 15$.
:::

## The form is unique

Could two different students find two different completed square forms of the same polynomial, both correct? No. The numbers $h$ and $k$ are fixed by the polynomial.

::: proposition prop:cs-unique (The completed square form is unique)
Let $a \ne 0$. If $a(x - h)^2 + k = a(x - h')^2 + k'$ for every number $x$, then $h = h'$ and $k = k'$.
:::

::: proof
Put $x = h$ in the equality. The left side is $a \cdot 0 + k = k$, so
$$ k = a(h - h')^2 + k'. $$
Put $x = h'$. The right side is $k'$, so
$$ a(h' - h)^2 + k = k'. $$
Add the two equalities. Since $(h' - h)^2 = (h - h')^2$, this gives $k + k' = 2a(h - h')^2 + k + k'$, so $2a(h - h')^2 = 0$. As $a \ne 0$, the zero-product property gives $(h - h')^2 = 0$, so $h = h'$. Then the first equality gives $k = k'$.
:::

So the completed square form is a property of the polynomial, and not of the way we compute it. Any method that ends in the form $a(x - h)^2 + k$ ends with the same $h$ and $k$ as @prop:cs-general-form.

## Dividing by a in an equation

In an equation we have one more choice. Since $a \ne 0$, we may divide both sides by $a$ and get an equation that starts with $x^2$. For example,
$$ 2x^2 + 12x + 5 = 0 \quad\text{and}\quad x^2 + 6x + \frac{5}{2} = 0 $$
have the same solutions, because each comes from the other when both sides are multiplied or divided by 2.

::: pitfall pit:cs-divide-expression
Divide by $a$ only in an equation, never in an expression. The polynomials $2x^2 + 12x + 5$ and $x^2 + 6x + \frac{5}{2}$ are not equal: at $x = 0$ the first is 5 and the second is $\frac{5}{2}$. The equations with 0 on the right side have the same solutions, but the expressions have different values.
:::

::: check chk:cs-leading
1. Write in the form $a(x - h)^2 + k$: (a) $2x^2 + 8x + 1$ (b) $-x^2 + 6x$ (c) $3x^2 - 3x + 1$.
2. Use @prop:cs-general-form to find $h$ and $k$ for $5x^2 - 20x + 23$.
3. A student finds $2x^2 - 4x + 5 = 2(x - 1)^2 + 4$. Test with $x = 0$, and correct the error.
4. For which number $c$ is $4x^2 + 12x + c$ equal to $4\left(x + \frac{3}{2}\right)^2$?
:::
