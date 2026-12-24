---
title: Colourings for moves
---

A colouring also follows a piece that moves. If each move changes the colours in a known way, the colours give an invariant of the process, in the sense of Chapter 2. This section uses colourings for a solitaire game and for the knight.

## The solitaire of IMO 1993

Problem 3 of the 34th International Mathematical Olympiad, held in Istanbul in 1993, is a game on an infinite chessboard [@imo1993]. At the start, $n^2$ pieces fill an $n \times n$ block of cells, one piece in each cell. A move is a jump: a piece jumps in a row or a column over a neighbouring piece, into the empty cell directly beyond. The piece that was jumped over is removed. For which $n$ can the game end with one piece on the board?

::: proposition prop:tile-solitaire (IMO 1993, Problem 3)
The game can end with one piece exactly when $n$ is not divisible by 3.
:::

The proof has two parts: a colouring shows that $n$ divisible by 3 fails, and a construction shows that the other $n$ work.

::: proof
Colour the cell $(x, y)$ by $(x + y) \bmod 3$, as on the left of @fig:tile-solitaire. Let $a_0$, $a_1$ and $a_2$ be the numbers of pieces on the cells of the colours 0, 1 and 2. A jump uses three consecutive cells of a row or a column. The sums $x + y$ of these cells are three consecutive integers, so the three cells have the three colours. The jump removes the pieces from two of the cells and puts a piece on the third. So two of the numbers $a_0, a_1, a_2$ fall by 1 and one rises by 1. Each of the three numbers changes its parity, so the parities of $a_0 - a_1$ and $a_1 - a_2$ stay the same.

Let $n = 3m$. Each row of the block has $n$ consecutive cells, and holds $m$ cells of each colour. So at the start $a_0 = a_1 = a_2 = 3m^2$, and $a_0 - a_1$ and $a_1 - a_2$ are even. With one piece left, the numbers are 1, 0 and 0 in some order, and at least one of the two differences is odd. So no sequence of jumps leads from the start to one piece.

Now let $n$ not be divisible by 3. The construction uses one move of three jumps, shown on the right of @fig:tile-solitaire. Suppose that three pieces stand in a column, at $(x, y)$, $(x, y - 1)$ and $(x, y - 2)$, that a fourth piece stands at $(x - 1, y)$, and that the cell $(x + 1, y)$ is empty. The piece at $(x - 1, y)$ jumps to $(x + 1, y)$. The piece at $(x, y - 2)$ jumps to $(x, y)$. The piece at $(x + 1, y)$ jumps back to $(x - 1, y)$. The three pieces of the column are gone, the fourth piece is back in its place, and no other cell has changed. The same move works after any rotation or reflection of the board.

Let the block have the columns 0 to $w - 1$ and the rows 0 to $h - 1$, with $w \ge 2$ and $h \ge 4$, and let $t = h - 1$ be the top row. We clear the top three rows. For $x = w - 1, w - 2, \dots, 2$ in turn, the move above removes the pieces of column $x$ in the rows $t$, $t - 1$, $t - 2$, with the fourth piece at $(x - 1, t)$. The cell $(x + 1, t)$ is empty, since its column is already cleared or lies outside the block. Six pieces remain in the top three rows, in the columns 0 and 1. The piece at $(0, t - 3)$ removes them with six jumps: $(0, t)$ to $(2, t)$, $(0, t - 1)$ to $(2, t - 1)$, $(0, t - 3)$ to $(0, t - 1)$, $(2, t)$ to $(2, t - 2)$, $(2, t - 2)$ to $(0, t - 2)$, and $(0, t - 1)$ to $(0, t - 3)$. These end with the piece back at $(0, t - 3)$ and the block cut down to $h - 3$ rows.

Start with $n \ge 5$. Clear the top three rows of the $n \times n$ block, with $w = n$ and $h = n$. Then reflect the picture in a diagonal and clear the three right columns in the same way, with $n$ columns as the height and $n - 3 \ge 2$ rows as the width. An $(n - 3) \times (n - 3)$ block remains. Repeat until the side is 1, 2 or 4; since 3 does not divide $n$, the side never becomes 3. For the side 1 the game is over. For the side 2, the block of the cells $(0, 0)$, $(1, 0)$, $(0, 1)$, $(1, 1)$, the jumps $(0, 0)$ to $(2, 0)$, $(0, 1)$ to $(2, 1)$ and $(2, 1)$ to $(2, -1)$ leave one piece. For the side 4, the block of the cells $(x, y)$ with $0 \le x, y \le 3$, the fifteen jumps in the table below leave one piece at $(3, 3)$.
:::

A computer search found these fifteen jumps for the block of side 4. Each entry gives the cell where the jumping piece starts and the cell where it lands, and the jumps run along the rows of the table.

| Jumps | 1st | 2nd | 3rd | 4th | 5th |
| --- | --- | --- | --- | --- | --- |
| 1 to 5 | $(0, 1) \to (0, -1)$ | $(0, 2) \to (0, 4)$ | $(1, 1) \to (1, -1)$ | $(0, -1) \to (2, -1)$ | $(1, 2) \to (1, 4)$ |
| 6 to 10 | $(0, 4) \to (2, 4)$ | $(2, 0) \to (4, 0)$ | $(3, 2) \to (3, 0)$ | $(3, 3) \to (1, 3)$ | $(2, 1) \to (2, 3)$ |
| 11 to 15 | $(2, 4) \to (2, 2)$ | $(4, 0) \to (2, 0)$ | $(2, -1) \to (2, 1)$ | $(2, 1) \to (2, 3)$ | $(1, 3) \to (3, 3)$ |

::: figure fig:tile-solitaire {fig=d11-tile-solitaire}
The solitaire of IMO 1993. Left: the $6 \times 6$ block with the colour $(x + y) \bmod 3$ of each cell, 12 cells of each colour. One jump to the right leaves 11, 11 and 13 pieces on the colours 0, 1 and 2, and all three parities change. Right: three jumps remove three pieces of a column with the help of a fourth piece, which ends where it started.
:::

The program that draws @fig:tile-solitaire carries out the whole construction for each $n \le 20$ not divisible by 3, checks that every jump is legal, and checks that one piece remains. The colouring part of the proof is the usual parity argument of Chapter 2, with three colours instead of two. The construction is the larger part of the work, as it often is: the invariant says which $n$ cannot work, and only a construction shows that the others do.

## The knight on a board of four rows

A knight moves two cells in one direction and one cell in the other. A closed knight's tour of a board visits every cell once by knight moves and returns to its start by one more move. On the chessboard colouring a knight move changes $x + y$ by 1 or 3, so it always changes the colour. One colouring therefore gives one condition. The next proof uses two colourings at once.

::: proposition prop:tile-knight (No closed tour on four rows)
For no $n \ge 1$ does the $4 \times n$ board have a closed knight's tour.
:::

::: proof
Suppose that a closed tour exists. Call the cells of the rows 0 and 3 outer cells and the cells of the rows 1 and 2 inner cells, as on the right of @fig:tile-knight. A knight on an outer row moves 1 or 2 rows, so it lands on an inner row. Thus in the tour each outer cell is followed by an inner cell. The tour visits $2n$ outer and $2n$ inner cells. Each of the $2n$ outer cells is followed by an inner cell, and different outer cells are followed by different cells, so the followers are all $2n$ inner cells. So no inner cell is followed by another inner cell, and in the closed tour the outer and inner cells alternate.

The chessboard colours also alternate along the tour. So, along the tour, the outer cells are exactly the cells of one colour. But the row 0 holds cells of both colours when $n \ge 2$, and for $n = 1$ there is no knight move at all. This contradiction proves the proposition.
:::

::: figure fig:tile-knight {fig=d11-tile-knight}
Two colourings of the $4 \times 6$ board. Left: the chessboard colouring; the six knight moves from $(2, 1)$ all change the colour. Right: the outer rows 0 and 3 shaded; the three knight moves from $(1, 0)$ all end in an inner row.
:::

Neither colouring proves the proposition without the other: the chessboard colouring allows a tour with $2n$ cells of each colour, and the outer rows have exactly half of the cells. The contradiction comes from comparing the two. The same idea of two colourings appeared in @ex:tile-monomino.

::: check chk:tile-moves
1. In the $4 \times 4$ block of the solitaire, find $a_0$, $a_1$ and $a_2$. Do they forbid one piece at the end?
2. Carry out the jumps for the block of side 2, and draw the board after each jump.
3. Why does the proof of @prop:tile-knight fail for a board of five rows, with the rows 0 and 4 as the outer rows?
:::
