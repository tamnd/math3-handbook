---
title: Solutions
---

## Check yourself

::: answer chk:tile-chessboard
1. The cell $(0, 0)$ is dark and the cell $(0, 7)$ is light, so by @thm:tile-gomory the first board can be tiled. The cell $(2, 6)$ is dark, like $(0, 0)$. The second board has 30 dark and 32 light cells, so by @prop:tile-balance it cannot be tiled.
2. The path is $c_0 = (0, 0)$, $c_1 = (1, 0)$, and so on to $c_7 = (7, 0)$, then $c_8 = (7, 1)$ and $c_9 = (6, 1)$. The removed cells are $c_{13} = (2, 1)$ and $c_{38} = (5, 5)$, so $i = 13$ and $j = 38$. The two pieces of the closed path have $38 - 13 - 1 = 24$ and $64 - 24 - 2 = 38$ cells, both even.
3. The colours alternate along the path, so two cells of the same colour have $j - i$ even. Then the pieces have $j - i - 1$ and $64 - (j - i) - 1$ cells, both odd, and a path with an odd number of cells cannot be cut into dominoes.
:::

::: answer chk:tile-more-colours
1. The $6 \times 10$ board: not by bars of 4, since 4 divides neither 6 nor 10, but by bars of 6, since 6 divides 6. The $8 \times 9$ board: by bars of 4, since 4 divides 8, but not by bars of 6. The $10 \times 15$ board: by neither.
2. The corner has the cells $(u, v)$ with $0 \le u \le 2$ and $0 \le v \le 1$. The colour $r - 1 = 1$ is on $(1, 0)$ and $(0, 1)$, and the colour $t = 3$ is on $(2, 1)$ only.
3. No. By @cor:tile-bricks, 8 would divide 12 or 15, and it divides neither.
:::

::: answer chk:tile-polyominoes
1. The bar, the square, the L and the S each cover 2 dark cells. The T covers 3 or 1 dark cells, depending on its place.
2. The removed cell $(3, 0)$ lies in the lower right quarter. The centre tromino covers the centre cells of the other three quarters: $(1, 1)$, $(1, 2)$ and $(2, 2)$.
3. The $4 \times 6$ board has 24 cells, and 8 does not divide 24, so it fails the condition. The $4 \times 8$ board satisfies it and can be tiled: cut it into two $4 \times 4$ boards and use @fig:tile-t-tetromino. The $6 \times 8$ board satisfies the condition, but by the theorem of Walkup it cannot be tiled, since 4 does not divide 6.
:::

::: answer chk:tile-weights
1. With $k = 4$ we have $\omega = i$, and $i^6 = -1$. The weight is $(-1 - 1)^2 / (i - 1)^2 = 4 / (-2i) = 2i$, which is not 0. So the $6 \times 6$ board cannot be tiled by $1 \times 4$ bars, as @fig:tile-strips showed.
2. $G([0, 0.3]) = 0.3$ and $G([0, 0.8]) = 0.5 - 0.3 = 0.2$, so $D = 0.3 \cdot 0.2 = 0.06$. The interval $[0.25, 1.25]$ has length 1, so $G = 0$, and $D = 0$.
3. Moving a rectangle does not change its side lengths. Each tile still has a side of integer length after the move, and the second paragraph of the proof gives $D = 0$ for it.
:::

::: answer chk:tile-moves
1. In the $4 \times 4$ block the sum $x + y$ takes the values $0, 1, \dots, 6$ on $1, 2, 3, 4, 3, 2, 1$ cells. So $a_0 = 1 + 4 + 1 = 6$, $a_1 = 2 + 3 = 5$ and $a_2 = 3 + 2 = 5$. Here $a_0 - a_1$ is odd and $a_1 - a_2$ is even. The end position $1, 0, 0$ has the same parities, so the colouring does not forbid one piece. It shows that the last piece stands on a cell of colour 0, and $(3, 3)$ has this colour.
2. The jump from $(0, 0)$ to $(2, 0)$ removes $(1, 0)$ and leaves $(2, 0)$, $(0, 1)$ and $(1, 1)$. The jump from $(0, 1)$ to $(2, 1)$ removes $(1, 1)$ and leaves $(2, 0)$ and $(2, 1)$. The jump from $(2, 1)$ to $(2, -1)$ removes $(2, 0)$ and leaves one piece at $(2, -1)$.
3. A knight on an outer row still lands on an inner row. But there are $2n$ outer and $3n$ inner cells, so the followers of the outer cells are only $2n$ of the $3n$ inner cells. Some inner cells are followed by inner cells, and the outer and inner cells need not alternate.
:::

::: answer chk:tile-counting
1. $T(2, 7) = F_8 = 21$. From $T(3, 4) = 11$ and $T(3, 6) = 41$ we get $T(3, 8) = 4 \cdot 41 - 11 = 153$.
2. The free cells are the rows 0 and 2, and they are not neighbours. So each of them holds the left half of a horizontal domino, and the only profile left is $\{0, 2\}$.
3. With $m = n = 2$ there is one factor, $4 \cos^2 \frac{\pi}{3} + 4 \cos^2 \frac{\pi}{3} = 1 + 1 = 2$. Indeed the $2 \times 2$ board has two tilings.
:::

## Exercises

::: solution exr:tile-two-cells
(a) Yes. The cell $(0, 0)$ is dark and $(3, 4)$ is light, since $3 + 4$ is odd, so @thm:tile-gomory applies. (b) No. Both cells are dark, since $3 + 5$ is even, so 30 dark and 32 light cells remain, and @prop:tile-balance forbids a tiling. (c) No. The $7 \times 7$ board has 25 dark and 24 light cells, and $(0, 1)$ is light. So 25 dark and 23 light cells remain.
:::

::: solution exr:tile-odd-tour
(a) Each step goes to a neighbouring cell, and changes the colour. A closed walk that visits each of the $N$ cells once has $N$ steps, and after $N$ changes of colour it is back on the colour of its start. So $N$ is even. (b) A knight move changes $x + y$ by 1 or 3, so it changes the colour too. The same argument shows that a closed tour has an even number of cells, and $5 \times 5 = 25$ is odd.
:::

::: solution exr:tile-ten-by-ten
(a) No, by @thm:tile-bars, since 4 does not divide 10. (b) No. A tiling would have $100 / 4 = 25$ tiles, an odd number, and @prop:tile-t-tetromino needs an even number. (c) Yes. Cut the 10 rows into 5 strips of 2 rows, and cut each strip into 3 bricks of 2 rows and 4 columns.
:::

::: solution exr:tile-five-tetrominoes
The $4 \times 5$ board has 10 dark and 10 light cells. The bar, the square, the L and the S each cover 2 dark cells, and the T covers 3 or 1. So the five tiles cover $8 + 3 = 11$ or $8 + 1 = 9$ dark cells, never 10.
:::

::: solution exr:tile-two-by-ten
The values are $1, 2, 3, 5, 8, 13, 21, 34, 55, 89$. A tiling with no vertical domino has two horizontal dominoes in each pair of columns $2j, 2j + 1$, and there is exactly one such tiling. A tiling with exactly two vertical dominoes has its other 8 columns in 4 blocks of two horizontal dominoes. It is a sequence of 6 blocks, two of them vertical dominoes, so there are $\binom{6}{2} = 15$ of them.
:::

::: solution exr:tile-tromino-four
The cell $(1, 2)$ lies in the upper left quarter. The centre tromino covers the centre cells of the other quarters: $(1, 1)$, $(2, 1)$ and $(2, 2)$. Each quarter less one cell is then one tromino. The five trominoes are $\{(1, 1), (2, 1), (2, 2)\}$, $\{(0, 0), (1, 0), (0, 1)\}$, $\{(2, 0), (3, 0), (3, 1)\}$, $\{(3, 2), (2, 3), (3, 3)\}$ and $\{(0, 2), (0, 3), (1, 3)\}$.
:::

::: solution exr:tile-three-table
For $n = 0, 1, \dots, 10$ the values of $f(n)$ are $1, 0, 3, 0, 11, 0, 41, 0, 153, 0, 571$. For $n = 1, \dots, 10$ the values of $g(n)$ are $1, 0, 4, 0, 15, 0, 56, 0, 209, 0$. The full board has $3n$ cells, which is odd for odd $n$, so $f(n) = 0$. The board less a cell has $3n - 1$ cells, which is odd for even $n$, so $g(n) = 0$.
:::

::: solution exr:tile-five-by-five
The board has 13 dark and 12 light cells. If the removed cell is light, then 13 dark and 11 light cells remain, and no tiling exists.

Now let the removed cell be dark. Number the cells along the path $c_0, c_1, \dots, c_{24}$: the row 0 from left to right, the row 1 from right to left, and so on. Consecutive cells are neighbours, so the colours alternate along the path, and $c_0 = (0, 0)$ is dark. So the dark cells are the $c_i$ with $i$ even. Remove $c_i$ with $i$ even. The cells $c_0, \dots, c_{i-1}$ form a path of $i$ cells, and $c_{i+1}, \dots, c_{24}$ form a path of $24 - i$ cells. Both numbers are even, so each path is cut into dominoes along it, two consecutive cells at a time.
:::

::: solution exr:tile-monomino-build
Cut the $5 \times 5$ block less $(2, 2)$ into four rectangles of $2 \times 3$ cells, turning around the centre: the cells with $x \le 2$, $y \le 1$; with $x \ge 3$, $y \le 2$; with $x \ge 2$, $y \ge 3$; and with $x \le 1$, $y \ge 2$. These four sets are disjoint, and together they hold all 24 cells of the block except $(2, 2)$. Each rectangle is two bars of 3. The columns 5, 6, 7 form a board of 3 columns and 8 rows, which is 8 bars in the rows. The cells with $x \le 4$ and $y \ge 5$ form a board of 5 columns and 3 rows, which is 5 bars in the columns. This gives $8 + 8 + 5 = 21$ bars.

The reflections of the board in its middle lines map $(2, 2)$ to $(5, 2)$, $(2, 5)$ and $(5, 5)$, and they map a tiling to a tiling. So the other three places also work.
:::

::: solution exr:tile-replace
Call a cell even when $x$ and $y$ are both even. A $2 \times 2$ square covers the cells with $x \in \{a, a + 1\}$ and $y \in \{b, b + 1\}$, and exactly one of them is even. A $1 \times 4$ bar in a row $y$ covers no even cell when $y$ is odd and two even cells when $y$ is even; a bar in a column behaves in the same way. So if a tiling of the floor uses $s$ squares, the number $N$ of even cells of the floor is $s$ plus an even number, and $s \equiv N \pmod 2$. This holds for every tiling of the floor. The exchange changes $s$ by 1, so the new tiling would give $s \pm 1 \equiv N$, which is false.
:::

::: solution exr:tile-l-tetromino
A tiling has $mn / 4$ tiles, so 4 divides $mn$, and $m$ or $n$ is even. Let the number $n$ of columns be even; otherwise use the rows. Colour the column $x$ dark when $x$ is even. An L-tetromino whose bar lies in a column covers three cells of one colour and its fourth cell lies in the next column, of the other colour. An L-tetromino whose bar lies in a row covers the columns $x$, $x + 1$, $x + 2$, so two cells of the colour of $x$ and one of the other. Its fourth cell lies in the column $x$ or $x + 2$, of the colour of $x$. So every tile covers three cells of one colour and one of the other.

Let $a$ tiles cover three dark cells and $b$ tiles cover one. The board has $3a + b$ dark and $a + 3b$ light cells. Since $n$ is even, these numbers are equal, so $a = b$. The board has $4(a + b) = 8a$ cells, and 8 divides $mn$.
:::

::: solution exr:tile-seven-monomino
(a) The colour $(x + y) \bmod 3$ is 0 on 17 cells and 1 and 2 on 16 cells each. The 16 bars cover 16 cells of each colour, so the single cell has $x + y \equiv 0 \pmod 3$. The reflection $(x, y) \mapsto (6 - x, y)$ maps the tiling to a tiling, so also $6 - x + y \equiv 0$, that is, $x - y \equiv 0 \pmod 3$. Then $2x \equiv 0$, so $x \equiv 0$ and $y \equiv 0 \pmod 3$, and $x, y \in \{0, 3, 6\}$.

(b) For $(0, 0)$: two bars cover the column 0 above the single cell, and the columns 1 to 6 form a board of 6 columns and 7 rows, two bars in each row. This gives $2 + 14 = 16$ bars. For $(3, 3)$: four rectangles of $4 \times 3$ cells turn around the centre, namely the cells with $x \le 3$, $y \le 2$; with $x \ge 4$, $y \le 3$; with $x \ge 3$, $y \ge 4$; and with $x \le 2$, $y \ge 3$. They hold all cells except $(3, 3)$, and each is four bars.
:::

::: solution exr:tile-four-by-n
For $n = 0, \dots, 10$ the program gives these values of $T(4, n)$:

$$ 1, 1, 5, 11, 36, 95, 281, 781, 2245, 6336, 18061 . $$

For example $11 + 5 \cdot 5 + 1 - 1 = 36$ and $6336 + 5 \cdot 2245 + 781 - 281 = 18061$. It also gives $T(5, 10) = 185921$, $T(6, 6) = 6728$ and $T(8, 8) = 12988816$, and the product @eq:tile-kasteleyn, computed in floating point and rounded, gives the same last two numbers.
:::

::: solution exr:tile-three-closed
The characteristic polynomial $x^2 - 4x + 1$ has the roots $2 \pm \sqrt3$, so $t_k = A (2 + \sqrt3)^k + B (2 - \sqrt3)^k$. From $t_0 = 1$ we get $A + B = 1$, and from $t_1 = 3$ we get $2(A + B) + \sqrt3 (A - B) = 3$, so $A - B = 1/\sqrt3 = \sqrt3/3$. Then $A = (3 + \sqrt3)/6$ and $B = (3 - \sqrt3)/6$. For $k = 2$, $(3 + \sqrt3)(7 + 4\sqrt3) = 33 + 19\sqrt3$, and with the conjugate term the sum is $66/6 = 11$. Since $0 < 2 - \sqrt3 < 1$, the second term lies between 0 and $(3 - \sqrt3)/6 < 0.22$. So $t_k$ is the first term plus a positive number less than $\frac12$, and it is the integer nearest to the first term.
:::

::: solution exr:tile-kasteleyn-two
For $n = 1$: $\cos \frac{\pi}{2} = 0$, and the product is 1. For $n = 2$: $4 \cos^2 \frac{\pi}{3} = 1$, and the product is 2. For $n = 3$: $4 \cos^2 \frac{\pi}{4} = 2$ and $\cos \frac{\pi}{2} = 0$, and the product is $3 \cdot 1 = 3$. For $n = 4$: $4 \cos^2 \frac{\pi}{5} = \frac{(1 + \sqrt5)^2}{4} = \frac{3 + \sqrt5}{2}$ and $4 \cos^2 \frac{2\pi}{5} = \frac{3 - \sqrt5}{2}$. The product is $\frac{5 + \sqrt5}{2} \cdot \frac{5 - \sqrt5}{2} = \frac{20}{4} = 5$. The values $1, 2, 3, 5$ are $F_2, \dots, F_5$.
:::

::: solution exr:tile-gomory-general
Number the rows $0, \dots, m - 1$ and the columns $0, \dots, n - 1$. Start at $(0, 0)$ and walk along the row 0 to $(n - 1, 0)$. Then walk through the rows 1 to $m - 1$ in the columns 1 to $n - 1$ only: the row 1 from right to left, the row 2 from left to right, and so on. Since $m - 1$ is odd, the row $m - 1$ goes from right to left and ends at $(1, m - 1)$. Step to $(0, m - 1)$, walk down the column 0 to $(0, 1)$, and step back to $(0, 0)$. This closed path visits every cell once. For $n = 2$ the rows 1 to $m - 1$ are single cells of the column 1, and the path still works.

Now repeat the proof of @thm:tile-gomory. The colours alternate along the closed path. Removing one dark and one light cell cuts it into two paths, and the two removed cells $c_i$ and $c_j$ have $j - i$ odd. So the two paths have $j - i - 1$ and $mn - (j - i) - 1$ cells, both even, since $mn$ is even. Cut each path into dominoes along it.
:::

::: solution exr:tile-tromino-five
Call a cell even when both coordinates are even. There are 9 even cells. An L-tromino lies inside a $2 \times 2$ block, and each $2 \times 2$ block holds exactly one even cell, so each tromino covers at most one even cell. A tiling of the board less one cell has 8 trominoes, which cover at most 8 even cells. So the removed cell is even.

The rotations and reflections of the board map the even cells to the corner $(0, 0)$, to the middle $(2, 0)$ of a side, or to the centre $(2, 2)$. For the centre, cut the board less $(2, 2)$ into four rectangles of $2 \times 3$ cells around the centre, as in @exr:tile-monomino-build, and cut each rectangle into two L-trominoes. For the corner, the eight trominoes $\{(1, 0), (2, 0), (2, 1)\}$, $\{(3, 0), (4, 0), (4, 1)\}$, $\{(0, 1), (0, 2), (1, 1)\}$, $\{(3, 1), (3, 2), (4, 2)\}$, $\{(1, 2), (1, 3), (2, 2)\}$, $\{(0, 3), (0, 4), (1, 4)\}$, $\{(2, 3), (2, 4), (3, 3)\}$ and $\{(3, 4), (4, 3), (4, 4)\}$ work. For the middle of a side, the eight trominoes $\{(0, 0), (1, 0), (1, 1)\}$, $\{(3, 0), (4, 0), (4, 1)\}$, $\{(0, 1), (0, 2), (1, 2)\}$, $\{(2, 1), (2, 2), (3, 1)\}$, $\{(3, 2), (4, 2), (4, 3)\}$, $\{(0, 3), (0, 4), (1, 3)\}$, $\{(1, 4), (2, 3), (2, 4)\}$ and $\{(3, 3), (3, 4), (4, 4)\}$ work.
:::

::: hint exr:tile-integer-side-complex
Compute $\int_a^b e^{2\pi i x} \, dx = \frac{e^{2\pi i b} - e^{2\pi i a}}{2\pi i}$, which is 0 exactly when $e^{2\pi i (b - a)} = 1$, that is, when $b - a$ is an integer. The integral of $f$ over $[a, b] \times [c, d]$ is the product of this integral and the same integral over $[c, d]$. So every tile has integral 0, the big rectangle has integral 0 as the sum, and one of its two factors is 0.
:::

::: solution exr:tile-bars-box
For $k = 1$ there is nothing to prove, so let $k \ge 2$ and let $\omega$ be as in @sec:tile-weights. Give the cube $(x, y, z)$ the weight $\omega^{x + y + z}$. A bar in any of the three directions has the weight $\omega^{x + y + z}(1 + \omega + \dots + \omega^{k-1}) = 0$, where $(x, y, z)$ is its first cube. The box has the weight
$$ \frac{(\omega^a - 1)(\omega^b - 1)(\omega^c - 1)}{(\omega - 1)^3}, $$
the product of three geometric sums. By @prop:tile-weights, in three dimensions with the same proof, this is 0. So one of $\omega^a$, $\omega^b$, $\omega^c$ is 1, and $k$ divides $a$, $b$ or $c$.
:::

::: solution exr:tile-l-tetromino-sufficient
The necessity is @exr:tile-l-tetromino. For the sufficiency we need two small tilings. The $2 \times 4$ board, with 4 columns and 2 rows, is the two tiles $\{(0, 0), (1, 0), (2, 0), (0, 1)\}$ and $\{(1, 1), (2, 1), (3, 1), (3, 0)\}$. The $3 \times 8$ board, with 8 columns and 3 rows, is the six tiles $\{(0, 0), (0, 1), (0, 2), (1, 2)\}$, $\{(1, 0), (2, 0), (3, 0), (1, 1)\}$, $\{(4, 0), (5, 0), (6, 0), (6, 1)\}$, $\{(7, 0), (7, 1), (7, 2), (6, 2)\}$, $\{(2, 2), (3, 2), (4, 2), (2, 1)\}$ and $\{(3, 1), (4, 1), (5, 1), (5, 2)\}$.

Now let 8 divide $mn$. If one side is even and the other is divisible by 4, the board is cut into $2 \times 4$ boards, turned as needed. Otherwise one side is odd, say $m$, and then 8 divides $n$. Write $m = 3 + 2j$, which is possible since $m \ge 3$. Cut the board into one strip of 3 rows and $j$ strips of 2 rows. The strip of 3 rows is cut into $3 \times 8$ boards, and each strip of 2 rows into $2 \times 4$ boards.
:::
