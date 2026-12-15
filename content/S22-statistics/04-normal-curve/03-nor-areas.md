---
title: "Areas under the standard normal curve"
---

An area under a density curve is a proportion. For the standard normal curve there is no formula for these areas with the functions of school, so we read them from a table. One table of areas to the left is enough, because the symmetry of the curve gives all other areas from it.

## The function $\Phi$

::: definition def:nor-cdf (The area to the left)
For a real number $z$, the number $\Phi(z)$ is the area under the standard normal curve to the left of $z$. The table of the values of $\Phi$ is the **standard normal table**. The letter $\Phi$ is the capital Greek letter phi.
:::

@fig:nor-areas (a) shows $\Phi(1)$ as a shaded area. By @prop:nor-point it does not matter whether the point $z$ itself belongs to the region. The table below gives $\Phi(z)$ for $z$ from 0 to 2.9 in steps of 0.1. A computer computed these values. Calculators and spreadsheets give $\Phi(z)$ for any $z$, often under the name "normal distribution" with the mean 0 and the standard deviation 1.

| $z$ | $\Phi(z)$ | $z$ | $\Phi(z)$ | $z$ | $\Phi(z)$ |
| --- | --- | --- | --- | --- | --- |
| 0.0 | 0.5000 | 1.0 | 0.8413 | 2.0 | 0.9772 |
| 0.1 | 0.5398 | 1.1 | 0.8643 | 2.1 | 0.9821 |
| 0.2 | 0.5793 | 1.2 | 0.8849 | 2.2 | 0.9861 |
| 0.3 | 0.6179 | 1.3 | 0.9032 | 2.3 | 0.9893 |
| 0.4 | 0.6554 | 1.4 | 0.9192 | 2.4 | 0.9918 |
| 0.5 | 0.6915 | 1.5 | 0.9332 | 2.5 | 0.9938 |
| 0.6 | 0.7257 | 1.6 | 0.9452 | 2.6 | 0.9953 |
| 0.7 | 0.7580 | 1.7 | 0.9554 | 2.7 | 0.9965 |
| 0.8 | 0.7881 | 1.8 | 0.9641 | 2.8 | 0.9974 |
| 0.9 | 0.8159 | 1.9 | 0.9713 | 2.9 | 0.9981 |

Three more values are used often: $\Phi(1.645) = 0.9500$, $\Phi(1.96) = 0.9750$ and $\Phi(3) = 0.9987$.

::: figure fig:nor-areas {fig=s22-nor-areas width=0.95}
(a) The area $\Phi(1) = 0.8413$ to the left of $z = 1$. (b) The area to the left of $-1$ and the area to the right of $1$ are mirror images, so both are $1 - \Phi(1) = 0.1587$.
:::

## The rules for areas

The table has no negative values of $z$. We do not need them.

::: proposition prop:nor-rules (Rules for areas)
Let $z$ be a real number and $a < b$. Then:

1. the area to the right of $z$ is $1 - \Phi(z)$;
2. the area between $a$ and $b$ is $\Phi(b) - \Phi(a)$;
3. $\Phi(-z) = 1 - \Phi(z)$, and $\Phi(0) = \frac12$;
4. for $z > 0$, the area between $-z$ and $z$ is $2\Phi(z) - 1$.
:::

::: proof
We use the total area 1 of @rem:nor-area-one, and the fact that a line has the area 0 (@prop:nor-point).

1. The vertical line at $z$ cuts the region under the curve into the part to the left of $z$ and the part to the right. Their areas add up to 1. So the area to the right is $1 - \Phi(z)$.

2. The region to the left of $b$ is made of the region to the left of $a$ and the region between $a$ and $b$. So $\Phi(b) = \Phi(a) + (\text{area between } a \text{ and } b)$.

3. The mirror in the $y$-axis sends the point $(x, y)$ to $(-x, y)$. By @thm:nor-shape, part 2, it sends the curve onto itself. It sends the region under the curve to the left of $-z$ onto the region under the curve to the right of $z$. A mirror keeps areas, so $\Phi(-z)$ is the area to the right of $z$, which is $1 - \Phi(z)$ by part 1. For $z = 0$ this says $\Phi(0) = 1 - \Phi(0)$, so $\Phi(0) = \frac12$.

4. By parts 2 and 3, the area is $\Phi(z) - \Phi(-z) = \Phi(z) - \big(1 - \Phi(z)\big) = 2\Phi(z) - 1$.
:::

The value $\Phi(0) = \frac12$ says again that 0 is the median of the curve. As $z$ grows, the region to the left of $z$ grows, so $\Phi$ is increasing. Its values lie between 0 and 1.

::: example ex:nor-areas (Four areas)
(a) The area to the left of $1.3$ is $\Phi(1.3) = 0.9032$.

(b) The area to the right of $0.8$ is $1 - \Phi(0.8) = 1 - 0.7881 = 0.2119$.

(c) The area to the left of $-1.5$ is $\Phi(-1.5) = 1 - \Phi(1.5) = 1 - 0.9332 = 0.0668$.

(d) The area between $-0.5$ and $2$ is $\Phi(2) - \Phi(-0.5) = 0.9772 - (1 - 0.6915) = 0.9772 - 0.3085 = 0.6687$.
:::

Draw a sketch before you compute. Shade the area you want, and decide whether it is more or less than $\frac12$. In (b) the area lies to the right of a positive number, so it must be less than $\frac12$, and 0.2119 passes this test.

::: example ex:nor-middle (The middle of the curve)
By part 4, the area between $-1$ and 1 is $2 \times 0.8413 - 1 = 0.6826$. The area between $-2$ and 2 is $2 \times 0.9772 - 1 = 0.9544$, and between $-3$ and 3 it is $2 \times 0.9987 - 1 = 0.9974$. With more digits of $\Phi$ these areas are $0.6827$, $0.9545$ and $0.9973$. So about two thirds of the area lies within 1 of the centre, and only about 0.3% lies outside $[-3, 3]$. The area between $-1.96$ and $1.96$ is $2 \times 0.975 - 1 = 0.95$, a number that comes back in Chapter 9.
:::

::: pitfall pit:nor-right-tail (Left or right)
The table gives the area to the left. A student who wants the area to the right of $z = 1.2$ reads $0.8849$ and stops. But this is the area to the left, and the answer is $1 - 0.8849 = 0.1151$. The sketch catches the error: the right tail beyond a positive number is less than half.
:::

Between the values of the table, $\Phi$ changes slowly, so the nearest value in the table is often good enough. For $z = 1.25$, the table gives 0.8849 at 1.2 and 0.9032 at 1.3. The middle of these numbers is about 0.894, and the exact value is 0.8944.

::: check chk:nor-areas
1. Find the area under the standard normal curve to the left of $-0.4$, to the right of $-0.4$, and between $-0.4$ and $1.1$.
2. Find the area outside the interval $[-2.5, 2.5]$.
3. Without the table, explain why $\Phi(0.3) + \Phi(-0.3) = 1$.
:::
