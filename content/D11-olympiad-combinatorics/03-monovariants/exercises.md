---
title: Exercises
---

::: exercise exr:mono-ht {level=1}
A row of coins shows H and T. A move picks two neighbouring coins that show H then T, from left to right, and turns both over, so that HT becomes TH. Show that the process stops, and that the number of moves does not depend on the choices.
:::

::: exercise exr:mono-signs-run {level=1}
Run the sign process of Section 1 on the table with the rows $2, -3, 1$ and $-1, -1, 1$. Take a row with a negative sum when there is one, and otherwise a column. Give the total after each move, and compare the number of moves with the bound of @prop:mono-signs.
:::

::: exercise exr:mono-pentagon-run {level=1}
Run the pentagon process from $-1, 0, 0, 2, 0$, always at the first negative number. Give $f$ after each step, and check that each step lowers it by $2 \lvert y \rvert S$.
:::

::: exercise exr:mono-bag-which {level=1}
In the bag of Section 4, which of these never rise: the number of balls, the sum of the labels, the number of balls with label 3, the list $(c_3, c_2, c_1)$ in the lexicographic order? Which of them fall at every move?
:::

::: exercise exr:mono-conway-rows {level=1}
Compute the weight of the half plane below the line when the target is in row 4, in row 3, in row 2 and in row 1. Explain why the proof of @prop:mono-conway says nothing about these rows.
:::

::: exercise exr:mono-parliament {level=2}
In a parliament each member has at most three enemies, and enmity is mutual. Show that the members can be split into two houses so that every member has at most one enemy in the same house. (Count the pairs of enemies in the same house.)
:::

::: exercise exr:mono-sort-any {level=2}
A row holds the numbers $1, \dots, n$ in some order. A move picks any two places $i < j$, not only neighbours, with the larger number at $i$, and swaps the two numbers. Show that every move lowers the number of inversions, and so that the process stops.
:::

::: exercise exr:mono-gcd-lcm {level=2}
A board holds finitely many positive integers. A move picks two numbers $a$ and $b$ on the board, neither of which divides the other, erases them and writes $\gcd(a, b)$ and $\operatorname{lcm}(a, b)$. Show that the process stops. (Look at the sum of the numbers, and at the least common multiple of the numbers at the start.)
:::

::: exercise exr:mono-lex-words {level=2}
Compare words in the letters a and b first by their length, and words of the same length in the lexicographic order. Show that there is no infinite falling chain of words in this order. Then show that the process "replace some ba by ab" stops, from every word.
:::

::: exercise exr:mono-oslo-small {level=2}
Take $n = 2$ in the problem of the Bank of Oslo. List the six starting rows, and for each $k$ from 1 to 4 decide whether every row reaches two coins of one kind on the left. Compare with @prop:mono-oslo.
:::

::: exercise exr:mono-process-code {level=2 compute=true}
Change the program examples/D11/process so that it finds, for each $n$ up to 12, the largest value of $L$ and every start that reaches it. Then run the pentagon process from every start with entries from $-4$ to $4$ and a positive sum, and find the longest run and the starts that give it.
:::

::: exercise exr:mono-lean {level=2 lean=true}
In Lean 4 with Mathlib, state @thm:mono-stops for a relation `step` on a type of states and a function `f` to the natural numbers with `f t < f s` whenever `step s t`. Prove that there is no function `s : ℕ → σ` with `step (s n) (s (n + 1))` for all `n`. Then find the Mathlib statement that the lexicographic order on pairs of natural numbers is well-founded.
:::

::: exercise exr:mono-ngon {level=3}
Put integers with a positive sum $S$ at the vertices of a polygon with $m \ge 3$ vertices, and use the steps of the pentagon problem. An arc is a run of $1$ to $m - 1$ neighbouring vertices. Let $g$ be the sum, over all arcs, of the absolute value of the sum of the numbers on the arc. Show that a step at $y < 0$ lowers $g$ by $(S - y) - \lvert S + y \rvert \ge 2$, and conclude that the process stops for every $m$.
:::

::: exercise exr:mono-ducci {level=3}
Four integers $a, b, c, d$ stand in a circle. A step replaces them by $\lvert a - b \rvert$, $\lvert b - c \rvert$, $\lvert c - d \rvert$, $\lvert d - a \rvert$. Show that after finitely many steps all four numbers are 0. (Show that the largest number never rises, and that after four steps all four numbers are even.)
:::

::: exercise exr:mono-bath-max {level=3}
In the coin problem of IMO 2019, show that the largest value of $L(C)$ over the starts with $n$ coins is $n(n + 1)/2$, and that exactly one start reaches it. Find this start for $n = 5$ and $n = 6$.
:::

::: exercise exr:mono-signs-real {level=3}
Show that the sign process of Section 1 stops for every table of real numbers. Conclude that for every table of real numbers we can change the signs of some rows and some columns so that every row sum and every column sum is at least 0.
:::

::: exercise exr:mono-bulgarian {level=4 source=brandt1982}
A deck of $n = 1 + 2 + \dots + k$ cards is split into piles. A move takes one card from every pile and puts these cards together as a new pile. The state is the [[integer-partition|partition]] of $n$ given by the pile sizes. Prove that from every start, the process reaches the partition $k, k - 1, \dots, 1$, and stays there.
:::

## Talk about it

- An invariant says "never", and a monovariant says "not for ever". Take three processes from this chapter and from Chapter 2, and discuss with a friend which kind of quantity each one needed, and why.
- The weight of Conway's soldiers came from asking one move to keep the weight fixed. Talk about other problems where the right quantity comes from asking a single move to keep it fixed.
- Teach the pentagon to a friend who has not seen it. Let them run the process from a few starts first, and ask them to guess a quantity that falls. Then show how the sum of squares of differences comes out of trying a few guesses.
- A small project: write a program for Bulgarian solitaire. For each $n$ up to 30, find the cycles that the process reaches and their lengths, and look at what happens when $n$ is not of the form $1 + 2 + \dots + k$.
