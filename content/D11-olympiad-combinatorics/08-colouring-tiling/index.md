---
title: Colouring and tiling arguments
---

Remove two opposite corners from a chessboard, as in @fig:tile-opening. Can 31 dominoes, each the size of two squares, cover the 62 squares that remain? A search by hand finds no covering, but a search cannot easily prove that none exists. The colours of the board settle the question in two lines. Each domino covers one dark and one light square, so 31 dominoes cover 31 squares of each colour. Both removed corners are dark, so the board has 30 dark squares and 32 light squares. No covering exists.

::: figure fig:tile-opening {fig=d11-tile-opening}
The chessboard with two opposite corners removed. Both corners are dark, so 30 dark and 32 light squares remain. Each domino covers one square of each colour, so no set of dominoes covers this board.
:::

This is the pattern of the chapter. A colouring gives each square of a board a label. Each tile covers the labels in a fixed way, so the labels on the board must satisfy a condition, and a board that fails the condition cannot be tiled. When the condition holds, a construction is usually needed as well. The same method works for pieces that move on a board, since a colouring that each move changes in a known way is an invariant of Chapter 2.

Section 1 proves that the colouring is the whole story for the chessboard less two squares, by Gomory's closed path. Section 2 uses more colours, for bars of length $k$ and for bricks. Section 3 tiles with polyominoes: L-trominoes on a board of side $2^n$, and T-tetrominoes. Section 4 replaces colours by numbers, among them complex numbers, and proves that a rectangle cut into rectangles with an integer side has an integer side. Section 5 turns to moving pieces: the solitaire of IMO 1993 and the knight on a board of four rows. Section 6 counts the domino tilings of the boards of two and three rows, and gives a program for every board.

## Goals

After this chapter you can:

- prove that a board cannot be tiled by comparing the colours that the board has with the colours that each tile covers;
- choose a colouring for a given tile, with two colours, with $k$ colours along the diagonals, or with numbers that add to 0 on each tile;
- tile a board by a construction when the colouring permits it, as Gomory's path does for dominoes and the induction on quarters does for L-trominoes;
- use a colouring as an invariant of a game, as in the solitaire of IMO 1993, Problem 3, and the knight's tours on a board of four rows;
- count the domino tilings of the boards of two and three rows by recurrences, and of any board by a program that works column by column.

## Prerequisites

You need the [[process-invariant|invariants]] of Chapter 2 and the [[proof-by-induction|proofs by induction]] of F1. Section 1 reads a tiling by dominoes as a [[perfect-matching|perfect matching]] of a [[bipartite-graph|bipartite graph]] and uses a [[hamiltonian-cycle|Hamiltonian cycle]], from D1 Chapters 10 and 12. Sections 2 and 5 use [[congruence|congruences]] from F1 Chapter 9. Section 4 uses the roots of unity of school algebra, and Section 6 uses the [[linear-recurrence|linear recurrences]] and the [[fibonacci-number|Fibonacci numbers]] of D1 Chapter 6.
