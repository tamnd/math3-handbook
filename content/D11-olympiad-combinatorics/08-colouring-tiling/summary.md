---
title: Summary
---

- A colouring argument colours the cells, finds a quantity that each tile adds in a fixed way, and compares the total with the value on the board. Dominoes cover one dark and one light cell, so the mutilated chessboard cannot be tiled (@ex:tile-mutilated).
- A colouring proves that no tiling exists. A construction is needed for the other direction. The chessboard less one dark and one light cell can always be tiled, by cutting a closed path through all cells (@thm:tile-gomory).
- The colouring $(x + y) \bmod k$ shows that $1 \times k$ bars tile the $a \times b$ board exactly when $k$ divides $a$ or $b$ (@thm:tile-bars). A second colouring along the other diagonals locates a missing cell (@ex:tile-monomino).
- L-trominoes tile the board of side $2^n$ less any cell, by an induction on the four quarters (@thm:tile-tromino). T-tetrominoes upset the chessboard balance by 2 each, so a tiling has an even number of them and $8$ divides $mn$ (@prop:tile-t-tetromino).
- A weight that is 0 on every tile is 0 on every tiled board (@prop:tile-weights). The complex weight $\omega^{x + y}$ turns the count of colours into two geometric sums. A checkerboard of half units proves that a rectangle cut into rectangles with an integer side has an integer side (@thm:tile-integer-side).
- A colouring that each move changes in a known way is an invariant of the moves. The colouring $(x + y) \bmod 3$ settles the solitaire of IMO 1993 (@prop:tile-solitaire), and two colourings together exclude a closed knight's tour on four rows (@prop:tile-knight).
- The domino tilings of the board of two rows are counted by the Fibonacci numbers. Those of three rows satisfy $T(3, n) = 4 T(3, n - 2) - T(3, n - 4)$, by a second count for the board less a corner (@prop:tile-three-by-n). A program that fills one column at a time counts the tilings of any board (@alg:tile-count), and the formula of Kasteleyn, Temperley and Fisher gives them as a product of cosines.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $T(m, n)$ | the number of domino tilings of the board of $m$ rows and $n$ columns | @sec:tile-counting |
