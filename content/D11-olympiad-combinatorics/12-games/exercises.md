---
title: Exercises
---

::: exercise exr:cgt-take-three {level=1}
In the subtraction game with $S = \{1, 2, 3\}$, show that the P-positions are the multiples of 4. Who wins from a heap of 21, and from a heap of 40? Give a winning first move where there is one.
:::

::: exercise exr:cgt-powers-two {level=1}
A move takes a power of 2 from a heap: 1, 2, 4, 8 or more stones. Show that the P-positions are the multiples of 3.
:::

::: exercise exr:cgt-sub-25 {level=1}
In the subtraction game with $S = \{2, 5\}$, compute the Grundy values of the heaps 0 to 13. Use the test after @lem:cgt-subtraction-period to show that the values have the period 7 from the start, and list the P-positions. Find all winning moves from a heap of 100.
:::

::: exercise exr:cgt-nim-small {level=1}
Is Nim with heaps of 3, 5 and 6 a P-position? Find all winning moves from the heaps 2, 5 and 6.
:::

::: exercise exr:cgt-mex-small {level=1}
A move takes at least one stone from a heap of $n$, and at most half of them, that is at most $\lfloor n/2 \rfloor$. Compute the Grundy values of the heaps 0 to 15 by @eq:cgt-grundy. Which heaps are P-positions? Guess the rule.
:::

::: exercise exr:cgt-tetrahedron {level=1}
Play the game of @prop:cgt-polyhedron on a tetrahedron, which has four faces and three edges at each vertex. Show that the game ends with no winner, whatever the players do.
:::

::: exercise exr:cgt-wythoff-small {level=1}
List the P-positions $(a_k, b_k)$ of Wythoff's game with $b_k \le 20$, by @prop:cgt-wythoff. Then find all winning moves from $(5, 9)$.
:::

::: exercise exr:cgt-chomp-square {level=2}
Find a winning strategy for the first player in Chomp on a square board of $n$ rows and $n$ columns, $n \ge 2$. (Make the first move at $(1, 1)$, and describe the answers that follow.)
:::

::: exercise exr:cgt-chomp-two-rows {level=2}
Consider Chomp on boards of two rows, where the top row is never longer than the bottom row. Write a position as $(t, b)$, with $t$ cells in the top row and $b$ cells in the bottom row, the poisoned cell among them. Show that the P-positions are the positions with $b = t + 1$. What is the winning first move on the full board of 2 rows and $n$ columns?
:::

::: exercise exr:cgt-kayles-first {level=2}
Show without the values of Kayles that the first player wins on every row of $n \ge 1$ pins. (Use a first move that leaves two equal rows, and then a pairing strategy.)
:::

::: exercise exr:cgt-nim-sum-props {level=2}
Let $a$, $b$ and $c$ be natural numbers.

1. Show that $a + b = (a \oplus b) + 2 d$, where $d$ is the number whose binary digit in each place is 1 when both $a$ and $b$ have the digit 1 there.
2. Deduce that $a \oplus b \le a + b$, and that $a \oplus b$ and $a + b$ are both even or both odd.
3. Show that if $a \oplus b \oplus c = 0$, then the largest of $a$, $b$ and $c$ is at most the sum of the other two.
:::

::: exercise exr:cgt-dominoes {level=2}
Two players take turns to put dominoes on a board of $m$ rows and $n$ columns. Each domino covers two free cells that share a side, and the player who cannot put down a domino loses. Show that the second player wins when $m$ and $n$ are both even, and that the first player wins when $m$ is even and $n$ is odd.
:::

::: exercise exr:cgt-pegs-small {level=2}
Take $n = 4$ and $k = 2$ in @prop:cgt-pegs. For each of Alice's four first moves, give Bob's answer from the proof, and play the game to its end. Then take $n = 5$ and $k = 2$, and find all of Alice's winning first moves by a search.
:::

::: exercise exr:cgt-sum-values {level=2}
A position is the sum of a heap of 11 stones in the subtraction game with $S = \{1, 2\}$ and a heap of 12 stones in the subtraction game with $S = \{1, 3, 4\}$. Find the Grundy value of the sum and all winning moves.
:::

::: exercise exr:cgt-hex-small {level=2}
Number the rows of a Hex board from 0 at the top and the cells of each row from 0 at the left. Each row is shifted half a cell to the right of the row above, as in @fig:cgt-hex, so the cell $(r, c)$ touches $(r, c \pm 1)$, $(r - 1, c)$, $(r - 1, c + 1)$, $(r + 1, c - 1)$ and $(r + 1, c)$. The first player joins the top and the bottom.

1. On the board of 2 rows, find a first move that wins, and the answers that follow.
2. On the board of 3 rows, show that the first player wins with a first stone at the centre $(1, 1)$.
:::

::: exercise exr:cgt-rook-queen {level=2}
A rook stands on the cell $(a, b)$ of a large board, with columns and rows numbered from 0 at the bottom left. A move takes it any positive number of cells to the left or down. The player who cannot move loses.

1. Show that this game is Nim with two heaps, and find its P-positions.
2. Now a queen stands on $(a, b)$, and it may also move any number of cells diagonally down and to the left. Show that this game is Wythoff's game, and find a winning move from $(9, 14)$.
:::

::: exercise exr:cgt-grundy-code {level=2 compute=true}
Use the program examples/D11/grundy, with the function Subtraction, to compute the Grundy values of the subtraction game with $S = \{2, 5, 6\}$ for the heaps 0 to 40. Find the period, and prove it with the test after @lem:cgt-subtraction-period.
:::

::: exercise exr:cgt-nim-player {level=2 compute=true}
Write a program that plays Nim against a person. It reads the heaps, and on its turn it uses the function NimMove of examples/D11/grundy. When no move wins, it takes one stone from the largest heap and waits for a mistake. Play it from the heaps 3, 4 and 5, both as the first player and as the second.
:::

::: exercise exr:cgt-misere {level=3}
In misère Nim the rules are those of Nim, but the player who takes the last stone loses. Let a position have at least one stone. Show that it is a P-position exactly in two cases. Either some heap has at least 2 stones and the nim-sum is 0, or every heap has at most 1 stone and the number of heaps of 1 stone is odd.
:::

::: exercise exr:cgt-staircase {level=3}
Prove the claim at the end of Section 4 about the coins in a row: with the gaps $g_1, g_2, \dots$ defined there, a position is a P-position exactly when $g_1 \oplus g_3 \oplus g_5 \oplus \dots = 0$.
:::

::: exercise exr:cgt-two-moves {level=3}
Let $1 \le a < b$, and consider the subtraction game with $S = \{a, b\}$. Let $r$ be the remainder of $n$ on division by $a + b$. Show that the heap $n$ is a P-position exactly when $r < b$ and the remainder of $r$ on division by $2a$ is less than $a$. Check the rule against @exr:cgt-sub-25.
:::

::: exercise exr:cgt-wythoff-mex {level=3}
Compute the Grundy values of the positions $(a, b)$ of Wythoff's game with $a, b \le 5$. Then prove that in each row of the full table, the positions $(a, 0), (a, 1), (a, 2), \dots$ for a fixed $a$, every natural number appears exactly once.
:::

::: exercise exr:cgt-kayles-period {level=4 source=guy1956}
Let $n_0 \ge 0$ and $p \ge 1$, and suppose that $K(n + p) = K(n)$ for all $n$ with $n_0 \le n < 2 n_0 + p + 2$. Prove that $K(n + p) = K(n)$ for all $n \ge n_0$. Then use the program examples/D11/grundy to check the condition for $n_0 = 71$ and $p = 12$, and conclude that the values of Kayles have the period 12 from 71 on [@guy1956].
:::

::: exercise exr:cgt-hex-theorem {level=4 source=gale1979}
Prove @thm:cgt-hex: on a full board of Hex, exactly one of the two players has a chain that joins the sides [@gale1979].
:::

## Talk about it

- The proofs of @thm:cgt-chomp and @prop:cgt-hex-first show that a winning strategy exists, but they do not give it. Discuss with a friend whether such a proof is of any use to a player, and what it tells you about the game.
- Teach Nim to a friend with three piles of coins. Play a few games where you win from every N-position, and then ask your friend to find your rule from the binary forms of the heaps.
- A small project: use the program examples/D11/grundy to compute the values of a game of your own where a move may split a heap, as in Kayles. For example, play Kayles where a move must knock down two pins next to each other. Look for a period, which is longer than the period of Kayles, and test it as in @exr:cgt-kayles-period.
