---
title: Invariants
---

In the fifteen puzzle, fifteen numbered tiles and one empty cell fill a four by four box, and a move slides a tile into the empty cell. In 1880 the puzzle swept the United States and then Europe. Many of the boxes were sold with the tiles 14 and 15 swapped, as on the right of @fig:ivt-opening, and the task was to put them in order. Thousands of people tried for hours. Nobody succeeded, and Section 5 shows that nobody can.

::: figure fig:ivt-opening {fig=d11-ivt-opening}
The fifteen puzzle. Left: the solved position. Right: the same position with the tiles 14 and 15 swapped. No sequence of moves turns the right board into the left one.
:::

To show that a position can be reached, we show the moves. To show that it cannot be reached, we need something else, since we cannot try every sequence of moves. The usual tool is an invariant: a quantity that no move changes. If the quantity has one value at the start and another value at the target, the target cannot be reached.

Section 1 sets up the language: the states of a process, the moves between them and the graph that they form. Sections 2 to 4 find invariants of three kinds: a parity, a remainder or a weighted sum, and an algebraic expression such as a product. Section 5 finds the parity of a permutation and settles the fifteen puzzle. Section 6 asks the converse question: when an invariant has the same value at two states, can we get from one to the other?

## Goals

After this chapter you can:

- describe a process by its states and moves, and draw its state graph;
- prove that a state cannot be reached by finding an invariant that separates it from the start;
- look for an invariant among parities, remainders, weighted sums, sums of squares and products;
- count the inversions of a permutation and use their parity;
- decide which positions of the fifteen puzzle and the 8-puzzle can be solved;
- prove that an invariant is complete, by giving moves between any two states with the same value.

## Prerequisites

You need [[equivalence-relation|equivalence relations]] with their [[equivalence-class|classes]] from F1 Chapter 6, [[proof-by-induction|proof by induction]] from F1 Chapter 7, and [[congruence|congruences]] and [[residue-class|residue classes]] from F1 Chapter 9. From D1 you need [[permutation|permutations]] (Chapter 2) and the [[cycle-decomposition|cycle decomposition]] of a permutation (Chapter 8). You also need the language of graphs from D1: the [[vertex-degree|degree]] of a vertex and the handshake lemma, @thm:handshake (Chapter 9), [[walk|walks]], [[connected-component|connected components]] and [[breadth-first-search|breadth-first search]] (Chapter 10). Section 1 links invariants to the [[loop-invariant|loop invariants]] of D1 Chapter 16.
