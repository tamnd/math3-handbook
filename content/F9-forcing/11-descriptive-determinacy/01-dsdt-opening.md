---
title: Who wins?
---

## Five bits

Players I and II write bits in turn, and I begins. After five bits the game ends. So I writes the first, the third and the fifth bit, and II writes the other two. Player I wins if the number of ones is divisible by $3$.

Player I has a good plan. She writes $1$. After that she answers each bit of II with the opposite bit. Then each pair "bit of II, answer of I" contains exactly one $1$. The number of ones is $1 + 1 + 1 = 3$, whatever II does. @fig:dsdt-opening shows the four possible plays.

Now let the game have four bits. Then II writes the last one, and II has the plan: he answers each bit of I with the opposite bit. The number of ones is $2$. This is not divisible by $3$, so II wins.

::: example ex:dsdt-table (Up to eight moves)
We play with $n$ moves, and I wins if the number of ones has the remainder $r$ on division by $3$. The table shows for which $r$ player I can force a win. For all other remainders II can force a win.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| I wins for $r$ in | $\{0, 1\}$ | $\emptyset$ | $\{1, 2\}$ | $\emptyset$ | $\{0, 2\}$ | $\emptyset$ | $\{0, 1\}$ | $\emptyset$ |

The entries come from the program of Section 11.7. But opposite bits explain them.

Let $n = 2k + 1$. If I writes a bit $b$ first and then answers with opposite bits, there are $k + b$ ones. So I wins for the remainders of $k$ and of $k + 1$. If II answers with opposite bits, there are $k$ ones before the last bit, so the number of ones is $k$ or $k + 1$. So I does not win for any other remainder.

Let $n = 2k$. Opposite answers of II give exactly $k$ ones, so I can hope only for the remainder of $k$. But there II has another plan. He answers with opposite bits up to the last pair, and there he copies the bit of I. Then there are $k - 1$ or $k + 1$ ones. So II wins for each $r$.
:::

## A plan for each position

In a finite game we can also find the winner without an idea. We go backwards from the end. A finished play is good for I or good for II. A position in which I must move is good for I if some move leads to a position that is good for I. Otherwise all moves lead to positions that are good for II, and the position is good for II. In the same way we treat the positions in which II must move.

So each position is good for exactly one of the two players. This holds in particular for the empty position at the start: *in a finite game one of the players has a winning plan.* The idea is from Ernst Zermelo, who wrote about chess in 1913 [@zermelo1913].

## No last move

Now the players do not stop. They write

$$ x_0, \ x_1, \ x_2, \ x_3, \ \dots $$

where I writes the terms with even index and II the terms with odd index. The result is an infinite sequence $x$. Before the game we fix a set $A$ of infinite sequences. Player I wins if $x \in A$, and II wins if $x \notin A$.

::: example ex:dsdt-first-games (Three infinite games with bits)
1. Let $A$ be the set of the sequences with infinitely many ones. Then I wins: she always writes $1$.
2. Let $A$ be the set of the sequences with finitely many ones. Then II wins with the same plan.
3. Let $A$ be a countable set $\{a_0, a_1, a_2, \dots\}$. Then II wins. In his move number $n$ he writes a bit that is different from the bit of $a_n$ at this place. So $x \ne a_n$ for each $n$.
:::

The argument by going backwards does not work now, since there is no end from which we can start. So we ask:

> Let $A$ be a set of infinite sequences. Does one of the two players always have a winning plan?

The answer depends on $A$. We will see: for *simple* sets $A$ the answer is yes. For *all* sets $A$ it is no, if we have the axiom of choice (Section 11.7). Between them are the sets for which ZFC does not know the answer, and there large cardinals decide it. So first we must say what a simple set is.

::: check chk:dsdt-opening
1. In the game with three bits, I wants an even number of ones. Who wins?
2. In the game with five bits, I wants that the number of ones is divisible by $4$. Who wins?
3. Player I wins if the infinite sequence $x$ of bits contains the block $1, 1$ somewhere. Give a plan for II.
4. In the third game of @ex:dsdt-first-games, does it matter that the list $a_0, a_1, a_2, \dots$ is fixed before the game?
:::
