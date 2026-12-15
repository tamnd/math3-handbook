---
title: Solutions
---

## Check yourself

::: answer chk:cgt-positions
1. The number 15 is a multiple of 3, so the heap of 15 is a P-position, and no move wins.
2. The P-positions are the heaps with the remainder 0 or 2 on division by 7. From 20, with the remainder 6, take 4 and leave 16. From 26, with the remainder 5, take 3 and leave 23.
3. The player to move from a terminal position has no move, so under normal play this player loses. The player who made the last move wins, and this is what a P-position means.
4. Here $n = 5! + 4 = 124$. A move to a heap of at most 3 takes 121, 122, 123 or 124 stones, so one more than the number taken would be 122, 123, 124 or 125. These are $2 \cdot 61$, $3 \cdot 41$, $4 \cdot 31$ and $5^3$, and none of them is a prime.
:::

::: answer chk:cgt-pairing
1. The heaps differ, so the first player wins by taking 3 stones from the heap of 8. This leaves two heaps of 5.
2. The answer at $C'$ fails only when the new coin overlaps the coin at $C$. The two coins overlap when $|CC'| < 2r$, that is, when $|OC| < r$, and then the coin at $C$ covers the centre. The first coin at the centre makes this impossible, since a later coin cannot overlap it.
3. Both $n$ and $k$ are odd. The blocks are the pairs $\{1, 2\}$, $\{3, 4\}$, $\{5, 6\}$ and the single hole 7. Alice moves the peg of hole 3 to hole 7, and the pegs are then in the holes 1, 2 and 7.
4. If every face has three edges, the count in the proof gives $f = 4$, against the condition $f \ge 5$. The double threat also needs $m \ge 4$: with $m = 3$ the faces $B_{j+1}$, $B_{j+2}$, $B_{j+3}$ would include $B_j$.
:::

::: answer chk:cgt-stealing
1. On the single cell the corner cell $c$ is the poisoned cell, and the first player may not choose it. The first player has no move and loses.
2. Eat the cell next to the poisoned one. The whole row except the poisoned cell goes, and the second player has no move.
3. A cell that $\sigma$ asks for must be free in the pretend game. All the cells of the pretend second player are cells that the first player claimed by following $\sigma$, so $\sigma$ never asks for them again. The extra cell is the only cell that is free in the pretend game but owned in the real game.
4. At the start of the proof, to rule out a draw: a full board always holds a chain for one of the players, so every play has a winner. Then Zermelo's theorem gives a winning strategy to one of the players. The stealing part uses only the fact that an extra stone never hurts.
:::

::: answer chk:cgt-nim
1. $5 \oplus 6 = 101 \oplus 110 = 011 = 3$. $12 \oplus 10 = 1100 \oplus 1010 = 0110 = 6$. $1 \oplus 2 \oplus 3 = 0$.
2. $3 \oplus 4 \oplus 5 = 2 \ne 0$, so it is an N-position. Only the heap of 3 has the digit 1 in the place 2, so the only winning move reduces it to $3 \oplus 2 = 1$.
3. Above the leading digit of $s$, the numbers $a_i$ and $a_i \oplus s$ agree. In the place of the leading digit, $a_i$ has the digit 1 and $a_i \oplus s$ has 0. The first place where two numbers differ decides which is larger.
4. The nim-sum is $a \oplus b \oplus (a \oplus b) = 0$, so the position is a P-position by @thm:cgt-bouton.
:::

::: answer chk:cgt-sprague-grundy
1. $\operatorname{mex} \{0, 2, 3\} = 1$, $\operatorname{mex} \{0, 1, 2\} = 3$ and $\operatorname{mex} \{4\} = 0$.
2. The values of the heaps 0 to 9 are $0, 1, 0, 1, 2, 3, 2, 0, 1, 0$. The value 0 appears at 0, 2, 7 and 9, the P-positions of @ex:cgt-one-three-four.
3. A winning move goes to a vertex of value 0. The top vertex has one such arrow, to the vertex of value 0 in the middle level.
4. The value is $(4 \bmod 3) \oplus (6 \bmod 4) = 1 \oplus 2 = 3$. In $G$, $1 \oplus 3 = 2 > 1$, so no winning move goes there. In $H$, $2 \oplus 3 = 1 < 2$, so move from 6 to 5, of value 1. The new position $(4, 5)$ has the value $1 \oplus 1 = 0$.
:::

::: answer chk:cgt-computing
1. The values are $0, 1, 2, 3, 0, 1, 2, 3, 0$. The windows $w_0$ and $w_4$ are both $(0, 1, 2)$, so the period is 4 from the start.
2. Here $K(4) \oplus K(7) = 1 \oplus 2 = 3$. In the row of 7, knock down the third and fourth pins. This leaves rows of 2 and 3, with $K(2) \oplus K(3) = 1$, and the whole position has the value $1 \oplus 1 = 0$.
3. $a_6 = \lfloor 9.70\dots \rfloor = 9$ and $b_6 = 15$; $a_7 = \lfloor 11.32\dots \rfloor = 11$ and $b_7 = 18$. The differences are 6 and 7.
4. Here $4 = a_3$ and $6 < b_3 = 7$. So $d = 2$, and the move takes 1 stone from each heap and reaches $(3, 5) = (a_2, b_2)$.
:::

## Exercises

::: solution exr:cgt-take-three
Let $P$ be the set of multiples of 4. A move from $4q$ takes 1, 2 or 3 stones and leaves a number that is not a multiple of 4. From $4q + r$ with $r \in \{1, 2, 3\}$, the move that takes $r$ stones reaches $4q$. The terminal heap 0 lies in $P$. By the argument of Section 1, $P$ is the set of P-positions. The heap of 21 is an N-position, and the first player takes 1 stone. The heap of 40 is a P-position, and the second player wins.
:::

::: solution exr:cgt-powers-two
A power of 2 leaves the remainder 1 or 2 on division by 3, never 0. So a move from a multiple of 3 never reaches a multiple of 3. From $3q + 1$ take 1 stone, and from $3q + 2$ take 2 stones. The terminal heap 0 is a multiple of 3, so the multiples of 3 are the P-positions.
:::

::: solution exr:cgt-sub-25
The heaps 0 and 1 have no move. Then each value is the mex of the values 2 and 5 places back, where they exist. The values of the heaps 0 to 13 are
$$ 0, 0, 1, 1, 0, 2, 1, 0, 0, 1, 1, 0, 2, 1 . $$
The windows of length 5 at 0 and at 7 are both $(0, 0, 1, 1, 0)$, so by the test the values have the period 7 from the start. The P-positions are the heaps with the remainder 0, 1 or 4 on division by 7. The heap of 100 has the remainder 2. Taking 2 stones leaves 98, with the remainder 0, and taking 5 stones leaves 95, with the remainder 4. Both moves win.
:::

::: solution exr:cgt-nim-small
$3 \oplus 5 \oplus 6 = 011 \oplus 101 \oplus 110 = 000$, so the heaps 3, 5 and 6 form a P-position. For the heaps 2, 5 and 6 the nim-sum is $010 \oplus 101 \oplus 110 = 001 = 1$. Only the heap of 5 has the digit 1 in the place 1, so the only winning move takes 1 stone from it and leaves 2, 4 and 6.
:::

::: solution exr:cgt-mex-small
The heap $n$ has the options $n - 1, \dots, n - \lfloor n/2 \rfloor$. The values of the heaps 0 to 15 are
$$ 0, 0, 1, 0, 2, 1, 3, 0, 4, 2, 5, 1, 6, 3, 7, 0 . $$
The P-positions among them are 0, 1, 3, 7 and 15. The guess is that the P-positions are the numbers $2^j - 1$. The list suggests more: $\mathcal{G}(2k) = k$ and $\mathcal{G}(2k + 1) = \mathcal{G}(k)$, and a proof by induction on $n$ confirms both rules.
:::

::: solution exr:cgt-tetrahedron
Each vertex of a tetrahedron lies on three faces, the faces other than the face opposite it. There are four faces, and the players sign them in turn, so each player signs exactly two faces. Three faces at a vertex need three signatures of one player, so no one wins. The game ends when all four faces are signed.
:::

::: solution exr:cgt-wythoff-small
The pairs with $b_k \le 20$ are $(0, 0)$, $(1, 2)$, $(3, 5)$, $(4, 7)$, $(6, 10)$, $(8, 13)$, $(9, 15)$, $(11, 18)$ and $(12, 20)$, for $k = 0$ to $8$. From $(5, 9)$: since $5 = b_2$, the move that takes 6 stones from the second heap reaches $(5, 3)$, a P-position. No other move wins. The only pair of $W$ with 9 is $(9, 15)$ up to order, and 15 is not below 5. A move from both heaps keeps the difference 4, and the only pair of $W$ with the difference 4 is $(6, 10)$, which is not below $(5, 9)$.
:::

::: solution exr:cgt-chomp-square
The first player eats $(1, 1)$. This removes every cell except the bottom row and the left column, an L with two arms of $n - 1$ cells each next to the poisoned cell. Now every move is at a cell $(j, 0)$ or $(0, j)$ with $j \ge 1$, and it cuts one arm down to $j - 1$ cells. The first player answers a move at $(j, 0)$ by the move at $(0, j)$, and a move at $(0, j)$ by the move at $(j, 0)$. The answer is legal, since the other arm still has $j$ cells or more. After each answer the two arms have equal length again. The game is finite, so the second player is the one who meets two empty arms, with only the poisoned cell left, and loses.
:::

::: solution exr:cgt-chomp-two-rows
A move at $(a, 1)$ with $a < t$ gives $(a, b)$. A move at $(a, 0)$ with $1 \le a < b$ gives $(\min(t, a), a)$. The terminal position is $(0, 1)$, with $b = t + 1$.

From $(t, t + 1)$ a move gives $(a, t + 1)$ with $a < t$, where $b - t \ge 2$, or $(a, a)$ with $a \le t$, where $b - t = 0$. Neither has $b = t + 1$.

From $(t, b)$ with $b \ne t + 1$, either $b \ge t + 2$ or $b = t \ge 1$. In the first case the move at $(t + 1, 0)$ gives $(t, t + 1)$. In the second case the move at $(t - 1, 1)$ gives $(t - 1, t)$. So the positions with $b = t + 1$ are the P-positions. The full board is $(n, n)$, and the winning first move eats the top right cell $(n - 1, 1)$.
:::

::: solution exr:cgt-kayles-first
If $n$ is odd, the first player knocks down the middle pin. If $n$ is even, the first player knocks down the two middle pins. Either way two equal rows are left, one on each side. Pair each pin of the left row with the pin in the same place of the right row. When the second player knocks down one or two pins in one row, the first player knocks down their partners in the other row. The partners are still standing, since the two rows were equal before the move, and the partners of two neighbouring pins are neighbours. So the answer is legal, and after it the rows are equal again. The first player never runs out of moves, so the second player loses.
:::

::: solution exr:cgt-nim-sum-props
1. Let $a_i$ and $b_i$ be the digits of $a$ and $b$ in the place $2^i$. Then $a_i + b_i = (a_i \oplus b_i) + 2 a_i b_i$, which we check for the four pairs of digits. Multiply by $2^i$ and add over all places.
2. As $d \ge 0$, $a \oplus b \le a + b$. The difference $2d$ is even.
3. If $a \oplus b \oplus c = 0$, then $c = a \oplus b \le a + b$. In the same way $a \le b + c$ and $b \le a + c$.
:::

::: solution exr:cgt-dominoes
Let $O$ be the centre of the board, and let the image of a cell be its image under the half turn about $O$. Then a domino $D$ has a domino $D'$ as its image.

Both even: the second player answers each domino $D$ by $D'$. Then the covered cells form a set that the half turn maps to itself after each answer. Before the move $D$ this holds, so the cells of $D'$ are free, since $D$ was free. We must check that $D$ and $D'$ share no cell. A cell is never its own image, because $O$ is a corner of cells and not the centre of a cell. If $D$ held a cell $c$ and its image, then $D$ would be these two cells, and $O$ would be the midpoint of the side between them. But $O$ is a corner of cells. So the answer is legal, and the second player never runs out of moves.

$m$ even and $n$ odd: now $O$ is the midpoint of the side between the two middle cells of the middle column. The first player covers these two cells with a domino, which is its own image, and then answers each domino $D$ by $D'$. As before, $D'$ is free. If $D$ and $D'$ shared a cell, then $D$ would be the middle domino, which is already on the board. So the first player wins.
:::

::: solution exr:cgt-pegs-small
For $n = 4$ and $k = 2$ the blocks are the pairs $\{1, 2\}$ and $\{3, 4\}$. Alice's moves $1 \to 3$, $1 \to 4$, $2 \to 3$, $2 \to 4$ have the answers $2 \to 4$, $2 \to 3$, $1 \to 4$, $1 \to 3$. Each answer puts the pegs in the holes 3 and 4, and Alice cannot move.

For $n = 5$ and $k = 2$, the search finds one winning move, $1 \to 3$, as in the proof. Each of the other five moves has an answer that wins for Bob. Against $1 \to 4$ he plays $2 \to 5$, against $1 \to 5$ he plays $2 \to 4$, against $2 \to 4$ he plays $1 \to 5$, and against $2 \to 5$ he plays $1 \to 4$. Each of these four answers ends the game. Against $2 \to 3$ he plays $1 \to 2$, which leaves Alice in the balanced position of the proof with the pegs in the holes 2 and 3.
:::

::: solution exr:cgt-sum-values
The heap of 11 has the value $11 \bmod 3 = 2$. The heap of 12 has the remainder 5 on division by 7, so its value is 3, from the values $0, 1, 0, 1, 2, 3, 2$. The sum has the value $2 \oplus 3 = 1$, so it is an N-position. In the first part, $2 \oplus 1 = 3 > 2$, so no winning move goes there. In the second part, $3 \oplus 1 = 2 < 3$, and we need an option of value 2. The options of 12 are 11, 9 and 8, with the values 2, 0 and 1. So the only winning move takes 1 stone from the heap of 12.
:::

::: solution exr:cgt-hex-small
1. The first player puts a stone on $(0, 1)$. It lies in the top row and touches $(1, 0)$ and $(1, 1)$, which form the bottom row. The second player can take only one of them, and the first player takes the other and has a chain. The first stone on $(1, 0)$ wins in the same way.
2. The centre $(1, 1)$ touches $(0, 1)$ and $(0, 2)$ in the top row, and $(2, 0)$ and $(2, 1)$ in the bottom row. Pair $(0, 1)$ with $(0, 2)$, and $(2, 0)$ with $(2, 1)$. When the second player takes a cell of a pair, the first player takes the other cell of the pair, and otherwise any free cell. In the end the first player owns a top cell and a bottom cell next to the centre, and these three stones form a chain. A search of the board shows that the winning first moves are $(0, 2)$, $(1, 0)$, $(1, 1)$, $(1, 2)$ and $(2, 0)$.
:::

::: solution exr:cgt-rook-queen
1. A move lowers one of the numbers $a$ and $b$ by a positive amount, as in Nim with the heaps $a$ and $b$. The P-positions are the cells with $a = b$, the diagonal through $(0, 0)$.
2. A diagonal move lowers both numbers by the same amount. These are the moves of Wythoff's game. From $(9, 14)$: here $9 = a_6$ and $14 < b_6 = 15$. So $d = 5$, and the queen moves one cell diagonally to $(8, 13) = (a_5, b_5)$.
:::

::: solution exr:cgt-grundy-code
The call Values(41, Subtraction([]int{2, 5, 6})) gives the values
$$ 0, 0, 1, 1, 0, 2, 1, 3, 0, 2, 1 $$
for the heaps 0 to 10, and then the same block again and again. The largest move is 6, and the windows of length 6 at 0 and at 11 are both $(0, 0, 1, 1, 0, 2)$. By the test the period is 11 from the start. The P-positions are the heaps with the remainder 0, 1, 4 or 8 on division by 11.
:::

::: solution exr:cgt-nim-player
The program keeps the heaps in a slice. On its turn it calls NimMove. If the result is ok, it sets the heap $i$ to the new size. If not, it finds the largest heap and takes one stone from it. Then it prints the heaps and reads the move of the person, and it checks that the move takes at least one stone from one heap. From the heaps 3, 4 and 5 the nim-sum is 2. As the first player the program reduces the heap of 3 to 1 and wins. As the second player it wins unless the person finds this move.
:::

::: hint exr:cgt-misere
Call a position good if it has a stone and is of one of the two kinds in the statement. Check the two conditions of Section 1 with one change: a move that takes the last stone loses, so it never counts as a move into a good position. If some heap has at least 2 stones and the nim-sum is 0, then at least two heaps have at least 2 stones. So after any move some heap still has at least 2 stones, and the nim-sum is not 0. From a bad position where exactly one heap has at least 2 stones, reduce that heap to 0 or 1 so that an odd number of heaps of 1 stone remain. From the other bad positions, play the move of Nim.
:::

::: hint exr:cgt-staircase
Let $s = g_1 \oplus g_3 \oplus g_5 \oplus \dots$, and call a position good if $s = 0$. A move of coin $i$ by $t$ squares lowers $g_i$ by $t$ and, for $i \ge 2$, raises $g_{i-1}$ by $t$. Exactly one of $i$ and $i - 1$ is odd, so the move changes exactly one odd gap, and $s$ changes. From a position with $s \ne 0$, choose an odd $j$ as in the proof of @thm:cgt-bouton with $g_j \oplus s < g_j$, and move coin $j$ to the left by $g_j - (g_j \oplus s)$ squares. This is legal, since coin $j$ has $g_j$ free squares to its left. The terminal position has all gaps 0.
:::

::: solution exr:cgt-two-moves
Call $n$ good if $r < b$ and $r \bmod 2a < a$. The heap 0 is good. Write $r = 2aq + u$ with $0 \le u < 2a$.

*From a good $n$, every move leads to a heap that is not good.* Here $u < a$. Take $a$ stones. If $r \ge a$, the new remainder is $r - a$, and $q \ge 1$, so $r - a = 2a(q - 1) + (a + u)$ has $(r - a) \bmod 2a = a + u \ge a$. If $r < a$, the new remainder is $r - a + (a + b) = r + b \ge b$. Take $b$ stones. As $r < b$, the new remainder is $r + a$. If $r + a \ge b$ it is not good; otherwise $r + a = 2aq + (a + u)$ has $(r + a) \bmod 2a = a + u \ge a$.

*From a heap that is not good, some move leads to a good heap.* If $r \ge b$, take $b$ stones. The legal move leaves the remainder $r - b < a$, which is less than $b$ and less than $a$ on division by $2a$. If $r < b$ and $u \ge a$, then $r \ge a$, and we take $a$ stones. The remainder $r - a$ is less than $b$, and $(r - a) \bmod 2a = u - a < a$.

By the argument of Section 1, the good heaps are the P-positions. For $S = \{2, 5\}$ the rule asks $r < 5$ and $r \bmod 4 < 2$ with $r = n \bmod 7$, which gives $r \in \{0, 1, 4\}$, as in @exr:cgt-sub-25.
:::

::: solution exr:cgt-wythoff-mex
The rows $a = 0$ to $5$ for $b = 0$ to $5$ are

| $a$ | $b = 0$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| 0 | 0 | 1 | 2 | 3 | 4 | 5 |
| 1 | 1 | 2 | 0 | 4 | 5 | 3 |
| 2 | 2 | 0 | 1 | 5 | 3 | 4 |
| 3 | 3 | 4 | 5 | 6 | 2 | 0 |
| 4 | 4 | 5 | 3 | 2 | 7 | 6 |
| 5 | 5 | 3 | 4 | 0 | 6 | 8 |

The zeros are the P-positions $(0, 0)$, $(1, 2)$, $(2, 1)$, $(3, 5)$ and $(5, 3)$.

*At most once.* Of two positions $(a, b)$ and $(a, b')$ with $b' < b$, the second is an option of the first, so their values differ. The same holds for two positions with the same second entry, and for two positions on one diagonal $b - a = \text{constant}$.

*At least once.* Suppose the value $v$ does not appear in the row $a$. The values in the row are all different, so at most $v$ of them are less than $v$. For each of the other $b$, $\mathcal{G}(a, b) > v$, and by fact 1 of Section 5 some option of $(a, b)$ has the value $v$. This option is not in the row $a$, so it has the form $(i, b)$ with $i < a$ or $(a - e, b - e)$ with $e \ge 1$. In both cases its first entry is less than $a$. By the first part, each of the rows $0, \dots, a - 1$ holds the value $v$ at most once, so at most $a$ positions with first entry less than $a$ have the value $v$. A position $(i, j)$ is an option of $(a, b)$ of these forms only for $b = j$ or $b = j + a - i$. So these $a$ positions serve at most $2a$ values of $b$. But all except at most $v$ values of $b$ need one, a contradiction.
:::

::: hint exr:cgt-kayles-period
Use strong induction on $n$, for $n \ge 2 n_0 + p + 2$. Write each option of a row as a pair of rows $(x, y)$ with $x \le y$. For an option $(x, y)$ of the row $n + p$, show that $y \ge n_0 + p$, so $(x, y - p)$ is an option of the row $n$ with the same value. For an option $(x, y)$ of the row $n$, show that $y \ge n_0$, so $(x, y + p)$ is an option of the row $n + p$ with the same value. The two sets of option values agree, so their mex agrees. For $n_0 = 71$ and $p = 12$ the condition needs the values up to $K(167)$.
:::

::: hint exr:cgt-hex-theorem
Add a row of dark cells above and below the board, and a column of light cells on each side. Draw the edges of the hexagons that have a dark cell on one side and a light cell on the other. At each corner of the grid three cells meet, so if two of these edges meet at a corner, no third does. Start a walk at a corner of the board where the borders meet, and follow these edges. Show that the walk cannot stop inside the board and must leave at another corner of the board. The dark cells along one side of the walk, or the light cells along the other side, then form a chain between the right sides. For "at most one", show that a dark chain from top to bottom cuts the board into a left part and a right part.
:::
