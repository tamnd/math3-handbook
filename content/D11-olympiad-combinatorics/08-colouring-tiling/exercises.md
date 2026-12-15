---
title: Exercises
---

::: exercise exr:tile-two-cells {level=1}
Which of these boards can be tiled by dominoes? (a) The $8 \times 8$ board less the cells $(0, 0)$ and $(3, 4)$. (b) The $8 \times 8$ board less the cells $(0, 0)$ and $(3, 5)$. (c) The $7 \times 7$ board less the cell $(0, 1)$.
:::

::: exercise exr:tile-odd-tour {level=1}
(a) A rook walks on a board with an odd number of cells, one cell at a time in a row or a column. Show that it cannot visit every cell once and return to its start by one more step. (b) Show that the $5 \times 5$ board has no closed knight's tour.
:::

::: exercise exr:tile-ten-by-ten {level=1}
(a) Can the $10 \times 10$ board be tiled by $1 \times 4$ bars? (b) Can it be tiled by T-tetrominoes? (c) Can the $10 \times 12$ board be tiled by $2 \times 4$ bricks?
:::

::: exercise exr:tile-five-tetrominoes {level=1}
Take the five tetrominoes of @chk:tile-polyominoes, one of each: the bar, the square, the T, the L and the S. They have 20 cells together. Show that they cannot tile the $4 \times 5$ board. Use the chessboard colouring.
:::

::: exercise exr:tile-tromino-four {level=1}
Use the proof of @thm:tile-tromino to tile the $4 \times 4$ board less the cell $(1, 2)$ by L-trominoes. List the cells of each tromino.
:::

::: exercise exr:tile-two-by-ten {level=1}
Find $T(2, n)$ for $n = 1, \dots, 10$. How many of the tilings of the $2 \times 10$ board use no vertical domino? How many use exactly two vertical dominoes?
:::

::: exercise exr:tile-three-table {level=1}
Use the recurrences of @prop:tile-three-by-n to find $f(n)$ and $g(n)$ for $n \le 10$. Check that $g(n) = 0$ for even $n$ and $f(n) = 0$ for odd $n$, and explain both facts by counting cells.
:::

::: exercise exr:tile-five-by-five {level=2}
Show that the $5 \times 5$ board less one cell can be tiled by dominoes exactly when the removed cell is dark, that is, when $x + y$ is even. Use a path through all cells that goes along the rows, left to right and right to left in turn.
:::

::: exercise exr:tile-monomino-build {level=2}
Tile the $8 \times 8$ board by 21 bars of $1 \times 3$ and one single cell at $(2, 2)$, as @ex:tile-monomino promises. Start with the $5 \times 5$ block of the cells $(x, y)$ with $x, y \le 4$. Explain why the other three places then also work.
:::

::: exercise exr:tile-replace {level=2}
A rectangular floor is covered by tiles of two kinds, $2 \times 2$ squares and $1 \times 4$ bars, which may lie in either direction. One tile breaks, and the only spare tile is of the other kind. Show that the floor cannot be covered again with the spare tile in place of the broken one. Look at the cells $(x, y)$ with $x$ and $y$ both even.
:::

::: exercise exr:tile-l-tetromino {level=2}
An L-tetromino is a bar of three cells with one more cell next to one end, at a right angle. Show that if the $m \times n$ board can be tiled by L-tetrominoes, then $8$ divides $mn$. Colour the columns, or the rows, dark and light in turn.
:::

::: exercise exr:tile-seven-monomino {level=2}
The $7 \times 7$ board is tiled by 16 bars of $1 \times 3$ and one single cell. (a) Use the method of @ex:tile-monomino to show that the single cell is one of the nine cells $(x, y)$ with $x$ and $y$ in $\{0, 3, 6\}$. (b) Find tilings with the single cell at $(0, 0)$ and at $(3, 3)$.
:::

::: exercise exr:tile-four-by-n {level=2 compute=true}
Use the program `examples/D11/tiling` to find $T(4, n)$ for $n \le 10$. Check that $a_n = T(4, n)$ satisfies $a_n = a_{n-1} + 5 a_{n-2} + a_{n-3} - a_{n-4}$ for $4 \le n \le 10$. Then find $T(5, 10)$, $T(6, 6)$ and $T(8, 8)$, and check the last two against @eq:tile-kasteleyn.
:::

::: exercise exr:tile-three-closed {level=2}
Let $t_k = T(3, 2k)$. Use $t_k = 4 t_{k-1} - t_{k-2}$ with $t_0 = 1$ and $t_1 = 3$ to show that
$$ t_k = \frac{(3 + \sqrt3)(2 + \sqrt3)^k + (3 - \sqrt3)(2 - \sqrt3)^k}{6}. $$
Check the formula for $k = 2$, and explain why $t_k$ is the integer nearest to $(3 + \sqrt3)(2 + \sqrt3)^k / 6$.
:::

::: exercise exr:tile-kasteleyn-two {level=2}
For $m = 2$ the formula @eq:tile-kasteleyn reads $T(2, n) = \prod_{k=1}^{\lceil n/2 \rceil} \left(1 + 4 \cos^2 \frac{\pi k}{n + 1}\right)$. Check it for $n = 1, 2, 3, 4$ by exact computation. For $n = 4$ use $\cos \frac{\pi}{5} = \frac{1 + \sqrt5}{4}$ and $\cos \frac{2\pi}{5} = \frac{\sqrt5 - 1}{4}$.
:::

::: exercise exr:tile-gomory-general {level=3}
Let $m \ge 2$ be even and $n \ge 2$. Show that the $m \times n$ board has a closed path through all cells by steps between neighbouring cells. Deduce that the board less one dark and one light cell can be tiled by dominoes.
:::

::: exercise exr:tile-tromino-five {level=3}
Show that the $5 \times 5$ board less the cell $(x, y)$ can be tiled by L-trominoes exactly when $x$ and $y$ are both even. For the necessity, look at the nine cells with both coordinates even. For the sufficiency, use the symmetries of the board to reduce to three cells.
:::

::: exercise exr:tile-integer-side-complex {level=3}
Give a second proof of @thm:tile-integer-side with the complex weight $f(x, y) = e^{2\pi i (x + y)}$. Show that the integral of $f$ over a rectangle $[a, b] \times [c, d]$ is 0 exactly when $b - a$ or $d - c$ is an integer.
:::

::: exercise exr:tile-bars-box {level=3}
A box of $a \times b \times c$ unit cubes is filled by bars of $1 \times 1 \times k$ cubes, in the three directions. Show that $k$ divides $a$, $b$ or $c$. Use the weight $\omega^{x + y + z}$ of @sec:tile-weights.
:::

::: exercise exr:tile-l-tetromino-sufficient {level=3}
Show that for $m, n \ge 2$ the $m \times n$ board can be tiled by L-tetrominoes exactly when $8$ divides $mn$. Use @exr:tile-l-tetromino, tilings of the $2 \times 4$ and $3 \times 8$ boards, and the fact that every integer $m \ge 2$ is a sum of 2s and 3s.
:::

::: exercise exr:tile-hooks {level=4 source=imo2004}
A hook is a figure of six cells: a row of three cells, one more cell under each end of the row, and one more cell under the left one of these two. Rotations and reflections of a hook are also hooks. Find all $m \times n$ boards that can be tiled by hooks. This is Problem 3 of the 45th International Mathematical Olympiad, held in Athens in 2004.
:::

## Talk about it

- A colouring proves that a tiling does not exist, and a construction proves that one does. Discuss with a friend which half was harder in @prop:tile-solitaire, in @thm:tile-tromino and in @exr:tile-tromino-five, and why.
- Teach the mutilated chessboard of @ex:tile-mutilated and then @thm:tile-gomory to a friend with a real chessboard and two coins. Let your friend place the coins, and draw the closed path together.
- A small project: extend the program `examples/D11/tiling` to count the tilings of a board with some cells removed. Find the number of domino tilings of the $8 \times 8$ board less two cells of opposite colours, for a few choices of the cells. Then compare the counts with $T(8, 8)$.
