---
title: The real number line
---

We know that $\sqrt{2}$ is not a fraction. But it is a length, the diagonal of a square of side 1. So it has a place on the number line, and we can find this place with a compass.

::: algorithm alg:irr-compass (Put the root of 2 on the number line)
1. Draw the number line, and on the segment from 0 to 1 draw a square with the side 1.
2. Put the point of the compass on 0, and open it to the opposite corner of the square. The opening is the diagonal, $\sqrt{2}$.
3. Turn the compass down to the number line. It meets the line at the point $\sqrt{2}$.
:::

@fig:irr-compass (a) shows the steps. This is a [[ruler-compass-construction|construction with ruler and compasses]], as in Chapter 3. Part (b) puts $\pi$ on the line in a different way, with a wheel of diameter 1 that rolls one full turn.

::: figure fig:irr-compass {fig=s12-irr-compass width=0.95}
(a) The diagonal of the unit square on the segment from 0 to 1 turns down to the number line and marks $\sqrt{2}$. (b) A wheel of diameter 1 rolls one full turn from 0, and the start point of its rim comes down at $\pi$.
:::

## Fractions everywhere, but not everywhere

Between two different fractions there is always a third: their mean is between them. Between $\frac{7}{5}$ and $\frac{3}{2}$ is $\frac{29}{20}$, between $\frac{7}{5}$ and $\frac{29}{20}$ is $\frac{57}{40}$, and so on. So the fractions are close together on every part of the line. @fig:irr-closer shows the fractions of @sec:irr-search near $\sqrt{2}$. They come from the left and from the right, closer and closer, but none of them lands on $\sqrt{2}$.

::: figure fig:irr-closer {fig=s12-irr-closer width=0.9}
The top line goes from 1.3 to 1.55. The fraction $\frac{7}{5}$ is on the left of $\sqrt{2}$, and $\frac{10}{7}$ and $\frac{3}{2}$ are on the right. The bottom line magnifies the part from 1.413 to 1.417. The fraction $\frac{41}{29}$ is on the left, and $\frac{99}{70}$ and $\frac{17}{12}$ are on the right. No fraction is at $\sqrt{2}$ itself.
:::

So the fractions leave gaps on the line, even though there is a fraction in each small interval. The point $\sqrt{2}$ is in such a gap, and so are $\sqrt{3}$, $1 + \sqrt{2}$ and $\pi$. There are many more gaps than fractions, but the proof of this belongs to a later book.

## Decimals that never end and never repeat

The decimal of a fraction ends or repeats, as $0.25$ and $0.333\ldots$ do. Also each decimal that ends or repeats is a fraction. So an irrational number has a decimal that never ends and never repeats, such as $\sqrt{2} = 1.41421356\ldots$ or $0.101001000100001\ldots$ The second number has blocks of 0s that grow by one each time.

Each point of the number line has a decimal: the squeeze of @sec:sqr-between finds its digits one after the other. And each decimal, with digits that end, repeat or do neither, names one point of the line. This gives the full family of numbers.

::: definition def:irr-real (Real number)
A **real number** is a number with a decimal that ends, repeats, or goes on for ever with no repeat. The real numbers are exactly the points of the number line. A real number is rational or irrational, and not both.
:::

@fig:irr-families shows the families of numbers. The whole numbers are inside the integers, the integers are inside the rational numbers, and the rational numbers and the irrational numbers together make the real numbers.

::: figure fig:irr-families {fig=s12-irr-families width=0.8}
The real numbers are in two parts. The rational numbers contain the integers, and the integers contain the whole numbers. The irrational numbers, such as $\sqrt{2}$ and $\pi$, are outside the rational numbers.
:::

::: example ex:irr-sort (Sort the numbers)
The numbers $0.25 = \frac{1}{4}$, $\sqrt{9} = 3$, $\frac{1}{3} = 0.333\ldots$ and $-5$ are rational. The numbers $\sqrt{2}$, $\sqrt{40}$, $1 + \sqrt{2}$ and $\pi$ are irrational. All eight are real numbers.
:::

::: check chk:irr-real-line
1. Describe how to put $\sqrt{2}$ on the number line with a compass. Where does $-\sqrt{2}$ go?
2. Find a fraction between $\frac{41}{29}$ and $\frac{3}{2}$.
3. Sort into rational and irrational: $0.75$, $\sqrt{16}$, $\sqrt{17}$, $0.\overline{12}$, $2\pi$.
:::
