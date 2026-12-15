---
title: Games, strategy stealing and the Sprague-Grundy theorem
---

A heap holds 4 stones. Two players take turns, and a turn takes one stone or two stones. The player who takes the last stone wins. Who wins, and how? @fig:cgt-opening answers this question in two ways. On the left, the tree of all plays from 4 is labelled from the leaves up. A heap of 0 is lost for the player who must move, and a heap is won when some move leads to a lost heap. On the right, the same labels sit on a row of heaps, and the lost heaps are 0, 3 and 6. The first player wins from 4 by taking one stone and leaving 3.

::: figure fig:cgt-opening {fig=d11-cgt-opening}
Left: the tree of all plays from a heap of 4 when a move takes one or two stones. Each node is a heap, and its children are the heaps after one move. A leaf 0 is marked P, a node with a child marked P is marked N, and a node whose children are all marked N is marked P. Right: the heaps 0 to 7 with an arrow for each move. The heaps marked P are the multiples of 3.
:::

The olympiads ask about games of this kind often. Two players move in turn, both see everything, and there is no chance. Such a game has no luck in it, so one of the players can force the result. The questions are which player, and with what strategy. Sometimes we find the strategy, and sometimes we only prove that it exists.

Section 1 sets up the positions of a game and labels them as wins and losses for the player to move. Section 2 wins games by symmetry: the second player copies the moves of the first, or answers each move with its partner. Section 3 proves that the first player wins some games, Chomp and Hex among them, with no idea of a winning move. Section 4 solves Nim, the game of several heaps, by writing the heaps in binary. Section 5 proves the Sprague-Grundy theorem, which turns every game of a wide class into a heap of Nim and solves the sums of such games. Section 6 computes these heaps for some well-known games, and finds the golden ratio in Wythoff's game.

## Goals

After this chapter you can:

- label the positions of a finite game as P-positions and N-positions, and find a winning move from an N-position;
- win a game by symmetry or by a pairing of the moves, and check that the answer move is always legal;
- prove by strategy stealing that the first player wins Chomp and Hex, or does not lose a game such as tic-tac-toe;
- solve Nim with the nim-sum, and find a winning move from the binary digits of the heaps;
- compute Grundy values with the mex rule, and solve a sum of games with the Sprague-Grundy theorem;
- find the period of a subtraction game, and use the values of Kayles and the P-positions of Wythoff's game.

## Prerequisites

You need [[proof-by-induction|induction]] and [[strong-induction|strong induction]], [[proof-by-contradiction|proof by contradiction]], the [[well-ordering-principle|well-ordering principle]] and the [[base-representation|binary form]] of a natural number. From Chapter 2 you need the [[state-graph|state graph]] of @def:ivt-state-graph. Section 2 uses Euler's formula for plane graphs (@thm:euler-formula), and Section 6 uses the [[golden-ratio|golden ratio]] $\phi$ of @def:golden-ratio.
