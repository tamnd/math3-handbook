---
title: The order matters
---

Kim plots the points $(1, 4)$ and $(4, 1)$. Both use the numbers 1 and 4, but @fig:pog-swap shows that they are far apart. The first point is 1 across and 4 up. The second point is 4 across and 1 up.

::: figure fig:pog-swap {fig=s8-pog-swap width=0.8}
The points $(1, 4)$ and $(4, 1)$ use the same numbers in a different order. They are different points.
:::

::: proposition prop:pog-one-pair (One point, one pair)
Each point where lines of the grid cross has exactly one pair of coordinates. Two pairs name the same point only when their first coordinates are equal and their second coordinates are equal.
:::

::: proof (Why it works)
The first coordinate tells you on which line going up the point lies. The second coordinate tells you on which line going across the point lies. A line going up and a line going across cross at exactly one point. So one pair gives one point. If the first coordinates are different, the points lie on different lines going up, so they are different points. The same is true for the second coordinates.
:::

::: example ex:pog-same (When the order does not matter)
Swap the numbers of $(3, 3)$, and you get $(3, 3)$ again: the same point. By @prop:pog-one-pair, a swap gives the same point only when the two numbers are equal.
:::

::: pitfall pit:pog-up-first (Going up first)
Ben plots $(2, 5)$. He goes up 2 and then across 5, and he lands on the point $(5, 2)$. Always go across first. The first number is for across.
:::

Some points lie on the two number lines. @fig:pog-edges shows three of them. A point on the bottom line has gone 0 up, so its second coordinate is 0, as in $(4, 0)$. A point on the left line has gone 0 across, so its first coordinate is 0, as in $(0, 3)$. The origin is $(0, 0)$.

::: figure fig:pog-edges {fig=s8-pog-edges width=0.8}
Points on the two number lines: $(4, 0)$ on the bottom line, $(0, 3)$ on the left line, and the origin $(0, 0)$.
:::

::: check chk:pog-order
1. Plot $(2, 6)$ and $(6, 2)$. How many squares across are they apart?
2. Is $(5, 0)$ on the bottom line or on the left line?
3. Lan says: "$(3, 7)$ and $(7, 3)$ are the same point, because they have the same numbers." Is she right? Explain.
:::
