---
title: Weights and complex colourings
---

A colouring with $k$ colours counts the cells of each colour, and a tile adds one to some of these counts. A weight does the same work with one number. Give each cell $c$ a number $w(c)$, and let the weight of a set of cells be the sum of the numbers of its cells.

::: proposition prop:tile-weights (Weights)
Let $w$ be a weight on the cells such that every tile of the allowed shapes, at every place, has weight 0. Then every board that can be tiled by these shapes has weight 0.
:::

::: proof
The tiles of a tiling are disjoint and cover the board, so the weight of the board is the sum of the weights of its tiles, and each of these is 0.
:::

::: lean prop:tile-weights
:::

The chessboard colouring is the weight $w(x, y) = (-1)^{x + y}$, which is $+1$ on dark cells and $-1$ on light cells. A domino has weight $1 - 1 = 0$, and @prop:tile-balance is @prop:tile-weights for this weight. Weights can take any values, also complex values, and the right choice can make a proof short.

## A complex colouring for bars

Let $k \ge 2$, and let $\omega = \cos(2\pi/k) + i \sin(2\pi/k)$, a root of unity with $\omega^k = 1$ and $\omega^j \ne 1$ for $0 < j < k$. Give the cell $(x, y)$ the weight $\omega^{x + y}$. This is the colouring $(x + y) \bmod k$ of @sec:tile-more-colours, with the colour $j$ replaced by the number $\omega^j$.

A bar of $k$ cells in a row, starting at the cell $(x, y)$, has the weight
$$ \omega^{x + y} \left( 1 + \omega + \omega^2 + \dots + \omega^{k-1} \right) = \omega^{x + y} \, \frac{\omega^k - 1}{\omega - 1} = 0, $$
and a bar in a column has the same weight. The $a \times b$ board has the weight
$$ \sum_{y=0}^{a-1} \sum_{x=0}^{b-1} \omega^{x} \omega^{y} = \left( \sum_{x=0}^{b-1} \omega^x \right) \left( \sum_{y=0}^{a-1} \omega^y \right) = \frac{(\omega^b - 1)(\omega^a - 1)}{(\omega - 1)^2}. $$ {#eq:tile-board-weight}
This is 0 exactly when $\omega^a = 1$ or $\omega^b = 1$, that is, when $k$ divides $a$ or $b$. With @prop:tile-weights this proves the hard half of @thm:tile-bars again, in three lines. The weight of the board is a product of a sum over the rows and a sum over the columns, so the whole computation is two geometric sums. The proof by counting colours had to find two colours that differ, and the complex weight avoids that search.

## Rectangles with an integer side

The next theorem leaves the grid. The tiles are now rectangles in the plane with sides parallel to the axes, of any real sizes. A side has integer length when its length is a whole number.

::: theorem thm:tile-integer-side (The integer side theorem)
If a rectangle is cut into finitely many rectangles, each with at least one side of integer length, then the rectangle has a side of integer length.
:::

S. Wagon collected fourteen proofs of this theorem in 1987 [@wagon1987]. The proof below replaces the grid of the chessboard by a grid of half units.

::: proof
Colour the plane by squares of side $\tfrac12$, as on the left of @fig:tile-integer-side: the square $[\tfrac i2, \tfrac{i+1}{2}] \times [\tfrac j2, \tfrac{j+1}{2}]$ is dark when $i + j$ is even and light when $i + j$ is odd. For a rectangle $R$ with sides parallel to the axes, let $D(R)$ be the area of its dark part minus the area of its light part.

Let $g(x) = 1$ when $\lfloor 2x \rfloor$ is even and $g(x) = -1$ when it is odd. So $g$ is $+1$ on the first half of each unit interval $[j, j + 1)$ and $-1$ on the second half. A point $(x, y)$ is dark exactly when $g(x) g(y) = 1$. For an interval $I$, let $G(I)$ be the length of the part of $I$ where $g = 1$ minus the length of the part where $g = -1$. The lines $x = \tfrac i2$ and $y = \tfrac j2$ cut the rectangle $R = I \times J$ into small rectangles $I_s \times J_t$, each inside one square of the colouring. Each has the sign $g(I_s) g(J_t)$, with $g$ evaluated anywhere inside, and the area $\lvert I_s \rvert \lvert J_t \rvert$. So
$$ D(I \times J) = \sum_{s, t} g(I_s) \lvert I_s \rvert \, g(J_t) \lvert J_t \rvert = G(I) \, G(J). $$

An interval of integer length is a union of intervals of length 1, possibly cut at a point. The function $g$ has period 1. When $u$ is not an integer, cut an interval $[u, u + 1)$ at the integer inside it, and move the left piece by 1. The two pieces then form an interval of length 1 that starts at an integer. So $G([u, u + 1)) = \tfrac12 - \tfrac12 = 0$. So $G(I) = 0$ when $I$ has integer length, and then $D(R) = 0$ for every rectangle $R$ with an integer side. The tiles cover the big rectangle and overlap only along their edges, which have no area. So $D$ of the big rectangle is the sum of $D$ over the tiles, which is 0.

Move the big rectangle so that its lower left corner is the origin: $R = [0, A] \times [0, B]$. The move takes each tile to a tile of the same size, so the moved rectangle has $D(R) = 0$ as well. Write $A = m + \alpha$ with $m$ an integer and $0 \le \alpha < 1$. Then $G([0, A]) = G([0, m]) + G([m, m + \alpha]) = h(\alpha)$, where $h(\alpha) = \alpha$ for $\alpha \le \tfrac12$ and $h(\alpha) = 1 - \alpha$ for $\alpha \ge \tfrac12$. The value $h(\alpha)$ is positive for $0 < \alpha < 1$. With $B = n + \beta$ in the same way, $0 = D(R) = h(\alpha) h(\beta)$. So $\alpha = 0$ or $\beta = 0$, and $A$ or $B$ is an integer.
:::

::: figure fig:tile-integer-side {fig=d11-tile-integer-side}
The checkerboard of half units. Left: a $3.5 \times 3$ rectangle cut into six rectangles, each with a side of integer length, so each covers as much dark area as light area. Right: the rectangle $[0, 1.75] \times [0, 1.25]$. The strip of width 1 and the strip of height 1 are balanced, and the corner of $0.75 \times 0.25$ has $\tfrac18$ dark and $\tfrac1{16}$ light, so $D = h(0.75) h(0.25) = \tfrac1{16}$.
:::

The proof is a colouring argument in which the colours have areas instead of counts. The choice of the origin matters. A rectangle with no integer side may still have $D = 0$ at another place, so the proof first moves the big rectangle to a corner of the colouring. The integral of $e^{2\pi i (x + y)}$ over a rectangle gives a second proof, the continuous version of the complex weight above (@exr:tile-integer-side-complex).

::: check chk:tile-weights
1. Compute the weight @eq:tile-board-weight for $k = 4$, $a = 6$ and $b = 6$. Is it 0?
2. Find $D([0, 0.3] \times [0, 0.8])$ and $D([0.25, 1.25] \times [0, 0.4])$.
3. The proof of @thm:tile-integer-side moves the whole tiling so that the big rectangle has its corner at the origin. Why is $D$ of each moved tile still 0?
:::
