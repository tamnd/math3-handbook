---
title: "The correlation coefficient"
---

We want one number for the direction and the strength of a linear association. It should not depend on the units of $x$ and $y$, and it should not depend on the drawing. Chapter 5 gave us a tool without units: the z-score.

## Products of z-scores

Draw a vertical line through $\bar{x}$ and a horizontal line through $\bar{y}$, as in @fig:crr-quadrants. They cross at the point of the means $(\bar{x}, \bar{y})$, and they cut the plot into four parts.

::: figure fig:crr-quadrants {fig=s22-crr-quadrants width=0.6}
The drinks data with the lines $x = \bar{x}$ and $y = \bar{y}$ through the point of the means. In the parts marked $+$, both z-scores have the same sign and their product is positive. Here 10 of the 12 points lie in these parts.
:::

Let $z_{x,i}$ be the z-score of $x_i$ in the list of the $x$-values, and $z_{y,i}$ the z-score of $y_i$ in the list of the $y$-values. A point in the upper right part has two positive z-scores. A point in the lower left part has two negative z-scores. In both cases the product $z_{x,i} z_{y,i}$ is positive. In the two other parts the z-scores have opposite signs, and the product is negative.

When the association is positive, most points lie in the upper right and lower left parts, and most products are positive. When it is negative, most products are negative. When there is no association, the points spread over all four parts, and the positive and the negative products cancel. So the mean of the products measures the association.

::: definition def:crr-r (Correlation coefficient)
Let $(x_1, y_1), \dots, (x_n, y_n)$ be pairs of values with $\sigma_x > 0$ and $\sigma_y > 0$. The **correlation coefficient** of the pairs is the mean of the products of their z-scores:
$$ r = \frac{1}{n} \sum_{i=1}^{n} z_{x,i} \, z_{y,i} = \frac{1}{n} \sum_{i=1}^{n} \frac{x_i - \bar{x}}{\sigma_x} \cdot \frac{y_i - \bar{y}}{\sigma_y} . $$
:::

We often say "the correlation" for short. A z-score has no unit, so $r$ has no unit either. When all the $x$-values are equal, $\sigma_x = 0$ and the pairs have no correlation coefficient. The plot is then a vertical line of points, and $x$ cannot tell us anything about $y$.

A point far from the point of the means in both directions gives a large product. A point near one of the two lines gives a product near 0, whatever its other coordinate. So the points far out in both directions count most.

## A small example

::: example ex:crr-study (Hours of study and scores)
Five pupils give the hours they studied for a test and their scores, in invented numbers. Find $r$.

| Pupil | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| Hours $x$ | 1 | 2 | 3 | 4 | 5 |
| Score $y$ | 50 | 55 | 65 | 60 | 70 |

The means are $\bar{x} = 3$ and $\bar{y} = 300 / 5 = 60$. The deviations of $x$ are $-2, -1, 0, 1, 2$, with the squares adding up to 10, so $\sigma_x = \sqrt{10 / 5} = \sqrt{2}$. The deviations of $y$ are $-10, -5, 5, 0, 10$, with the squares adding up to 250, so $\sigma_y = \sqrt{250 / 5} = 5\sqrt{2}$.

The z-scores of $x$ are $\frac{-2}{\sqrt{2}}, \frac{-1}{\sqrt{2}}, 0, \frac{1}{\sqrt{2}}, \frac{2}{\sqrt{2}}$. The z-scores of $y$ are the deviations divided by $5\sqrt{2}$: $\frac{-2}{\sqrt{2}}, \frac{-1}{\sqrt{2}}, \frac{1}{\sqrt{2}}, 0, \frac{2}{\sqrt{2}}$. The products are $2, \frac{1}{2}, 0, 0, 2$, with the sum 4.5. So
$$ r = \frac{4.5}{5} = 0.9 . $$
The pupils who studied more tended to score higher, and the five points lie close to a rising line.
:::

For the 12 days of @fig:crr-opening, the same work gives $\bar{x} = 28.5$ degrees, $\sigma_x = 3.73$ degrees, $\bar{y} = 139.3$ drinks and $\sigma_y = 28.0$ drinks. The mean of the 12 products is $r = 0.966$.

## A formula for hand computation

The definition needs every z-score. With a calculator, a second formula is often shorter. It uses only the sums of $x_i$, $y_i$ and $x_i y_i$.

::: proposition prop:crr-formula (A second formula for r)
For pairs with $\sigma_x > 0$ and $\sigma_y > 0$,
$$ r = \frac{\frac{1}{n} \sum_{i=1}^{n} (x_i - \bar{x})(y_i - \bar{y})}{\sigma_x \sigma_y} = \frac{\frac{1}{n} \sum_{i=1}^{n} x_i y_i - \bar{x}\bar{y}}{\sigma_x \sigma_y} . $$
:::

::: proof
The first form follows from the definition by @prop:sig-factor: the factor $\frac{1}{\sigma_x \sigma_y}$ is the same in each term of the sum, so it comes out of the sum.

For the second form, multiply out each term: $(x_i - \bar{x})(y_i - \bar{y}) = x_i y_i - \bar{x} y_i - \bar{y} x_i + \bar{x}\bar{y}$. By @prop:sig-add, @prop:sig-factor and @prop:sig-constant,
$$ \sum_{i=1}^{n} (x_i - \bar{x})(y_i - \bar{y}) = \sum_{i=1}^{n} x_i y_i - \bar{x} \sum_{i=1}^{n} y_i - \bar{y} \sum_{i=1}^{n} x_i + n\bar{x}\bar{y} . $$
The sums of the $y_i$ and of the $x_i$ are $n\bar{y}$ and $n\bar{x}$. So the right side is $\sum x_i y_i - n\bar{x}\bar{y} - n\bar{x}\bar{y} + n\bar{x}\bar{y} = \sum x_i y_i - n\bar{x}\bar{y}$. Divide by $n$.
:::

::: example ex:crr-study-again (The study data again)
In @ex:crr-study, the products $x_i y_i$ are 50, 110, 195, 240 and 350, with the sum 945. So $\frac{1}{n} \sum x_i y_i = 189$ and $\bar{x}\bar{y} = 3 \cdot 60 = 180$. Also $\sigma_x \sigma_y = \sqrt{2} \cdot 5\sqrt{2} = 10$. By @prop:crr-formula, $r = \frac{189 - 180}{10} = 0.9$, as before.
:::

::: pitfall pit:crr-rounding (Rounding in the second formula)
In the second formula, the two numbers $\frac{1}{n} \sum x_i y_i$ and $\bar{x}\bar{y}$ are often large and close to each other. If we round them first, their difference can lose most of its digits. Keep all the digits until the end, or use the first form with the deviations.
:::

::: remark rem:crr-other-divisor
Many books and calculators use the divisor $n - 1$ for the standard deviations and for the sum of the products. The two changes cancel in the quotient, so they give the same $r$.
:::

::: check chk:crr-coefficient
Find the correlation coefficient of the four pairs $(1, 4)$, $(3, 2)$, $(5, 3)$, $(7, 1)$.
:::
