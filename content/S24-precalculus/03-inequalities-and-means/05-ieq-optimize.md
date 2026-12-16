---
title: "Best values without graphs"
---

S15 found the largest area of a fence by completing the square, and later chapters of this book will find largest and smallest values with slopes. The mean inequality gives a third way, and often the shortest one. It applies when a quantity is a sum whose terms have a constant product, or a product whose terms have a constant sum.

## Fixed sum, fixed product

::: proposition prop:ieq-fixed (Fixed sum and fixed product)
Let $a \ge 0$ and $b \ge 0$.

1. If $a + b = s$, then $ab \le \frac{s^2}{4}$, with equality exactly when $a = b = \frac{s}{2}$.
2. If $ab = p$, then $a + b \ge 2\sqrt{p}$, with equality exactly when $a = b = \sqrt{p}$.
:::

::: proof
Both parts are @thm:ieq-mean. In the first, $\sqrt{ab} \le \frac{s}{2}$, and squaring gives $ab \le \frac{s^2}{4}$. In the second, $\frac{a + b}{2} \ge \sqrt{p}$. In both, equality holds exactly when $a = b$.
:::

This answers the opening question. A rectangle with the perimeter 20 has sides $a$ and $b$ with $a + b = 10$, so its area is at most $\frac{10^2}{4} = 25$, and only the square of side 5 reaches it. No table could prove this, but one line of algebra does.

::: example ex:ieq-area-36 (A milestone question)
A rectangle has the area 36. Its sides $a$ and $b$ satisfy $ab = 36$, so by @prop:ieq-fixed, $a + b \ge 2\sqrt{36} = 12$, and the perimeter $2(a + b)$ is at least 24. It equals 24 only for the square of side 6.
:::

@fig:ieq-fixed-area shows this example. The far corners of the rectangles of area 36 lie on the curve $xy = 36$, and their perimeter $2\left(x + \frac{36}{x}\right)$ has a valley with its lowest point at the square.

::: figure fig:ieq-fixed-area {fig=s24-ieq-fixed-area width=0.95}
Rectangles of area 36. Left: the rectangles 4 by 9, 6 by 6 and 9 by 4, with their far corners on the curve $xy = 36$. Right: the perimeter $P = 2\left(x + \frac{36}{x}\right)$ against the side $x$. It is least, 24, at the square.
:::

The same argument shows that $x + \frac{1}{x} \ge 2$ for every $x > 0$, with equality only at $x = 1$. The terms $x$ and $\frac{1}{x}$ have the constant product 1. This is the inequality that @sec:nfo-sums-products proved by a computation.

## Splitting a term

The mean inequality gives a lower bound for a sum only when the product of the terms is constant. Sometimes we must split a term first so that the product becomes constant.

::: example ex:ieq-split (Splitting a term)
Find the smallest value of $x^2 + \frac{2}{x}$ for $x > 0$. The two terms have the product $2x$, which is not constant. Split the second term into two equal halves:
$$ x^2 + \frac{2}{x} = x^2 + \frac{1}{x} + \frac{1}{x} \ge 3\sqrt[3]{x^2 \cdot \frac{1}{x} \cdot \frac{1}{x}} = 3, $$
by @thm:ieq-mean-three. Equality needs $x^2 = \frac{1}{x}$, that is, $x = 1$, and then the value is $1 + 2 = 3$. So the smallest value is 3, at $x = 1$.
:::

::: pitfall pit:ieq-not-constant (The bound must be a constant)
For $x^2 + \frac{2}{x}$, the two-term inequality gives $x^2 + \frac{2}{x} \ge 2\sqrt{2x}$. This is true, but the right side changes with $x$, so it is not a lower bound for all $x$ at once. A lower bound must be a fixed number. A second check: the bound must be reached. If equality is impossible, the bound is not the smallest value.
:::

## The open box

A square sheet of card of side 12 cm becomes an open box: cut a square of side $x$ from each corner and fold up the four flaps, as in @fig:ieq-box. The bottom is a square of side $12 - 2x$, and the height is $x$, so the volume is
$$ V = x(12 - 2x)^2, \qquad 0 < x < 6. $$

::: figure fig:ieq-box {fig=s24-ieq-box width=0.95}
An open box from a sheet of side 12. Left: the sheet with a square of side $x = 2$ cut from each corner, and the fold lines dashed. Right: the volume $V = x(12 - 2x)^2$ against the cut $x$. It is largest, 128, at $x = 2$.
:::

::: example ex:ieq-box (The largest box)
The three factors $x$, $12 - 2x$ and $12 - 2x$ do not have a constant sum: their sum is $24 - 3x$. But the factors $4x$, $12 - 2x$ and $12 - 2x$ have the sum 24 for every $x$. By @thm:ieq-mean-three,
$$ 4x(12 - 2x)^2 \le \left(\frac{4x + (12 - 2x) + (12 - 2x)}{3}\right)^3 = 8^3 = 512. $$
So $V = \frac{1}{4} \cdot 4x(12 - 2x)^2 \le 128$. Equality needs $4x = 12 - 2x$, that is, $x = 2$. The largest box has the height 2 cm, the bottom 8 cm by 8 cm, and the volume 128 cm$^3$.
:::

The factor 4 was chosen so that the $x$ terms cancel in the sum: $4x - 2x - 2x = 0$. Finding such a factor is the craft of this method.

## The cheapest can

A can is a closed cylinder with the radius $r$ and the height $h$, and it should hold 1 litre, that is, $\pi r^2 h = 1000$ cm$^3$. The metal for the can has the area of two lids and a side:
$$ S = 2\pi r^2 + 2\pi r h = 2\pi r^2 + \frac{2000}{r}, $$
since $h = \frac{1000}{\pi r^2}$. Which radius needs the least metal?

::: example ex:ieq-can (The least metal)
The two terms $2\pi r^2$ and $\frac{2000}{r}$ do not have a constant product. Split the second one:
$$ S = 2\pi r^2 + \frac{1000}{r} + \frac{1000}{r} \ge 3\sqrt[3]{2\pi r^2 \cdot \frac{1000}{r} \cdot \frac{1000}{r}} = 3\sqrt[3]{2\pi \cdot 10^6} \approx 553.6. $$
Equality needs $2\pi r^2 = \frac{1000}{r}$, that is, $r^3 = \frac{1000}{2\pi}$ and $r \approx 5.42$ cm. Then $h = \frac{1000}{\pi r^2} = 2r \approx 10.84$ cm. The can with the least metal is as tall as it is wide.
:::

@fig:ieq-can shows the area $S$ against the radius, together with its two parts. A thin can wastes metal on the side, and a flat can wastes it on the lids. Real cans are often taller than this, because the metal of the lids is thicker and the seams cost metal too.

::: figure fig:ieq-can {fig=s24-ieq-can width=0.85}
The surface area $S = 2\pi r^2 + \frac{2000}{r}$ of a can of 1 litre against its radius $r$ (solid), with the lids $2\pi r^2$ and the side $\frac{2000}{r}$ (dashed). The least area is about 553.6 cm$^2$, at $r \approx 5.42$ cm.
:::

::: check chk:ieq-optimize
1. Two numbers that are not negative have the sum 14. What is the largest value of their product?
2. Find the smallest value of $4x + \frac{9}{x}$ for $x > 0$, and the $x$ where it is reached.
3. A rectangular field of area 800 m$^2$ lies along a river, and the fence runs along the other three sides only. What is the shortest fence?
4. Find the smallest value of $x + \frac{4}{x^2}$ for $x > 0$.
:::
