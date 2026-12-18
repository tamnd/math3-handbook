---
title: Polyominoes
---

Dominoes and bars are the first members of a large family. S. W. Golomb named the family in 1954 and studied it with colourings [@golomb1954], and his book on it is still the standard source [@golomb1994].

::: definition def:tile-polyomino (Polyomino)
A **polyomino** is a finite nonempty set of cells that is connected: any two of its cells are joined by a sequence of its cells in which consecutive cells have a common side. A polyomino of $k$ cells is a $k$-omino.
:::

::: lean def:tile-polyomino
:::

Two polyominoes count as the same shape when a move, a rotation or a reflection takes one to the other. There is one monomino, the single cell, and one domino. There are two trominoes, the straight bar of three cells and the L-tromino. There are five tetrominoes: the bar of four, the $2 \times 2$ square, the T, the L and the S. There are twelve pentominoes. The number of $k$-ominoes grows fast with $k$, and no formula for it is known.

## L-trominoes on a board of side a power of 2

A board of $2^n \times 2^n$ cells has $4^n$ cells, and $4^n - 1$ is divisible by 3. So after one cell is removed, the cells can be counted in threes. The next theorem says that L-trominoes then always fit, wherever the removed cell is.

::: theorem thm:tile-tromino (Golomb)
For each $n \ge 0$, the $2^n \times 2^n$ board less any one cell can be tiled by L-trominoes.
:::

::: proof
By [[proof-by-induction|induction]] on $n$. For $n = 0$ the board less its cell is empty, and the empty set of tiles tiles it. Let $n \ge 1$, and assume the statement for $n - 1$. Cut the board into four quarters of $2^{n-1} \times 2^{n-1}$ cells, as on the left of @fig:tile-tromino. The removed cell lies in one quarter. The four cells at the centre of the board, one in each quarter, form a $2 \times 2$ square. Three of them lie in the other three quarters, and these three form an L-tromino. Place this tromino. Now each quarter misses exactly one cell: the removed cell in one quarter, and a cell of the centre tromino in each other quarter. By the induction hypothesis each quarter less its cell can be tiled by L-trominoes. These tilings and the centre tromino tile the board less the removed cell.
:::

::: figure fig:tile-tromino {fig=d11-tile-tromino}
The induction for L-trominoes, on the $8 \times 8$ board less the cell $(1, 6)$. Left: the four quarters, and the centre tromino in the three quarters without the removed cell. Right: the tiling of the 63 cells by 21 L-trominoes that the induction builds, with the centre tromino shaded.
:::

The proof is also an algorithm. It places one tromino and calls itself on four boards of half the side. The program that draws @fig:tile-tromino follows it, and checks the result for each of the 64 cells of the $8 \times 8$ board as the removed cell. For other boards the answer depends on the place of the removed cell, and colourings show which places fail (@exr:tile-tromino-five).

## T-tetrominoes

A T-tetromino on the chessboard colouring covers three cells of one colour and one cell of the other, as on the left of @fig:tile-t-tetromino. So it does not balance the colours, and the balance of the board now gives a condition on the number of tiles.

::: proposition prop:tile-t-tetromino (T-tetrominoes come in pairs)
If the $m \times n$ board can be tiled by T-tetrominoes, then the number of tiles is even and $8$ divides $mn$.
:::

::: proof
Each tile covers 4 cells, so $4 \mid mn$, and then $mn$ is even. A board with $mn$ even has as many dark as light cells: if $n$ is even, each row has $n/2$ cells of each colour, and if $m$ is even, the same holds for each column. Let $p$ tiles cover three dark cells and $q$ tiles cover three light cells. The dark cells number $3p + q$ and the light cells $p + 3q$. These are equal, so $p = q$, and the number of tiles $p + q = 2p$ is even. The board has $4 \cdot 2p = 8p$ cells.
:::

::: figure fig:tile-t-tetromino {fig=d11-tile-t-tetromino}
T-tetrominoes on the chessboard colouring. Left: the four positions of the T, each covering three cells of one colour and one of the other. Right: a tiling of the $4 \times 4$ board by four T-tetrominoes. The number in the middle cell of each tile is its number of dark cells: two tiles have 3 and two have 1.
:::

So the $10 \times 10$ board cannot be tiled by T-tetrominoes, although 4 divides 100, and neither can the $4 \times 6$ board. The truth is stronger: D. W. Walkup proved in 1965 that T-tetrominoes tile the $m \times n$ board exactly when 4 divides both $m$ and $n$ [@walkup1965]. The condition is sufficient, since the $4 \times 4$ tiling of @fig:tile-t-tetromino can be repeated. The proof that it is necessary is a longer argument along the edges of the tiles, and @prop:tile-t-tetromino is only its first step.

::: check chk:tile-polyominoes
1. Draw the five tetrominoes, and say how many dark cells each covers when it is placed on the chessboard colouring.
2. In the proof of @thm:tile-tromino for the $4 \times 4$ board less the cell $(3, 0)$, which three cells does the centre tromino cover?
3. Which of the boards $4 \times 6$, $4 \times 8$ and $6 \times 8$ satisfy the condition of @prop:tile-t-tetromino? Which of them can be tiled by T-tetrominoes?
:::
