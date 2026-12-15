---
title: Between two whole numbers
---

Only a few numbers have a whole number as their root. These are the square numbers: $\sqrt{49} = 7$, but $\sqrt{40}$ and $\sqrt{50}$ are not whole numbers. For such a root, we first find the two whole numbers that it lies between. For this we need a rule for the order of roots.

::: proposition prop:sqr-root-order (Roots keep the order)
Let $0 \le a < b$. Then $\sqrt{a} < \sqrt{b}$.
:::

::: proof
The roots $\sqrt{a}$ and $\sqrt{b}$ are 0 or positive. Suppose that $\sqrt{b} \le \sqrt{a}$. If $\sqrt{b} = \sqrt{a}$, then their squares are equal, so $b = a$. If $\sqrt{b} < \sqrt{a}$, then by @prop:sqr-order, $b < a$. Both results are false, because $a < b$. So $\sqrt{a} < \sqrt{b}$.
:::

## The root of 40

The numbers 36 and 49 are square numbers, and $36 < 40 < 49$. By @prop:sqr-root-order,
$$
\sqrt{36} < \sqrt{40} < \sqrt{49}, \qquad \text{that is} \qquad 6 < \sqrt{40} < 7.
$$
@fig:sqr-between shows the same thing in two ways. In (a), the square of area 40 lies between the squares of area 36 and 49, so its side lies between 6 and 7. In (b), the arrows go from each area to its side, and they keep the order.

::: figure fig:sqr-between {fig=s12-sqr-between width=0.85}
(a) The square of area 40 is bigger than the square of area 36 and smaller than the square of area 49. (b) The areas 36, 40 and 49 go to the sides 6, $\sqrt{40}$ and 7 in the same order.
:::

So the side of the second garden at the start of the chapter is between 6 m and 7 m. The same steps work for every number.

::: algorithm alg:sqr-between (Find the whole numbers around a root)
Let $a \ge 0$ be a number.
1. Go up the square numbers $0, 1, 4, 9, 16$ and so on, and stop at the last square number $n^2$ that is not more than $a$.
2. Then $n^2 \le a < (n + 1)^2$, so $n \le \sqrt{a} < n + 1$.
3. If $n^2 = a$, then $\sqrt{a} = n$ is a whole number.
:::

::: example ex:sqr-between (Roots between whole numbers)
Since $49 < 50 < 64$, the root $\sqrt{50}$ lies between 7 and 8. Since $121 < 130 < 144$, $11 < \sqrt{130} < 12$. Since $0 < 0.5 < 1$, the root $\sqrt{0.5}$ lies between 0 and 1.
:::

The example has one more lesson. For $0 < a < 1$, the root is more than $a$: $\sqrt{0.5}$ is about $0.71$. This is the fact $x^2 < x$ for $0 < x < 1$ from @sec:sqr-squares, read backwards.

## More digits by squeezing

We know that $6 < \sqrt{40} < 7$. To find the first decimal place, square the numbers $6.1, 6.2, 6.3$ and so on until the square is more than 40:
$$
6.3^2 = 39.69 < 40 < 40.96 = 6.4^2, \qquad \text{so} \qquad 6.3 < \sqrt{40} < 6.4.
$$
Do the same thing again with hundredths, in the interval from 6.3 to 6.4:
$$
6.32^2 = 39.9424 < 40 < 40.0689 = 6.33^2, \qquad \text{so} \qquad 6.32 < \sqrt{40} < 6.33.
$$
@fig:sqr-squeeze shows the two steps. Each step cuts the interval into 10 equal parts and keeps one part. After $k$ steps, you know $\sqrt{40}$ to $k$ decimal places.

::: figure fig:sqr-squeeze {fig=s12-sqr-squeeze width=0.9}
The root of 40 lies between 6.3 and 6.4 on the top line. The bottom line magnifies this part ten times, and the root lies between 6.32 and 6.33.
:::

For $\sqrt{40}$ the squeeze never stops, and the decimal digits go on for ever. The reason is that $\sqrt{40}$ is not a fraction. Chapter 8 shows how to prove such a fact. We write $\sqrt{40} \approx 6.32$, where the sign $\approx$ means "is approximately equal to".

## A calculator

A calculator has a button for the square root. For 40 it shows $6.32455532$. This number is not $\sqrt{40}$ itself, but $\sqrt{40}$ rounded to 8 decimal places. You can test the result: $6.32455532^2$ is a little less than 40, not 40 itself. Before you use a calculator, estimate the root with whole numbers. Then you can see a typing error at once.

::: example ex:sqr-field (The side of a square field)
A square field has an area of $2000\ \text{m}^2$. How long is a side? Since $44^2 = 1936$ and $45^2 = 2025$, the side is between 44 m and 45 m. It is closer to 45 m, because 2000 is closer to 2025. A calculator gives $\sqrt{2000} \approx 44.72$, so the side is about $44.7$ m.
:::

::: check chk:sqr-between
1. Between which two whole numbers does $\sqrt{90}$ lie? And $\sqrt{8}$?
2. Is $\sqrt{196}$ a whole number? Use the table of squares.
3. Squeeze $\sqrt{20}$ between two numbers with one decimal place.
4. Put in order: $\sqrt{30}$, $5.2$, $\sqrt{26}$.
:::
