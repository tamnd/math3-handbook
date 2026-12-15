---
title: "Vieta's formulas"
---

The equation $x^2 - 10x + 21 = 0$ has the roots 3 and 7, because $x^2 - 10x + 21 = (x - 3)(x - 7)$. The sum of the roots is $10$, the coefficient of $x$ with the other sign. Their product is $21$, the constant term. In this section we prove that every quadratic equation with real roots has this property.

## Two roots, counted correctly

By @thm:qf-discriminant, an equation $ax^2 + bx + c = 0$ with $a \ne 0$ and $D = b^2 - 4ac$ has two different roots when $D > 0$, one root when $D = 0$, and no root when $D < 0$. For a sum and a product we want two numbers in all cases with roots. So we make an agreement. When $D = 0$, the one root $-\frac{b}{2a}$ is a double root (@def:qf-double-root), and we count it twice: we say that the roots are $r = s = -\frac{b}{2a}$.

With this agreement, an equation with $D \ge 0$ always has two roots $r$ and $s$, and the quadratic formula gives both:
$$ r = \frac{-b + \sqrt{D}}{2a}, \qquad s = \frac{-b - \sqrt{D}}{2a}. $$
When $D = 0$ the two formulas give the same number.

## The formulas

::: theorem thm:vieta-formulas (Vieta's formulas)
Let $a \ne 0$, and let the equation $ax^2 + bx + c = 0$ have the discriminant $D = b^2 - 4ac \ge 0$ and the roots $r$ and $s$ (a double root counted twice). Then
$$ r + s = -\frac{b}{a}, \qquad rs = \frac{c}{a}. $$
:::

These are **Vieta's formulas**, after François Viète, a French lawyer of the sixteenth century. For an equation $x^2 + px + q = 0$ with the leading coefficient 1, they say: the sum of the roots is $-p$, and the product of the roots is $q$.

::: proof
Let $d = \sqrt{D}$. By the quadratic formula, $r = \frac{-b + d}{2a}$ and $s = \frac{-b - d}{2a}$. Then
$$ r + s = \frac{(-b + d) + (-b - d)}{2a} = \frac{-2b}{2a} = -\frac{b}{a}. $$
For the product we use the difference of two squares (@thm:sp-difference-squares):
$$ rs = \frac{(-b + d)(-b - d)}{4a^2} = \frac{b^2 - d^2}{4a^2} = \frac{b^2 - (b^2 - 4ac)}{4a^2} = \frac{4ac}{4a^2} = \frac{c}{a}. $$
Here $d^2 = D$ because $D \ge 0$.
:::

The proof uses the quadratic formula. A second proof uses only the fact that $r$ and $s$ are roots. It works when the roots are different.

::: proof (Second proof, for two different roots)
Let $r \ne s$. Both are roots, so
$$ ar^2 + br + c = 0 \quad \text{and} \quad as^2 + bs + c = 0. $$
Subtract the second equation from the first: $a(r^2 - s^2) + b(r - s) = 0$, so $(r - s)\big(a(r + s) + b\big) = 0$. The factor $r - s$ is not 0, so $a(r + s) + b = 0$ by the zero-product property (@thm:zp-zero-product). This gives $r + s = -\frac{b}{a}$. Now $b = -a(r + s)$, and the first equation becomes
$$ c = -ar^2 - br = -ar^2 + a(r + s)r = ars. $$
So $rs = \frac{c}{a}$.
:::

::: example ex:vieta-check
The equation $2x^2 - 7x + 3 = 0$ has $D = 49 - 24 = 25$, and its roots are $\frac{7 \pm 5}{4}$, that is, $3$ and $\frac12$. Vieta's formulas predict the sum $-\frac{-7}{2} = \frac72$ and the product $\frac32$. Indeed $3 + \frac12 = \frac72$ and $3 \cdot \frac12 = \frac32$.
:::

The roots of $x^2 - 10x + 21 = 0$ show the formulas in the graph (@fig:vieta-parabola). The axis of the parabola $y = x^2 - 10x + 21$ is halfway between the roots (@prop:par-factored-axis), at $x = \frac{r + s}{2} = 5$, half of the sum. The vertex is at the height $21 - 25 = -4$.

::: figure fig:vieta-parabola {fig=s15-vieta-parabola width=0.8}
The parabola $y = x^2 - 10x + 21$ meets the $x$-axis at the roots 3 and 7. Its axis $x = 5$ is at half the sum of the roots, and each root is 2 from the axis.
:::

::: pitfall pit:vieta-no-roots (Formulas without roots)
Vieta's formulas need real roots. The equation $x^2 + x + 1 = 0$ has $D = 1 - 4 = -3 < 0$, so it has no roots. The numbers $-1$ and $1$ are not "the sum and the product of its roots". Compute the discriminant before you use the formulas.
:::

## The factored form

Chapter 6 built an equation from given roots (@prop:zp-given-roots). Now we go the other way and factor a polynomial from its roots.

::: theorem thm:vieta-factor (Factoring with the roots)
Let $a \ne 0$ and $D = b^2 - 4ac \ge 0$, and let $r$ and $s$ be the roots of $ax^2 + bx + c = 0$ (a double root counted twice). Then for every number $x$
$$ ax^2 + bx + c = a(x - r)(x - s). $$
:::

::: proof
By @thm:vieta-formulas, $b = -a(r + s)$ and $c = ars$. So
$$ ax^2 + bx + c = ax^2 - a(r + s)x + ars = a\big(x^2 - (r + s)x + rs\big) = a(x - r)(x - s). $$
The last step is the expansion $(x - r)(x - s) = x^2 - rx - sx + rs$.
:::

The theorem turns every quadratic polynomial with $D \ge 0$ into a product of linear factors, also when the roots are not whole numbers.

::: example ex:vieta-factor
(a) Factor $6x^2 - x - 15$. Here $D = 1 + 360 = 361 = 19^2$, and the roots are $\frac{1 \pm 19}{12}$, that is, $\frac53$ and $-\frac32$. By @thm:vieta-factor,
$$ 6x^2 - x - 15 = 6\left(x - \frac53\right)\left(x + \frac32\right) = 3\left(x - \frac53\right) \cdot 2\left(x + \frac32\right) = (3x - 5)(2x + 3). $$
(b) Factor $x^2 - 4x + 1$. The reduced discriminant is $D' = 4 - 1 = 3$, and the roots are $2 \pm \sqrt3$. So $x^2 - 4x + 1 = (x - 2 - \sqrt3)(x - 2 + \sqrt3)$.
:::

When $D < 0$, a factored form with real numbers is impossible. Suppose $ax^2 + bx + c = a(x - r)(x - s)$ for real numbers $r$ and $s$. Then $x = r$ makes the right side 0, so $r$ is a root. But for $D < 0$ there is no root. So, for example, $x^2 + x + 1$ is not a product of two linear factors with real coefficients.

::: example ex:vieta-other-root
The number $-2$ is a root of $3x^2 + 5x - 2 = 0$, because $12 - 10 - 2 = 0$. Find the other root without the formula.

The product of the roots is $\frac{c}{a} = -\frac23$. So the other root is $s = -\frac23 \div (-2) = \frac13$. Check with the sum: $-2 + \frac13 = -\frac53 = -\frac{b}{a}$.
:::

::: check chk:vieta-formulas
1. Find the sum and the product of the roots, after you check the discriminant: (a) $x^2 - 9x + 14 = 0$ (b) $4x^2 + 4x - 3 = 0$ (c) $x^2 - 2x + 5 = 0$.
2. The number 5 is a root of $x^2 - 3x - 10 = 0$. Find the other root with Vieta's formulas.
3. Factor $2x^2 - 3x - 2$ with its roots.
4. Show that $x^2 - 6x + 7 = (x - 3 - \sqrt2)(x - 3 + \sqrt2)$.
:::
