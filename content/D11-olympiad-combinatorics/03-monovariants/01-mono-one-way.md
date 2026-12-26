---
title: A quantity that only moves one way
---

Write integers in a table with some rows and columns. A move picks a row whose sum is negative, or a column whose sum is negative, and changes the sign of every entry in it. If no row and no column has a negative sum, no move is possible and the process stops. Does it always stop?

@fig:mono-signs shows a table of 3 rows and 4 columns. Its first row has sum $-2$. Changing its signs gives a row with sum $2$, and then the first column has a negative sum. One move can create a new negative sum somewhere else, so it is not plain that the moves ever run out. In this table they run out after four moves.

::: figure fig:mono-signs {fig=d11-mono-signs}
The sign process on a table with the row sums at the right and the column sums below. Left: the start, with total $-2$. Right: the end, after changing the signs of the rows 1 and 3 and of the columns 1 and 3. The total has risen to 16, and no row or column has a negative sum.
:::

## Watching the total

Look at the total $T$ of all entries. A move changes the signs of a row with sum $r < 0$. The entries of that row add $r$ to $T$ before the move and $-r$ after it, and the other entries do not change. So $T$ grows by $-2r = 2 \lvert r \rvert$. The same holds for a column. Every move raises $T$.

The total cannot rise for ever. A move changes signs only, so the absolute value of each entry never changes. Let $A$ be the sum of the absolute values of all entries. Then $A$ is an invariant, and $T \le A$ at every moment. In the table of @fig:mono-signs, $A = 22$.

::: proposition prop:mono-signs (Changing signs in a table)
Start with a table of integers, and let a move change the signs of a row or a column with a negative sum. Then every sequence of moves stops, after at most $(A - T_0)/2$ moves, where $T_0$ is the total at the start and $A$ is the sum of the absolute values of the entries. When it stops, every row and every column has a sum of at least 0.
:::

::: proof
The entries are integers, so a negative row or column sum is at most $-1$, and each move raises $T$ by at least 2. After $m$ moves, $T \ge T_0 + 2m$. Since $T \le A$, we get $T_0 + 2m \le A$, so $m \le (A - T_0)/2$. The process stops when no move is possible, that is, when no row or column has a negative sum.
:::

::: lean prop:mono-signs
:::

For the table of @fig:mono-signs the bound is $(22 + 2)/2 = 12$ moves, and the process takes 4. A bound from a monovariant is often far from the truth, but it is a bound.

The proposition says more than "the process stops". It proves a fact about tables: the signs of any table of integers can be changed, by rows and columns, so that all row sums and all column sums are at least 0. We proved that the state exists by showing that a process reaches it. @exr:mono-signs-real does the same for a table of real numbers.

## The definition

The total $T$ was not an invariant, since every move changed it. But it changed in one direction only. We give such quantities a name.

::: definition def:mono-monovariant (Monovariant)
Let $f$ be a function from the states of a process to the real numbers. Then $f$ is a **monovariant** if every move changes $f$ in the same direction: either $f(t) \le f(s)$ for every move from a state $s$ to a state $t$, or $f(t) \ge f(s)$ for every move. It is strict if the inequality is strict for every move.
:::

::: lean def:mono-monovariant
:::

In the language of @def:ivt-state-graph, a strict monovariant falls, or rises, along every edge of the [[state-graph|state graph]]. If it falls, replace $f$ by $-f$ to make it rise, so it does not matter which direction we choose. We say that $f$ falls when $f(t) \le f(s)$ for every move, and falls strictly when $f(t) < f(s)$.

An [[process-invariant|invariant]] is a monovariant of both kinds at once. In the table, $A$ was an invariant and $T$ a strict monovariant, and the proof needed both: $T$ rises at each move, and $A$ stops it from rising for ever. This pattern returns again and again. A monovariant moves in one direction, and something else gives it a floor or a ceiling.

## What a monovariant can do

A strict monovariant has a first use that needs no floor: a process with a strict monovariant never comes back to a state it has left. If the states $s_0, s_1, \dots, s_m$ follow each other and $f$ falls strictly, then $f(s_0) > f(s_1) > \dots > f(s_m)$, so the states are all different. The state graph has no directed cycle.

When the process has finitely many states, this is enough to make it stop: a sequence of different states from a finite set is finite. The table of @fig:mono-signs has finitely many states, since each of its 12 entries keeps its absolute value and can only change its sign. So the process stops after fewer than $2^{12}$ moves, even if we know nothing more about $T$. The bound of @prop:mono-signs is much better, but this argument works for a table of real numbers too.

Chapter 2 already used a monovariant. In the stone problem of USAMO 2015, @ex:ivt-stones, the sum of $\lvert D \rvert$ fell by at least 2 at each stone move, and that proved that the moves reach the target piling.

The rest of the chapter uses monovariants in four ways. Section 2 makes a process stop when it has infinitely many states. Section 3 shows that a state cannot be reached, because the monovariant has the wrong value there. Section 5 bounds and counts the steps, and Section 6 finds where the process ends.

::: check chk:mono-one-way
1. Run the sign process on the table with the rows $-1, 2$ and $3, -5$. Take a row with a negative sum when there is one, and otherwise a column. Give the total after each move.
2. On a board of positive integers, a move erases two numbers $a$ and $b$ and writes $a + b$. Name an invariant and a strict monovariant.
3. Explain why a strict monovariant can never be an invariant of a process that has at least one move.
:::
