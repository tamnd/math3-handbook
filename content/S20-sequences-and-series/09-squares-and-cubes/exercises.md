---
title: Exercises
---

::: exercise exr:sqc-compute {level=1}
Compute (a) $1^2 + 2^2 + \dots + 15^2$, (b) $1^3 + 2^3 + \dots + 15^3$, (c) $21^2 + 22^2 + \dots + 30^2$.
:::

::: exercise exr:sqc-oranges {level=1}
Minh builds a square pyramid of oranges with 12 layers. (a) How many oranges does he need? (b) How many oranges are in the bottom five layers?
:::

::: exercise exr:sqc-rules {level=1}
Use the sum rules and the formulas of this chapter. Compute (a) $\sum_{k=1}^{20} (k^2 - k)$, (b) $\sum_{k=1}^{10} (2k + 1)^2$, (c) $\sum_{k=1}^{6} (k^3 - 6k)$.
:::

::: exercise exr:sqc-find-n {level=1}
(a) A square pyramid of balls holds 506 balls. How many layers has it? (b) For which $n$ is $1^3 + 2^3 + \dots + n^3 = 2025$?
:::

::: exercise exr:sqc-row-six {level=1}
(a) Write row 6 of @fig:sqc-nicomachus and check that its sum is $6^3$. (b) In which row is the odd number 99?
:::

::: exercise exr:sqc-tetra-count {level=1}
Kenji stacks cans in a triangle pile with 8 layers. (a) How many cans are in the bottom layer? (b) How many cans are in the pile? (c) How many layers has a triangle pile of 220 cans?
:::

::: exercise exr:sqc-even-squares {level=2}
Find a formula for $2^2 + 4^2 + 6^2 + \dots + (2n)^2$, and check it for $n = 3$.
:::

::: exercise exr:sqc-odd-induction {level=2}
Prove by induction that $1^2 + 3^2 + \dots + (2n - 1)^2 = \frac{n(2n - 1)(2n + 1)}{3}$ for every $n \ge 1$.
:::

::: exercise exr:sqc-rect-pile {level=2}
A pile of boxes has a rectangle as each layer. The top layer is 1 by 2 boxes, the next is 2 by 3, and so on. The layer number $k$ is $k$ by $k + 1$ boxes. (a) How many boxes are in a pile of $n$ layers? (b) How many are in a pile whose bottom layer is 5 by 6?
:::

::: exercise exr:sqc-chessboard {level=2}
How many squares of all sizes can you find on a board of $n$ by $n$ unit squares? Count the squares of side $k$ first. How many are on a chessboard of 8 by 8?
:::

::: exercise exr:sqc-odd-cubes {level=2}
Prove that $1^3 + 3^3 + 5^3 + \dots + (2n - 1)^3 = n^2(2n^2 - 1)$. Use the sum of all cubes up to $(2n)^3$ and remove the even cubes.
:::

::: exercise exr:sqc-reverse-product {level=2}
Show that $1 \cdot n + 2 \cdot (n - 1) + 3 \cdot (n - 2) + \dots + n \cdot 1 = \mathrm{Te}_n$. Check it for $n = 4$.
:::

::: exercise exr:sqc-cubes-fold {level=2}
Use $(k + 1)^4 - k^4 = 4k^3 + 6k^2 + 4k + 1$ and a telescoping sum, as in @sec:sqc-telescoping, to find a formula for $1^3 + 2^3 + \dots + n^3$. Compare it with @thm:sqc-cubes.
:::

::: exercise exr:sqc-cube-bounds {level=2}
Prove that $\frac{n^4}{4} < 1^3 + 2^3 + \dots + n^3 < \frac{(n + 1)^4}{4}$ for every $n \ge 1$.
:::

::: exercise exr:sqc-three-neighbours {level=2}
Prove that $1 \cdot 2 \cdot 3 + 2 \cdot 3 \cdot 4 + \dots + n(n + 1)(n + 2) = \frac{n(n + 1)(n + 2)(n + 3)}{4}$. Expand the term first.
:::

::: exercise exr:sqc-fourth {level=3}
Use $(k + 1)^5 - k^5$ and the method of @sec:sqc-telescoping to prove that $\sum_{k=1}^{n} k^4 = \frac{n(n + 1)(2n + 1)(3n^2 + 3n - 1)}{30}$.
:::

::: exercise exr:sqc-rectangles {level=3}
A grid of $n$ by $n$ unit squares is drawn with $n + 1$ lines across and $n + 1$ lines down. How many rectangles of all sizes are in the grid? Show that the answer is $1^3 + 2^3 + \dots + n^3$.
:::

::: exercise exr:sqc-spread {level=3}
Let $m = \frac{n + 1}{2}$ be the mean of $1, 2, \dots, n$. Prove that $\sum_{k=1}^{n} (k - m)^2 = \frac{(n - 1)n(n + 1)}{12}$.
:::

## Talk about it

1. This chapter gave four ways to reach the formula for $\sum k^2$: a table of ratios, induction, three triangles and a telescoping sum. Which way would you use to explain the formula to a friend? Which way would you use to find $\sum k^5$?
2. Why is $P_n$ close to $\frac{n^3}{3}$ when $n$ is large? Use the picture of a pyramid of balls and a solid pyramid.
3. The sum of the first $n$ cubes is a square for every $n$, but the sum of the first $n$ squares is a square only for $n = 1$ and $n = 24$. Does this surprise you?
