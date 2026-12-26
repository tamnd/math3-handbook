---
title: The chessboard colouring
---

A board in this chapter is drawn on squared paper. The squares of the paper are the cells, and the cell $(x, y)$ is the unit square with its lower left corner at the point $(x, y)$, for integers $x$ and $y$. So $x$ counts the columns from the left and $y$ the rows from the bottom, both from 0. The $m \times n$ board has $m$ rows and $n$ columns: it is the set of cells $(x, y)$ with $0 \le x < n$ and $0 \le y < m$.

## Boards and tilings

::: definition def:tile-tiling (Tiling)
A board is a finite set of cells. A shape is a finite set of cells, and a tile of a shape is a copy of it moved to another place, and rotated or reflected if the problem allows. A **tiling** of a board $B$ by a set of shapes is a set of tiles of these shapes that are subsets of $B$, pairwise disjoint, and together cover $B$.
:::

::: lean def:tile-tiling
:::

So the tiles of a tiling form a [[partition|partition]] of the board. A domino is a shape of two cells with a common side, and a domino tiling is a tiling by dominoes, in either direction. The grid graph of a board $B$ has the cells of $B$ as vertices and an edge between two cells with a common side. A domino tiling of $B$ is the same thing as a [[perfect-matching|perfect matching]] of this graph. Each domino is an edge of the matching.

Colour the cell $(x, y)$ dark when $x + y$ is even and light when $x + y$ is odd. This is the chessboard colouring, and the corner $(0, 0)$ is dark. Two cells with a common side differ by 1 in one coordinate, so they have different colours. In the language of graphs, the colours split the grid graph into two parts, and the graph is [[bipartite-graph|bipartite]].

::: proposition prop:tile-balance (Dominoes balance the colours)
If a board can be tiled by dominoes, then it has as many dark cells as light cells.
:::

::: proof
Each domino covers two cells with a common side, one dark and one light. A tiling by $t$ dominoes covers $t$ dark cells and $t$ light cells, and these are all the cells of the board.
:::

::: lean prop:tile-balance
:::

::: example ex:tile-mutilated (The mutilated chessboard)
Remove the cells $(0, 0)$ and $(7, 7)$ from the $8 \times 8$ board, as in @fig:tile-opening. Both have an even sum of coordinates, so both are dark. The board had 32 cells of each colour, so 30 dark and 32 light cells remain. By @prop:tile-balance no domino tiling exists.
:::

This proof is the model of a **colouring argument**. Colour the cells of the board. Find a quantity that each tile contributes in a fixed way, here the number of dark cells minus the number of light cells, which is 0 for each domino. Add over the tiles to find what the quantity must be on a tiled board. If the board has another value, it cannot be tiled. The quantity is an invariant in the sense of Chapter 2: placing one more tile does not change the difference between what is covered and what a tiling would need.

A colouring argument proves that a tiling does not exist. It cannot prove that a tiling exists. The board of six cells $(0, 1)$, $(1, 0)$, $(1, 1)$, $(2, 1)$, $(2, 2)$, $(3, 1)$ has three dark and three light cells, but no domino tiling. The cell $(1, 0)$ has only one neighbour, $(1, 1)$, so a tiling must hold the domino on these two cells. Then the cell $(0, 1)$ has no free neighbour left. When the colouring condition holds, the question is open, and a construction or another argument must decide it.

## Gomory's theorem

For the chessboard less two cells, the colouring gives the whole answer. If the two cells have the same colour, @prop:tile-balance forbids a tiling. If they have different colours, a tiling always exists. R. E. Gomory found a proof by one closed path, which R. Honsberger published in 1973 [@honsberger1973].

::: theorem thm:tile-gomory (Gomory)
Remove one dark cell and one light cell from the $8 \times 8$ board. The 62 cells that remain can be tiled by dominoes.
:::

::: proof
Walk through the board as on the left of @fig:tile-gomory. Start at $(0, 0)$ and go right along the bottom row to $(7, 0)$. Then go back and forth through the columns 1 to 7: left along row 1, right along row 2, and so on up to row 7, which ends at $(1, 7)$. Then go down column 0 from $(0, 7)$ to $(0, 1)$, and step back to $(0, 0)$. This closed path $c_0, c_1, \dots, c_{63}$ visits each of the 64 cells once, and any two cells next to each other on the path, including $c_{63}$ and $c_0$, have a common side. In the terms of D1 Chapter 10, it is a [[hamiltonian-cycle|Hamiltonian cycle]] of the grid graph.

Neighbours on the path have different colours, so the colours alternate along it. Let the removed cells be $c_i$ and $c_j$ with $i < j$. They have different colours, so $j - i$ is odd. The path falls into two pieces: $c_{i+1}, \dots, c_{j-1}$, with $j - i - 1$ cells, and $c_{j+1}, \dots, c_{63}, c_0, \dots, c_{i-1}$, with $64 - (j - i) - 1$ cells. Both numbers are even, and a piece may be empty. Cut each piece into consecutive pairs, from one end. Each pair has a common side, so it is a domino, and the dominoes tile the board without $c_i$ and $c_j$, as on the right of @fig:tile-gomory.
:::

::: figure fig:tile-gomory {fig=d11-tile-gomory}
Gomory's proof. Left: a closed path through all 64 cells. The removed cells $(2, 1)$ and $(5, 5)$, of different colours, cut it into a solid piece and a dashed piece, each with an even number of cells. Right: the 31 dominoes cut from the two pieces.
:::

The proof uses two facts about the board: the grid graph has a closed path through all cells, and the colours alternate along each path. The first fact holds for each $m \times n$ board with $m$ even and $n \ge 2$, so Gomory's theorem holds for these boards as well (@exr:tile-gomory-general). For a board with an odd number of cells there is no closed path through all cells, since the colours alternate around it.

::: check chk:tile-chessboard
1. Can the $8 \times 8$ board less the cells $(0, 0)$ and $(0, 7)$ be tiled by dominoes? And less $(0, 0)$ and $(2, 6)$?
2. In the proof of @thm:tile-gomory, list $c_0, \dots, c_9$, and find $i$ and $j$ for the removed cells $(2, 1)$ and $(5, 5)$ of @fig:tile-gomory.
3. Why does the proof fail when the two removed cells have the same colour?
:::
