---
title: Solutions
---

## Check yourself

::: answer chk:ivt-what-stays
1. The sum of the board is an invariant, since the move removes $a + b$ and adds $a + b$. It starts at 55, so the last number is 55, whatever the order of the moves.
2. With one coin turned per move, the four states HH, HT, TT, TH form a cycle of four edges, and there is one component. With both coins turned, HH is joined to TT and HT to TH, and there are two components.
3. For $a, b \ge 0$ we have $\lvert a - b \rvert \le \max(a, b)$, so the new number is not larger than the largest number on the board. The last number is at most 10, and since it is odd it is at most 9.
:::

::: answer chk:ivt-parity
1. No. A knight move goes from a light square to a dark square or back, so the colour of the square of the knight changes at each move. After 25 moves it stands on the other colour.
2. Turning three cups changes the number of upright cups by $-3$, $-1$, $1$ or $3$, an odd number, so the parity of this number changes at each move. It goes from 0 to 8, both even, so the number of moves is even. Four moves that work, with the cups numbered 1 to 8, are $\{1, 7, 8\}$, $\{2, 7, 8\}$, $\{3, 7, 8\}$ and $\{4, 5, 6\}$: the cups 7 and 8 are turned three times and the others once.
3. No. Lamp 1 is in the class 1 and lamp 5 in the class 2, so $c_0 = 0$, $c_1 = 1$ and $c_2 = 1$, and $c_0 + c_1$ is odd.
:::

::: answer chk:ivt-remainders
1. Brown. All can become brown only if $g \equiv c \pmod 3$, and $14 \equiv 17$. For grey we would need $15 \equiv 17$, and for crimson $14 \equiv 15$, and both fail. @exr:ivt-chameleons shows that brown can be reached.
2. $W = 0 \cdot 1000 + 1 \cdot 1011 = 1011 \equiv 1 \pmod 5$, so the game can be won only at vertex 1.
3. MIIIIII has 6 letters I and MUUU has none, and 3 divides both 6 and 0, so the proposition rules them out. MUII has 2 letters I, and the proposition does not rule it out. (It can be made: MI, MII, MIIII, MIIIIIIII, MIIIIIIIIU, MUIIIIIU, MUIIUU, MUII.)
:::

::: answer chk:ivt-algebraic
1. The product of $1 + x$ is $2 \cdot 3 \cdot 4 \cdot 5 = 120$, so the last number $x$ has $1 + x = 120$, and $x = 119$.
2. The sum of the reciprocals is an invariant, $2 + 3 + 6 = 11$, so the last number is $\frac{1}{11}$.
3. Start from $3, 4, 12$, with product 144, and apply the move to $a = 3$, $b = 4$. The new pair is $\frac{9 - 16}{5} = -\frac75$ and $\frac{12 + 12}{5} = \frac{24}{5}$, and the product becomes $-\frac75 \cdot \frac{24}{5} \cdot 12 = -\frac{2016}{25}$.
:::

::: answer chk:ivt-permutations
1. In $2\,4\,1\,3$ the inversions are $(2, 1)$, $(4, 1)$ and $(4, 3)$, so there are 3. In $4\,3\,2\,1$ every pair is an inversion, so there are $\binom42 = 6$.
2. No. The list is $15, 14, \dots, 1, 16$. The first 15 entries are in reverse order, which gives $\binom{15}{2} = 105$ inversions, and the entry 16 at the end adds none. With $d = 0$ the sum is 105, which is odd.
3. Swap the first two entries of $1\,2\,3$ to get $2\,1\,3$, and then the last two to get $2\,3\,1$. Two swaps are needed: one swap would give an odd permutation. The inversions are $(2, 1)$ and $(3, 1)$, two of them, which is even.
:::

::: answer chk:ivt-complete
1. The lamps 2 and 3 lie in the classes 2 and 0, so $c_0 = 1$, $c_1 = 0$, $c_2 = 1$, and $c_0 + c_1$ is odd: the state cannot be reached. The lamps 1, 2, 4, 5 give $c_0 = 0$, $c_1 = 2$, $c_2 = 2$, so both sums are even, and the moves at $\{1, 2, 3\}$ and $\{3, 4, 5\}$ reach the state.
2. The row sums $(r_1, r_2)$ are $(2, 0)$, $(1, 1)$ or $(0, 2)$, and the column sums are one of the same three. Each of the $3 \cdot 3 = 9$ pairs is one class.
3. No. The list has the single inversion $(8, 7)$ and the blank is in its corner, so $\operatorname{inv} + d = 1$ is odd.
:::

## Exercises

::: solution exr:ivt-board-thirty
The sum of the board changes by $\lvert a - b \rvert - (a + b) = -2\min(a, b)$, an even number, so its parity is an invariant. It starts at $1 + 2 + \dots + 30 = 465$, which is odd. At the end the sum is the last number, so it is odd.
:::

::: solution exr:ivt-cups
Turning four cups changes the number of upright cups by $-4$, $-2$, $0$, $2$ or $4$, so its parity is an invariant. It starts at 0 and should end at 7, so this is impossible. With five cups per move, call the cups $A, B, C, D, 1, 2, 3$ and turn $\{A, B, C, D, 1\}$, $\{A, B, C, D, 2\}$ and $\{A, B, C, D, 3\}$. Each of $A, B, C, D$ is turned three times and each of 1, 2, 3 once, so each cup is turned an odd number of times and ends upright.
:::

::: solution exr:ivt-inversions-count
In $5\,1\,4\,2\,3$ the entry 5 is before four smaller entries, and the entry 4 before two, so there are 6 inversions. In $2\,3\,4\,5\,1$ only the entry 1 is out of place, and it is after four larger entries, so there are 4. Both permutations are even.
:::

::: solution exr:ivt-sum-board
A move lowers the sum of the board by 1, and it also lowers the number of numbers on the board by 1. So the sum minus the count is an invariant. It starts at $210 - 20 = 190$. At the end one number $x$ is left, and $x - 1 = 190$, so $x = 191$.
:::

::: solution exr:ivt-difference-final
The sum starts at 55, which is odd, so the last number is odd. By the check of Section 1 the largest number never grows, so the last number is at most 10. So it is one of $1, 3, 5, 7, 9$.

Each of them can be the last number. The moves $(10, 9)$, $(8, 7)$, $(6, 5)$, $(4, 3)$, $(2, 1)$ leave five 1s, and four of them cancel in pairs to 0: the last number is 1. The moves $(10, 7)$, $(9, 8)$, $(6, 5)$, $(4, 3)$, $(2, 1)$ leave $3, 1, 1, 1, 1$; the four 1s cancel to 0, and the last number is 3. The moves $(2, 3)$, $(4, 5)$, $(6, 7)$, $(8, 9)$ leave $1, 1, 1, 1, 1, 10$. Subtract $j$ of the 1s from the 10, one at a time, to get $10 - j$, and cancel the other $5 - j$ ones in pairs. With $j = 5$, $j = 3$ and $j = 1$ the last number is 5, 7 and 9.
:::

::: solution exr:ivt-chameleons
Write the state as (grey, brown, crimson), starting at $(14, 15, 17)$. Fourteen meetings of a grey and a crimson chameleon give $(0, 43, 3)$. One meeting of a brown and a crimson chameleon gives $(2, 42, 2)$. Two more meetings of a grey and a crimson chameleon give $(0, 46, 0)$, and all 46 chameleons are brown.
:::

::: solution exr:ivt-product-board
By @prop:ivt-product-board the product of $1 + x$ over the board is an invariant. It starts at $2 \cdot 3 \cdots (n + 1) = (n + 1)!$, so the last number is $(n + 1)! - 1$.
:::

::: solution exr:ivt-harmonic
Since $\frac{a + b}{ab} = \frac1a + \frac1b$, the sum of the reciprocals of the numbers is an invariant. It starts at $1 + \frac12 + \dots + \frac16 = \frac{49}{20}$. The last number is its reciprocal, $\frac{20}{49}$.
:::

::: solution exr:ivt-cycle-parity
A cycle $(a_1\,a_2 \dots a_m)$ is the product of the $m - 1$ swaps of $a_1$ with $a_2$, then $a_1$ with $a_3$, and so on up to $a_1$ with $a_m$, done from the last to the first. A fixed point is a cycle with $m = 1$ and needs no swap. If the cycles of $p$ have the lengths $m_1, \dots, m_c$, then $p$ is a product of $\sum (m_j - 1) = n - c$ swaps, and by @cor:ivt-swap-count $\operatorname{inv}(p) \equiv n - c \pmod 2$. A cycle of even length $m$ together with $n - m$ fixed points has $c = n - m + 1$ cycles, so $n - c = m - 1$ is odd.
:::

::: solution exr:ivt-shifted-fifteen
No. The list is $16, 1, 2, \dots, 15$. The entry 16 stands before 15 smaller entries, and the rest are in order, so there are 15 inversions. The blank is 3 rows and 3 columns from the bottom-right corner, so $d = 6$. The sum $15 + 6 = 21$ is odd, and by @thm:ivt-fifteen the position cannot be solved.
:::

::: solution exr:ivt-knights
Name the squares by row (top, middle, bottom) and column (left, middle, right). From the centre no knight move is possible, and the knight moves among the other eight squares form one cycle: top-left, middle-right, bottom-left, top-middle, bottom-right, middle-left, top-right, bottom-middle, and back to top-left. A knight moves to an empty neighbour on this cycle, so no knight can pass another, and the order of the four knights round the cycle is an invariant.

The corners come round the cycle in the order top-left, bottom-left, bottom-right, top-right. At the start the colours in this order are white, black, black, white: the two white knights are neighbours in the cyclic order. With the white knights on two opposite corners, the colours in this order alternate: white, black, white, black. So that arrangement cannot be reached. (A computer search finds 280 reachable arrangements, among them the one with the colours swapped, which needs 16 moves.)
:::

::: solution exr:ivt-bfs-code
Change `Moves` to a board of 2 rows and 3 columns, and `Solved` to $1\,2\,3\,4\,5\,0$. The search finds 360 positions. The farthest needs 21 moves, and there is one such position: $4\,5$ and the blank in the top row, $1\,2\,3$ in the bottom row. A vertical move swaps two entries of the list, three places apart, so the proof of @thm:ivt-fifteen goes through with $d$ the distance of the blank from the bottom-right corner. The parity of $\operatorname{inv} + d$ splits the $6! = 720$ arrangements into two halves of 360, and the search reaches all of one half, so the test is complete.
:::

::: solution exr:ivt-lean
Take an inductive type with three constructors for the letters, and an inductive relation `Derivable` on lists of letters with one constructor for the start MI and one for each rule. The count of letters I is `List.count`. The proof is an induction on `Derivable` with the statement "the count is not divisible by 3", and each case is a short computation with `omega` modulo 3, as in the proof of @prop:ivt-miu. The Archive of Mathlib has a full treatment of the puzzle in its files on the MIU language. For the swap, Mathlib's `Equiv.Perm.sign_swap` says that the sign of `Equiv.swap x y` is $-1$ when $x \ne y$.
:::

::: solution exr:ivt-pentagon-win
Write $v_i$ for the change made by the turn at vertex $i$ with $m = 1$: it adds 2 at vertex $i$ and $-1$ at the vertices $i + 2$ and $i + 3$. A turn with any $m$ adds $m v_i$, so every integer combination of $v_0, \dots, v_4$ is the change made by a sequence of turns. Two combinations do the work. First,
$$ v_0 - v_1 + v_2 = (1, -2, 1, 0, 0) , $$
and by turning the pentagon, for each vertex $u$ some combination adds 1 at the two neighbours of $u$ and $-2$ at $u$. Second,
$$ -3v_0 + 3v_1 - v_2 + v_4 = (-5, 5, 0, 0, 0) , $$
so some combination moves 5 from any vertex to the next one.

Let $k \equiv W \pmod 5$, and let $y$ be the final state with 2011 at vertex $k$ minus the start state. Then the entries of $y$ add up to 0, and its weighted sum is $2011k - W \equiv k - W \equiv 0 \pmod 5$. Number the vertices from $k$, so that $k$ is the vertex 0. Use the first combination at vertex 3 to make the entry at vertex 4 zero. Then use it at vertex 2 to make the entry at vertex 3 zero, and at vertex 1 to make the entry at vertex 2 zero. Each step keeps the zeros already made. What is left is $(a, b, 0, 0, 0)$, and the turns used do not change the sum or the weighted sum modulo 5. So $a + b = 0$ and $b \equiv 0 \pmod 5$: the rest is a multiple of the second combination. Undoing these steps from $y$ writes $y$ as an integer combination of the $v_i$, and the turns of that combination win the game at $k$.
:::

::: hint exr:ivt-miu-complete
Doubling gives $\mathrm{M}\mathrm{I}^{2^j}$, and the powers of 2 modulo 3 run $1, 2, 1, 2, \dots$. Pick $j$ with $2^j \ge k$ and $2^j \equiv k \pmod 3$, and write $2^j - k = 3t$. Replace $t$ blocks III at the end by U, and delete the letters U in pairs. If $t$ is odd, first add one U with rule 1.
:::

::: solution exr:ivt-lamps-circle
Number the lamps $0, 1, \dots, n - 1$ round the circle, and read the numbers modulo $n$. As in the row, the order of the moves does not matter, and each move can be undone.

Let $3 \nmid n$. The moves at $\{k, k + 1, k + 2\}$ and $\{k + 1, k + 2, k + 3\}$ together switch the lamps $k$ and $k + 3$ only. Since $3 \nmid n$, the steps of 3 round the circle visit every lamp, so a chain of such pairs switches any two lamps and no other lamp. One move switches $k$, $k + 1$, $k + 2$, and the pair $\{k + 1, k + 2\}$ switches two of them back, so lamp $k$ can be switched with no other lamp. Then every state can be reached.

Let $3 \mid n$. Then the class of a lamp modulo 3 is defined round the whole circle, and a move switches one lamp of each class. As in @prop:ivt-lamps, $c_0 + c_1$ and $c_1 + c_2$ modulo 2 are invariants, so only the states with $c_0$, $c_1$, $c_2$ all of the same parity can be reached, which is a quarter of the states, $2^{n-2}$. All of them can be reached. Two lamps of the same class are joined by a chain of steps of 3. So the pair moves above switch any two lamps of one class, and they reach every state with all three counts even. One more move makes all three counts odd, and pair moves then reach every state with all three counts odd.
:::

::: solution exr:ivt-chameleon-rule
If all chameleons end crimson, then $g = b = 0$ at the end, so $g \equiv b \pmod 3$ at the end, and so at the start by Section 3. If all chameleons are grey and there are $3t \ge 3$ of them, no meeting is possible, and they stay grey; the same holds for brown.

Let $g \equiv b \pmod 3$ outside the exception, and say $g \ge b$. While $g > b$, lower $g - b$ by 3 as follows. If $c \ge 1$, a meeting of a grey and a crimson chameleon gives $(g - 1, b + 2, c - 1)$. If $c = 0$, then $b \ge 1$: for $b = 0$ we would be in the exception. A meeting of a grey and a brown chameleon gives $(g - 1, b - 1, 2)$, which keeps $g - b$, and then a grey and crimson meeting follows. In each case $g > b$ before the step ensures $g \ge 1$. When $g = b$, the $g$ meetings of a grey and a brown chameleon make all chameleons crimson.
:::

::: hint exr:ivt-fifteen-solvable
Move the blank to the bottom-right corner; then $d = 0$ and the permutation of the tiles is even. Show that the three tiles of a two by two block with the blank can be cycled. Then bring any three tiles into such a block, cycle them, and undo the first moves: so any three tiles can be cycled. Then show that every even permutation is a product of 3-cycles.
:::
