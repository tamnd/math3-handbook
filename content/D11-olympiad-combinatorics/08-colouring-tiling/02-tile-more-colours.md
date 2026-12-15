---
title: More colours
---

A domino has two cells, and two colours suit it. A bar of $k$ cells in a row or a column, the $1 \times k$ bar, suits $k$ colours. Give the cell $(x, y)$ the colour $(x + y) \bmod k$, one of $0, 1, \dots, k - 1$. Along a row the colours go $0, 1, \dots, k - 1, 0, 1, \dots$, and the same holds along a column. So each bar of $k$ consecutive cells in a row or a column covers each colour exactly once. A board tiled by $t$ bars has exactly $t$ cells of each colour.

## Bars of length k

::: theorem thm:tile-bars (Bars)
Let $k \ge 1$. The $a \times b$ board can be tiled by $1 \times k$ bars, in rows and in columns, if and only if $k$ divides $a$ or $k$ divides $b$.
:::

::: proof
If $k$ divides $b$, put $b/k$ bars end to end in each row. If $k$ divides $a$, do the same in each column.

Now let $k$ divide neither $a$ nor $b$. Write $a = qk + r$ and $b = sk + t$ with $0 < r < k$ and $0 < t < k$, and by the symmetry of rows and columns let $r \le t$. Cut the board into three parts, as on the right of @fig:tile-strips. The rows 0 to $qk - 1$ form a board with $qk$ rows. The rest of the columns 0 to $sk - 1$ forms a board with $sk$ columns. The corner left over has $r$ rows and $t$ columns. The first two parts can be tiled by bars, so they hold each colour equally often. It remains to show that the corner does not.

Number the cells of the corner as $(u, v)$ from its own lower left corner, with $0 \le u < t$ and $0 \le v < r$. The colour of a cell is $(u + v) \bmod k$, since the corner starts at the cell $(sk, qk)$. The sum $u + v$ is at most $r + t - 2 < 2k$. The colour $r - 1$ comes from the sum $u + v = r - 1$ only, since $r - 1 + k > r + t - 2$. That sum has $r$ solutions, with $v = 0, 1, \dots, r - 1$. The colour $t$ comes from the sum $u + v = t$ only, which has the $r - 1$ solutions with $v = 1, \dots, r - 1$, since $u \le t - 1$ needs $v \ge 1$. The colours $r - 1$ and $t$ are different, since $r - 1 < t < k$. So the corner, and with it the whole board, has more cells of colour $r - 1$ than of colour $t$. A tiling by bars would give equal numbers, so none exists.
:::

::: figure fig:tile-strips {fig=d11-tile-strips}
The colour $(x + y) \bmod 4$ on the $6 \times 6$ board. Left: each bar of four cells covers the colours 0, 1, 2, 3 once, but the board has 9, 10, 9 and 8 cells of the four colours. Right: the board as a $4 \times 6$ part, a $2 \times 4$ part and a $2 \times 2$ corner. The two parts hold each colour equally often, and the corner has two cells of colour 1 and none of colour 3.
:::

For the $6 \times 6$ board and $k = 4$ the proof has $r = t = 2$, and the corner has two cells of colour $r - 1 = 1$ and one cell of colour $t = 2$. The area of the board, 36, is divisible by 4, so a count of the cells does not exclude a tiling. The colouring does.

## Bricks

A rectangle tiled by larger rectangles reduces to bars. A brick is an $a \times b$ rectangle, placed on the board in either direction.

::: corollary cor:tile-bricks (Bricks in the plane)
If the $m \times n$ board can be tiled by $a \times b$ bricks, then $a$ divides $m$ or $n$, and $b$ divides $m$ or $n$.
:::

::: proof
Each brick, in either direction, can be cut into $1 \times a$ bars: it is $b$ bars of length $a$ side by side. So a tiling by bricks gives a tiling by $1 \times a$ bars, and @thm:tile-bars shows that $a$ divides $m$ or $n$. The same holds for $b$.
:::

The two divisions may use the same side. The $1 \times 2$ bricks tile the $2 \times 3$ board, and 1 and 2 both divide 2. N. G. de Bruijn proved the result for boxes in space, and found which bricks always fill a box in this way [@debruijn1969]. His proof uses the complex colouring of @sec:tile-weights.

## Diagonals in two directions

A colouring may also locate a missing piece. Here a board is tiled by bars and one single cell.

::: example ex:tile-monomino (Bars of three and one cell)
The $8 \times 8$ board is tiled by 21 bars of $1 \times 3$ and one single cell. Where can the single cell be?

Colour the cell $(x, y)$ by $(x + y) \bmod 3$. Each bar covers each colour once, and the board has 22 cells of colour 1 and 21 cells of each of the colours 0 and 2. The 21 bars cover 21 cells of each colour, so the single cell has the colour 1: $x + y \equiv 1 \pmod 3$. Reflect the board in its vertical middle line, which maps $(x, y)$ to $(7 - x, y)$. The reflected tiling has its single cell at $(7 - x, y)$, so also $7 - x + y \equiv 1$, that is, $x - y \equiv 0 \pmod 3$. Then $2x \equiv 1$, so $x \equiv 2$ and $y \equiv 2 \pmod 3$. The single cell is one of $(2, 2)$, $(2, 5)$, $(5, 2)$ and $(5, 5)$. Each of the four places works: @exr:tile-monomino-build asks for the tiling.
:::

The second colouring, $(x - y) \bmod 3$, runs along the other diagonals. It came here from a symmetry of the board. This is a common trick: when one colouring leaves several candidates, apply a symmetry of the board to the colouring and intersect.

::: check chk:tile-more-colours
1. Which of the boards $6 \times 10$, $8 \times 9$ and $10 \times 15$ can be tiled by $1 \times 4$ bars? And by $1 \times 6$ bars?
2. In the proof of @thm:tile-bars with $k = 5$, $r = 2$ and $t = 3$, list the cells of the corner with the colours 1 and 3.
3. Can the $12 \times 15$ board be tiled by $2 \times 8$ bricks?
:::
