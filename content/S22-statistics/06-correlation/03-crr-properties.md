---
title: "Properties of r"
---

The examples so far gave $r = 0.9$ and $r = 0.966$, both less than 1. We now prove that $r$ always lies between $-1$ and 1, and that the ends belong to points on a line. Then we show that $r$ does not depend on the units.

## The range of r

::: theorem thm:crr-range (r lies between -1 and 1)
For pairs with $\sigma_x > 0$ and $\sigma_y > 0$,
$$ -1 \le r \le 1 . $$
:::

::: proof
Write $u_i = z_{x,i}$ and $v_i = z_{y,i}$. By @prop:zsc-mean-sd, each list of z-scores has the mean 0 and the standard deviation 1. So the mean of its squares is 1:
$$ \sum_{i=1}^{n} u_i^2 = n , \qquad \sum_{i=1}^{n} v_i^2 = n . $$
By the definition of $r$, $\sum u_i v_i = nr$.

A sum of squares is never negative. Multiply out the squares and use @prop:sig-add and @prop:sig-factor:
$$ 0 \le \sum_{i=1}^{n} (u_i + v_i)^2 = \sum u_i^2 + 2\sum u_i v_i + \sum v_i^2 = n + 2nr + n = 2n(1 + r) . $$
So $1 + r \ge 0$, that is $r \ge -1$. In the same way,
$$ 0 \le \sum_{i=1}^{n} (u_i - v_i)^2 = n - 2nr + n = 2n(1 - r) , $$
so $r \le 1$.
:::

The proof gives more than the two bounds. The mean of the squared differences of the z-scores is $\frac{1}{n} \sum (u_i - v_i)^2 = 2(1 - r)$. When $r$ is close to 1, each point has two z-scores that are close to each other. When $r$ is close to $-1$, the sums $u_i + v_i$ are close to 0.

## The ends: points on a line

::: theorem thm:crr-line (r = 1 or r = -1 exactly for points on a line)
Let the pairs have $\sigma_x > 0$ and $\sigma_y > 0$.

1. $r = 1$ exactly when all the points lie on one line with a positive slope.
2. $r = -1$ exactly when all the points lie on one line with a negative slope.
:::

::: proof
1. Suppose $r = 1$. By the proof of @thm:crr-range, $\sum (u_i - v_i)^2 = 2n(1 - r) = 0$. A sum of squares is 0 only when each square is 0, so $v_i = u_i$ for each $i$. That is,
$$ \frac{y_i - \bar{y}}{\sigma_y} = \frac{x_i - \bar{x}}{\sigma_x} , \qquad y_i = \bar{y} + \frac{\sigma_y}{\sigma_x} (x_i - \bar{x}) . $$
So every point $(x_i, y_i)$ lies on the line $y = \bar{y} + \frac{\sigma_y}{\sigma_x}(x - \bar{x})$, with the positive slope $\frac{\sigma_y}{\sigma_x}$.

Now suppose that every point lies on a line $y = ax + b$ with $a > 0$. Then $y_i = a x_i + b$ for each $i$. By @prop:zsc-change, the z-score of $y_i$ is the z-score of $x_i$, so $v_i = u_i$. Then $r = \frac{1}{n} \sum u_i^2 = 1$ by @prop:zsc-mean-sd.

2. The same proof with $\sum (u_i + v_i)^2 = 2n(1 + r)$ gives $v_i = -u_i$ and the line $y = \bar{y} - \frac{\sigma_y}{\sigma_x}(x - \bar{x})$. Conversely, a line with $a < 0$ gives $v_i = -u_i$ by @prop:zsc-change, and then $r = -1$.
:::

Points on a horizontal line have $\sigma_y = 0$, so they have no $r$ at all. Between the ends, a value of $r$ near 1 or near $-1$ says that the points lie close to a line, as in panel (d) of @fig:crr-strength.

::: pitfall pit:crr-percent (r is not a percent of points)
The value $r = 0.5$ does not mean that half of the points lie on a line, or that the association is "half as strong" as one with $r = 1$. Compare the panels of @fig:crr-strength: the cloud with $r = 0.5$ is wide, and the cloud with $r = 0.95$ is narrow. Chapter 7 gives a better reading of $r$ through $r^2$.
:::

## Changes of units

A shop in another country may record the temperature in degrees Fahrenheit and the sales in hundreds of drinks. The plot gets new scales, but the points keep their places relative to each other. The correlation should not change, and it does not.

::: proposition prop:crr-units (r after changes of units)
Let $a \ne 0$, $b$, $c \ne 0$ and $d$ be numbers, and let $x_i' = a x_i + b$ and $y_i' = c y_i + d$. If $a$ and $c$ have the same sign, the new pairs $(x_i', y_i')$ have the same correlation coefficient $r$ as the old pairs. If $a$ and $c$ have opposite signs, the new correlation coefficient is $-r$.
:::

::: proof
By @prop:zsc-change, the z-score of $x_i'$ is $\frac{a}{|a|} z_{x,i}$, and the z-score of $y_i'$ is $\frac{c}{|c|} z_{y,i}$. Each product of z-scores gets the factor $\frac{a}{|a|} \cdot \frac{c}{|c|}$, which is 1 when $a$ and $c$ have the same sign and $-1$ otherwise. By @prop:sig-factor, the mean of the products gets the same factor.
:::

::: example ex:crr-units (The drinks in other units)
In degrees Fahrenheit, $x' = 1.8x + 32$. In hundreds of drinks, $y' = \frac{1}{100} y$. Both factors are positive, so the 12 days still have $r = 0.966$. If we count the degrees below 40 instead, so that $x' = 40 - x$, the factor is $-1$ and $r$ becomes $-0.966$.
:::

## Swapping the roles

::: proposition prop:crr-swap (r does not depend on the order of x and y)
The pairs $(x_i, y_i)$ and the swapped pairs $(y_i, x_i)$ have the same correlation coefficient.
:::

::: proof
Swapping the two variables swaps the two factors in each product $z_{x,i} z_{y,i}$. A product does not depend on the order of its factors, so the mean of the products stays the same.
:::

So $r$ measures the association, not a prediction in one direction. Chapter 7 shows that the best line for predicting $y$ from $x$ is not the best line for predicting $x$ from $y$, although both use the same $r$.

::: pitfall pit:crr-slope (r is not the slope)
The correlation does not give the steepness of the cloud. For the drinks, $r = 0.966$, but the trend line rises by about 7.2 drinks for each degree. In hundreds of drinks, it rises by 0.072, and $r$ is still 0.966. A cloud with a gentle slope can have $r$ close to 1, and a steep cloud can have a small $r$. Chapter 7 proves that the slope of the best line is $r \frac{\sigma_y}{\sigma_x}$.
:::

::: check chk:crr-properties
The heights $x$ (in cm) and the masses $y$ (in kg) of a class have $r = 0.6$. What is $r$ in each case? (a) The heights are in metres and the masses in grams. (b) The heights are in centimetres, and each mass is replaced by $100 - y$. (c) The masses are across and the heights are up.
:::
