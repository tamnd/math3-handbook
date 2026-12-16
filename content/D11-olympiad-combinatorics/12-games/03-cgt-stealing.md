---
title: Strategy stealing
---

For some games we can prove that the first player wins and still have no idea how. The proof assumes that the second player has a winning strategy, and then lets the first player use that same strategy against its owner. This is **strategy stealing**. It needs one property of the game: an extra move, or an extra piece on the board, never hurts the player who has it.

## Tic-tac-toe on any board

Take any finite set of cells and some subsets of it, the lines. Two players take turns to claim an unclaimed cell. The first player to own all cells of a line wins, and if all cells are claimed and no one has won, the game is a draw. Tic-tac-toe has 9 cells and 8 lines. The game of $k$ in a row on an $m \times n$ board has the rows of $k$ neighbouring cells across, down and along the diagonals as lines. These games are partisan, since each player has marks of a different kind.

::: proposition prop:cgt-tic-tac-toe (The first player does not lose)
In such a game the second player has no winning strategy. So the first player can force a win or a draw.
:::

::: proof
Suppose the second player has a winning strategy $\sigma$. The first player plays as follows. On the first move, claim any cell, and call it the extra cell. From then on, pretend that the extra cell is unclaimed and that you are the second player, and answer each move of the opponent by the move that $\sigma$ gives. If $\sigma$ asks for the extra cell, which you own already, claim any free cell instead, and let it be the new extra cell. If no cell is free, the game is over.

At each moment the first player owns the cells of the pretend second player and one extra cell, and the opponent owns exactly the cells of the pretend first player. So every move is legal. An extra cell never hurts: owning more cells can only complete more lines, and it takes nothing from the opponent. In the pretend game $\sigma$ wins, so the pretend second player completes a line first. In the real game the first player then completes a line no later, and the opponent no earlier. So this strategy wins for the first player against every play of the second player.

Now let the second player use $\sigma$ against this strategy. Both strategies win against every play, and two players cannot both win the same play. This contradiction shows that $\sigma$ does not exist. By the form of Zermelo's theorem for games with draws, after @thm:cgt-zermelo, the first player can then force at least a draw.
:::

For tic-tac-toe on 9 cells, both players can force a draw. The program examples/D11/tictactoe proves it by a search of all 5478 positions that a play can reach. The proof above says nothing about which of the two results holds for a larger board.

## Chomp

A bar of chocolate has $m$ rows and $n$ columns of cells. The cell in the bottom left corner is poisoned. Two players take turns to choose a cell that is still there and eat it, together with all cells above it and to its right. The player who must eat the poisoned cell loses. In the language of Section 1, the poisoned cell may not be chosen, and the player who cannot move loses. D. Gale described this game in 1974 [@gale1974], and it was named Chomp later.

Write the cells as pairs $(x, y)$, with $x$ the column from the left and $y$ the row from the bottom, both from 0. The move at $(a, b)$ removes every cell $(x, y)$ with $x \ge a$ and $y \ge b$, the block of the move. Chomp is impartial, and it is finite, since each move removes at least one cell. @fig:cgt-chomp shows a move on a board with 4 rows and 7 columns on the left.

::: theorem thm:cgt-chomp (The first player wins Chomp)
On every board of $m$ rows and $n$ columns other than the single cell, $m = n = 1$, the full board is an N-position.
:::

::: proof
Let $c = (n - 1, m - 1)$ be the cell in the top right corner. It is not the poisoned cell, since the board has more than one cell. So the first player may choose it, and the move eats only $c$. Let $X$ be the board without $c$.

By @thm:cgt-zermelo, $X$ is a P-position or an N-position. If $X$ is a P-position, the full board has an option that is a P-position, and it is an N-position.

If $X$ is an N-position, then $X$ has an option $Y$ that is a P-position, reached by a move at some cell $(a, b)$. The block of $(a, b)$ contains $c$, since $n - 1 \ge a$ and $m - 1 \ge b$. So the move at $(a, b)$ on the full board removes the same cells, $c$ among them, and gives $Y$ as well. Again the full board has an option that is a P-position, and it is an N-position.
:::

::: figure fig:cgt-chomp {fig=d11-cgt-chomp}
Chomp on 4 rows and 7 columns, with the poisoned cell crossed. Left: the move at the cell in column 3 and row 1 removes the shaded block. Middle: the first move of the proof of @thm:cgt-chomp eats the top right cell. Right: an answer at the same cell as on the left. The top right cell, dark, is already gone, but the block of the answer contains it, so the board after the answer is the board after a first move at that cell.
:::

The first player steals the answer to the corner move. If the answer is good, the first player could have made it as the first move. The proof shows that a winning first move exists, but not which one. For square boards and for boards of two rows, the winning move is known (@exr:cgt-chomp-square, @exr:cgt-chomp-two-rows). For a general rectangle, no rule for the winning move is known.

## Hex

Hex is played on a board shaped like a rhombus, with $n$ rows of $n$ hexagonal cells. Each player owns two opposite sides of the board: the first player the top and the bottom, the second player the left and the right. The players take turns to put a stone of their own kind on an empty cell. The first player wins by a chain of stones of the first kind, each next to the one before, from the top side to the bottom side. The second player wins by such a chain from the left side to the right side.

The game has no draw. The next fact is the Hex theorem.

::: theorem thm:cgt-hex (The Hex theorem)
When every cell of the board holds a stone, exactly one of the two players has a chain that joins the two sides of that player.
:::

D. Gale gave a proof by a walk along the edges between the two kinds of stones, and he showed that the theorem is equivalent to the fixed-point theorem of Brouwer in the plane [@gale1979]. We leave the proof to @exr:cgt-hex-theorem. The program of @fig:cgt-hex checks the theorem on 2000 random full boards with 7 rows.

::: figure fig:cgt-hex {fig=d11-cgt-hex}
Two full boards of Hex with 7 rows of 7 cells. The first player owns the dark cells and the top and bottom sides, drawn as solid lines. The second player owns the light cells and the left and right sides, drawn dashed. Left: a chain of dark cells, marked by dots, joins the top and the bottom. Right: a chain of light cells joins the left and the right. On each board only one of the players has such a chain.
:::

::: proposition prop:cgt-hex-first (The first player wins Hex)
On every board of $n$ rows of $n$ cells, the first player has a winning strategy.
:::

::: proof
A play ends after at most $n^2$ moves, when the board is full or a player has won. By @thm:cgt-hex it cannot end in a draw. So by Zermelo's theorem one of the players has a winning strategy.

Suppose the second player has one. The first player steals it as in the proof of @prop:cgt-tic-tac-toe. Put a stone anywhere, then play the strategy of the second player and ignore the extra stone. When the strategy asks for the cell of the extra stone, put a stone anywhere else. An extra stone never hurts in Hex, since it can only add to the chains of its owner. So the stolen strategy wins for the first player, against every play. Then the two strategies would both win when they play each other, which is impossible. So the first player has the winning strategy.
:::

The winning strategy is known for small boards only. On the board with 2 rows and on the board with 3 rows, a first stone in the right place wins quickly (@exr:cgt-hex-small). For large boards, no one knows a winning first move.

::: check chk:cgt-stealing
1. Why does the proof of @thm:cgt-chomp fail on the board with a single cell?
2. On a board of 1 row and $n \ge 2$ cells of Chomp, what is the winning move?
3. In the proof of @prop:cgt-tic-tac-toe, why is it a problem only when $\sigma$ asks for the extra cell, and not for another cell that the first player owns?
4. Where does the proof of @prop:cgt-hex-first use @thm:cgt-hex?
:::
