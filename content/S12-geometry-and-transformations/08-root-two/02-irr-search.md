---
title: A search for the fraction
---

Suppose that $\sqrt{2}$ is a fraction $\frac{p}{q}$, with whole numbers $p$ and $q \ge 1$. Then $\left(\frac{p}{q}\right)^2 = 2$, so $\frac{p^2}{q^2} = 2$. Multiply both sides by $q^2$:
$$
p^2 = 2q^2 .
$$
So we look for two whole numbers: the square of the first is twice the square of the second. For each $q$, take the whole number $p$ for which $\frac{p}{q}$ is closest to $1.414$, and compare $p^2$ with $2q^2$.

| $q$ | $p$ | $\frac{p}{q}$ | $p^2$ | $2q^2$ | $p^2 - 2q^2$ |
| --- | --- | --- | --- | --- | --- |
| 1 | 1 | 1 | 1 | 2 | $-1$ |
| 2 | 3 | 1.5 | 9 | 8 | $1$ |
| 5 | 7 | 1.4 | 49 | 50 | $-1$ |
| 7 | 10 | 1.4286 | 100 | 98 | $2$ |
| 12 | 17 | 1.4167 | 289 | 288 | $1$ |
| 29 | 41 | 1.4138 | 1681 | 1682 | $-1$ |

The fractions $\frac{3}{2}$, $\frac{7}{5}$, $\frac{17}{12}$ and $\frac{41}{29}$ come closer and closer to $\sqrt{2}$. But each time, $p^2$ and $2q^2$ differ by 1 or more. The last column is never 0.

## A picture of the search

@fig:irr-lattice shows the search as a picture. Each dot is a point $(q, p)$ with whole numbers $q$ and $p$. The line goes through the origin with the slope $\sqrt{2}$, so it holds the points $(q, \sqrt{2}\,q)$. A fraction $\frac{p}{q}$ is equal to $\sqrt{2}$ exactly when the dot $(q, p)$ is on the line.

::: figure fig:irr-lattice {fig=s12-irr-lattice width=0.7}
The dots are the points with whole coordinates. The line $p = \sqrt{2}\,q$ passes near the dots $(5, 7)$ and $(12, 17)$, but it goes through no dot except the origin.
:::

The line passes near some dots, but in the picture it hits none. A computer can test each $q$ up to one million, and it finds no dot on the line. But a test of one million numbers says nothing about the next number. Perhaps a larger $q$ works.

::: pitfall pit:irr-search (A long search is not a proof)
No fraction with a denominator up to one million is equal to $\sqrt{2}$. This does not show that no fraction is equal to $\sqrt{2}$. There are always more denominators than a search can test. To show that something never happens, you need a reason that works for every whole number at once.
:::

## The decimals of the root

A calculator gives the first digits $\sqrt{2} = 1.41421356\ldots$ The digits do not seem to repeat. But a fraction can have a long cycle: $\frac{1}{97}$ repeats with a cycle of 96 digits, and a calculator shows only the first 8 or 10. So the digits on a calculator cannot tell whether $\sqrt{2}$ is a fraction either.

::: example ex:irr-near (Close is not equal)
The fraction $\frac{17}{12}$ gives $17^2 = 289$ and $2 \cdot 12^2 = 288$. So $\left(\frac{17}{12}\right)^2 = \frac{289}{144} = 2 + \frac{1}{144}$, a little more than 2. The fraction $\frac{41}{29}$ gives $\left(\frac{41}{29}\right)^2 = \frac{1681}{841} = 2 - \frac{1}{841}$, a little less than 2. Both squares miss 2, by less than $0.01$.
:::

::: check chk:irr-search
1. For $q = 3$, which whole number $p$ makes $\frac{p}{q}$ closest to $\sqrt{2}$? Compute $p^2 - 2q^2$.
2. Compute $\left(\frac{7}{5}\right)^2$. Is it more or less than 2?
3. A learner says: "I tested all the fractions with a denominator up to 1000, so $\sqrt{2}$ is not a fraction." What is wrong?
:::
