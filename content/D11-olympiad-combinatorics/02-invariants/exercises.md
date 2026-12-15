---
title: Exercises
---

::: exercise exr:ivt-board-thirty {level=1}
The numbers $1, 2, \dots, 30$ stand on a board. A move erases two numbers $a$ and $b$ and writes $\lvert a - b \rvert$. Show that the last number is odd.
:::

::: exercise exr:ivt-cups {level=1}
Seven cups stand upside down. Show that if a move turns over exactly four cups, the cups can never all stand upright. Then find three moves that turn all seven upright when a move turns over exactly five cups.
:::

::: exercise exr:ivt-inversions-count {level=1}
Count the inversions of $5\,1\,4\,2\,3$ and of $2\,3\,4\,5\,1$. Is each of them even or odd?
:::

::: exercise exr:ivt-sum-board {level=1}
The numbers $1, 2, \dots, 20$ stand on a board. A move erases two numbers $a$ and $b$ and writes $a + b - 1$. Find a quantity that does not change, and use it to find the last number.
:::

::: exercise exr:ivt-difference-final {level=2}
On the board $1, 2, \dots, 10$ with the moves $a, b \mapsto \lvert a - b \rvert$ of Section 1, show that the last number can be each of $1, 3, 5, 7, 9$, and nothing else.
:::

::: exercise exr:ivt-chameleons {level=2}
An island has 14 grey, 15 brown and 17 crimson chameleons, with the rule of Section 3. Show that all of them can become brown, and give the meetings.
:::

::: exercise exr:ivt-product-board {level=2}
The numbers $1, 2, \dots, n$ stand on a board, and a move erases $a$ and $b$ and writes $a + b + ab$. Find the last number.
:::

::: exercise exr:ivt-harmonic {level=2}
The numbers $1, 2, 3, 4, 5, 6$ stand on a board, and a move erases $a$ and $b$ and writes $\frac{ab}{a + b}$. Find the last number.
:::

::: exercise exr:ivt-cycle-parity {level=2}
A permutation $p$ of $n$ items has $c$ cycles, fixed points included. Show that $\operatorname{inv}(p) \equiv n - c \pmod 2$. Use it to show that a cycle of even length is an odd permutation.
:::

::: exercise exr:ivt-shifted-fifteen {level=2}
A fifteen puzzle has the blank in the top-left corner and then the tiles $1, 2, \dots, 15$ in order, row by row. Can it be solved?
:::

::: exercise exr:ivt-knights {level=2}
An old puzzle puts two white knights on the top corners of a three by three board and two black knights on the bottom corners. A move moves one knight as in chess to an empty square. Show that the knights can never stand with the white knights on two opposite corners and the black knights on the other two corners. (Draw the graph of knight moves on the eight squares other than the centre.)
:::

::: exercise exr:ivt-bfs-code {level=2 compute=true}
Change the program of Section 6 for a two by three board with the tiles 1 to 5, solved as $1\,2\,3$ over $4\,5$ and the blank. How many positions can reach the solved one? How many moves does the farthest need, and which positions are they? Check that the parity test of @thm:ivt-fifteen, changed for this board, is complete.
:::

::: exercise exr:ivt-lean {level=2 lean=true}
In Lean 4 with Mathlib, define the strings of the MIU puzzle as lists over a type with the three letters M, I and U, and the four rules as a relation. Prove that the number of letters I in a derivable string is not divisible by 3, and conclude @prop:ivt-miu. Then state @thm:ivt-swap-parity with `Equiv.Perm.sign` and `Equiv.swap`.
:::

::: exercise exr:ivt-pentagon-win {level=3}
Finish the pentagon game of @ex:ivt-pentagon: show that the game can be won at the vertex $k$ with $k \equiv W \pmod 5$. (Find a combination of turns that adds 1 to two vertices next to a vertex $v$ and $-2$ to $v$, and one that moves 5 from a vertex to its neighbour.)
:::

::: exercise exr:ivt-miu-complete {level=3}
Show that in the MIU puzzle every string $\mathrm{M}\mathrm{I}^k$ with $3 \nmid k$ can be derived, where $\mathrm{I}^k$ is the string of $k$ letters I.
:::

::: exercise exr:ivt-lamps-circle {level=3}
Now $n \ge 4$ lamps stand in a circle, all off, and a move switches three neighbouring lamps. Show that every state can be reached if $3 \nmid n$, and that exactly $2^{n-2}$ states can be reached if $3 \mid n$.
:::

::: exercise exr:ivt-chameleon-rule {level=3}
An island has $g$ grey, $b$ brown and $c$ crimson chameleons, with the rule of Section 3. Show that all of them can become crimson if and only if $g \equiv b \pmod 3$, with one exception: all chameleons are grey, or all are brown, and their number is a multiple of 3.
:::

::: exercise exr:ivt-fifteen-solvable {level=4 source=johnson1879}
Prove that every position of the fifteen puzzle with $\operatorname{inv} + d$ even can be solved.
:::

## Talk about it

- An invariant proves that something cannot happen, and a construction proves that something can. Take a problem of this chapter and discuss with a friend which half was harder, and why.
- Section 4 says that an invariant of a board of numbers must be symmetric. Talk about what changes when the numbers stand in a row and a move may only combine neighbours.
- Teach the fifteen puzzle to someone who has not seen the proof. Give them the position of 1880 first, and let them try. Then lead them to inversions with the string picture of @fig:ivt-inversions.
- A small project: write a program that finds the state graph of the lamps in a row for $n$ from 3 to 12 and counts its components. Compare the count with the four values of the invariant of @prop:ivt-lamps.
