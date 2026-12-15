---
title: Symmetry and pairing
---

The labelling of @thm:cgt-zermelo solves every finite game in principle, but a game with many positions cannot be labelled by hand. A strategy that we can describe in one line is often better. The oldest such strategy copies the other player.

## Copying the other player

Two heaps of 5 stones lie on a table. A move takes any positive number of stones from one heap, and the player who takes the last stone wins. The second player wins: whenever the first player takes some stones from one heap, the second player takes as many from the other heap. After each answer the two heaps are equal again. So the first player always faces two equal heaps, and the second player always has a move. The game is finite, so the first player is the one who is stuck in the end.

This argument has three parts, and every argument of this section has the same three parts. There is a class of good positions, here the pairs of equal heaps. From a good position every move leads to a position that is not good. From such a position the strategy has a move back to a good position, and we must check that this move is legal. The player who always returns to a good position never runs out of moves, so in a finite game the other player loses.

A **pairing strategy** is a strategy of this kind where the answer to each move is its partner in a fixed pairing. The partner may be the heap on the other side, the cell opposite on the board, or the other hole of a pair. A mirror strategy pairs each move with its image under a symmetry.

::: proposition prop:cgt-round-table (Coins on a round table)
Two players take turns to put equal coins on a round table. A coin must lie flat on the table, inside its edge, and it must not overlap a coin already there. The player who cannot put down a coin loses. Then the first player has a winning strategy.
:::

::: proof
Let the table be a disc with centre $O$, and let the coins have radius $r$. The first player puts the first coin with its centre at $O$. After that, whenever the second player puts a coin with centre $C$, the first player puts a coin with centre $C'$, the point opposite $C$ through $O$. @fig:cgt-mirror shows this on the right.

We show that after each move of the first player the coins are symmetric under the half turn about $O$. This holds after the first coin. Suppose it holds, and the second player puts a coin at $C$. We check that the answer at $C'$ is legal.

- The coin at $C'$ lies on the table, since the half turn maps the table onto itself.
- It does not overlap an old coin. If it overlapped an old coin at $D$, the half turn would show that the coin at $C$ overlaps the coin at $D'$. By the symmetry, $D'$ is also the centre of an old coin, and the move at $C$ was not legal.
- It does not overlap the new coin at $C$. Two coins overlap when their centres are at distance less than $2r$. The distance from $C$ to $C'$ is $2\lvert OC \rvert$, so an overlap means $\lvert OC \rvert < r$. Then the coin at $C$ would overlap the coin at $O$.

After the answer the coins are symmetric again. So the first player always has a move. The coins do not overlap and lie in the disc, so the number of coins is at most the area of the table divided by $\pi r^2$, and the game ends. The second player is the one who cannot move.
:::

The first move matters. A coin at the centre is its own image, and it stops the second player from using the one place where the mirror move fails. The same idea, a first move that makes the position symmetric, wins Kayles in Section 6 (@exr:cgt-kayles-first).

::: figure fig:cgt-mirror {fig=d11-cgt-mirror}
Left: ten holes in pairs $(1, 2), (3, 4), \dots, (9, 10)$ and four pegs. In each row the discs are the pegs. Top: the start, where every pair is full or empty. Middle: the first player moves the peg of hole 2 to hole 7. Bottom: the second player moves the peg of hole 1 to hole 8, and every pair is full or empty again. Right: the coins on a round table. The first coin lies at the centre, and each later coin of the second player, with a number, has its answer opposite it through the centre.
:::

## Pairs of holes

::: proposition prop:cgt-pegs (Putnam 2020, Problem B2)
Let $k$ and $n$ be integers with $1 \le k < n$. Alice and Bob play a game with $k$ pegs in a line of $n$ holes. At the beginning of the game, the pegs occupy the $k$ leftmost holes. A legal move consists of moving a single peg to any vacant hole that is further to the right. The players alternate moves, with Alice playing first. The game ends when the pegs are in the $k$ rightmost holes, so whoever is next to play cannot move and therefore loses. For what values of $n$ and $k$ does Alice have a winning strategy?

This is Problem B2 of the Putnam competition of 2020 [@putnam2020]. The answer is: Alice wins exactly when $n$ or $k$ is odd.
:::

Small cases come first. For $n = 4$ and $k = 2$, Alice has four moves from the pegs in holes 1 and 2, and a short search shows that each of them loses. The program examples/D11/grundy plays all games with $n \le 12$ and confirms the answer. The search suggests the pairs of holes in @fig:cgt-mirror.

::: proof
Number the holes from 1 to $n$, left to right. A move takes a peg from a hole $p$ to an empty hole $q > p$, and the game is finite, since the sum of the numbers of the holes that hold pegs grows with each move.

Split the holes into blocks. Each block is a pair $\{h, h + 1\}$ of neighbouring holes or a single hole, and the only single holes allowed are hole 1 and hole $n$. Call a position balanced if each pair is full or empty, hole 1 is empty if it is single, and hole $n$ holds a peg if it is single.

We claim that the player who must move from a balanced position loses. Let the move go from $p$ to $q$. A peg in hole $n$ cannot move, and no peg can reach hole 1, so $p$ and $q$ lie in pairs, say $p$ in the pair $A$ and $q$ in the pair $B$. The pair $A$ holds a peg, so it is full, and $B$ has the empty hole $q$, so $B$ is empty. In particular $B \ne A$, and as $q > p$ the pair $B$ lies to the right of $A$. The answer moves the other peg of $A$ to the other hole of $B$. This hole is empty and lies to the right of every hole of $A$, so the answer is legal. After it, $A$ is empty, $B$ is full, and the position is balanced again. So the player who answers always has a move, and the player who moves from balanced positions loses in the end.

It remains to choose the blocks. The pegs start in the holes $1, \dots, k$.

- If $n$ and $k$ are both even, take the pairs $\{1, 2\}, \{3, 4\}, \dots, \{n - 1, n\}$. The start fills the first $k/2$ pairs, so it is balanced, and Alice must move from it. Bob wins.
- If $n$ and $k$ are both odd, take the pairs $\{1, 2\}, \dots, \{n - 2, n - 1\}$ and the single hole $n$. Alice moves the peg of hole $k$ to hole $n$. The pegs then fill the first $(k - 1)/2$ pairs and hole $n$, a balanced position.
- If $n$ is odd and $k$ is even, take the single hole 1 and the pairs $\{2, 3\}, \dots, \{n - 1, n\}$. Alice moves the peg of hole 1 to hole $k + 1 \le n$. The pegs then fill the holes 2 to $k + 1$, which are the first $k/2$ pairs.
- If $n$ is even and $k$ is odd, take the single holes 1 and $n$ and the pairs $\{2, 3\}, \dots, \{n - 2, n - 1\}$. Alice moves the peg of hole 1 to hole $n$. The pegs then fill the holes 2 to $k$, which are the first $(k - 1)/2$ pairs, and hole $n$.

In the last three cases Bob must move from a balanced position, and Alice wins.
:::

## Two threats at once

A pairing answers one threat with one move. A player who makes two threats with one move wins, because the other player can answer only one of them. The next problem uses this.

::: proposition prop:cgt-polyhedron (Putnam 2002, Problem B2)
Consider a polyhedron with at least five faces such that exactly three edges emerge from each of its vertices. Two players play the following game: Each player, in turn, signs his or her name on a previously unsigned face. The winner is the player who first succeeds in signing three faces that share a common vertex. Show that the player who signs first will always win by playing as well as possible.

This is Problem B2 of the Putnam competition of 2002 [@putnam2002].
:::

We use two facts about a polyhedron. The vertices and edges form a connected plane graph, so Euler's formula $v - e + f = 2$ of @thm:euler-formula holds. And two faces meet in at most one edge, so the faces across the edges of one face are all different.

::: proof
First we find a face with at least four edges. Suppose each face is a triangle. Each edge lies on two faces, so $3f = 2e$. Each edge has two ends and each vertex lies on three edges, so $3v = 2e$. Euler's formula gives $\frac{2e}{3} - e + \frac{2e}{3} = 2$, so $e = 6$ and $f = 4$. This contradicts $f \ge 5$.

So some face $A$ has $m \ge 4$ edges. Let $B_1, \dots, B_m$ be the faces across these edges, in order around $A$, with the indices taken modulo $m$. They are different faces. The edges of $A$ next to $B_i$ and $B_{i+1}$ meet at a vertex of $A$, and the three faces at this vertex are $A$, $B_i$ and $B_{i+1}$.

The first player signs $A$. The second player signs one face. Choose $i$ so that $B_{i-1}$, $B_i$ and $B_{i+1}$ are all unsigned. This is possible: if the second player signed $B_j$, take $i = j + 2$, and then $B_{i-1}$, $B_i$, $B_{i+1}$ are $B_{j+1}$, $B_{j+2}$, $B_{j+3}$, all different from $B_j$ because $m \ge 4$. The first player signs $B_i$.

Now the first player threatens to sign $B_{i-1}$, which completes the vertex of $A$, $B_{i-1}$ and $B_i$, and to sign $B_{i+1}$, which completes the vertex of $A$, $B_i$ and $B_{i+1}$. The second player has signed one face, so the next move gives the second player only two faces and no win. That move can block at most one of the two threats. The first player then signs the other face and wins.
:::

The condition of five faces is needed. On a tetrahedron the game ends with no winner (@exr:cgt-tetrahedron).

::: check chk:cgt-pairing
1. In the game of two heaps, the heaps hold 5 and 8 stones. Who wins, and with which first move?
2. In the proof of @prop:cgt-round-table, why does the first player put the first coin at the centre?
3. For $n = 7$ and $k = 3$ in @prop:cgt-pegs, what is Alice's first move, and what are the blocks?
4. In the proof of @prop:cgt-polyhedron, why must the face $A$ have at least four edges and not three?
:::
