---
title: Change the problem
---

If a problem resists, change it. Solve it from the end instead of from the start. Count what you do not want instead of what you want. Say it in another language, where a known fact applies. Add a condition to get a special case, or drop one to see what it does. The changed problem is not the problem, but its solution is often most of the way to the solution of the problem. This section shows four such changes.

## Work backwards

::: example ex:atk-bachet (The game to 100)
Two players start from the total 0 and take turns. A turn adds a whole number from 1 to 10 to the total. The player who brings the total to exactly 100 wins. Which player can make sure of winning, and how?
:::

A form of this game appears in a French book of number puzzles by C.-G. Bachet, printed in 1612 [@bachet1612]. Playing it forward is confusing: from 0 there are ten moves, from each of them ten more, and the tree has more branches than anyone can check. So start at the end.

- If you say 100, you win. So you want to say 100.
- You can say 100 if your opponent leaves a total from 90 to 99. Your opponent must leave such a total if you say 89: from 89 every move gives a total from 90 to 99. So you want to say 89.
- By the same argument, from 78 every move leads to a total from 79 to 88, and from there you can say 89. So you want to say 78.

Going back 11 at a time, the totals to say are $100, 89, 78, 67, 56, 45, 34, 23, 12, 1$: the numbers that leave the remainder 1 on division by 11. @fig:atk-backwards marks them.

::: figure fig:atk-backwards {fig=d11-atk-backwards}
The totals to say in the game to 100, found by working back from 100. Each is 11 more than the one before. Whatever the opponent adds, from 1 to 10, the player can add the rest of 11 and say the next marked total.
:::

So the first player wins: say 1, and after each move of the opponent, who adds some $a$ from 1 to 10, add $11 - a$, which is again from 1 to 10. The total then goes through $1, 12, 23, \dots, 89$ and reaches 100 on the first player's turn. The opponent can never say a marked total, since the marked totals are 11 apart and a move adds at most 10.

The method of working backwards finds the strategy; the proof then runs forward, as in the last paragraph. Chapter 12 makes this into a theory of games, with positions in which the player to move wins or loses.

Working backwards is not only for games: Section 1 found the couple $8$ and $0$ by looking at the end of the list of answers. When the start of a process has many choices and the end has few, begin at the end.

## Count the complement

::: example ex:atk-strings (Strings with two ones in a row)
How many strings of $n$ digits, each 0 or 1, contain two 1s next to each other somewhere?
:::

A string can contain the block 11 once, twice, overlapping as in 111, and in many other ways. To count these strings directly we would have to sort them by the first place of a block 11, and the count gets messy. The strings without the block are simpler, and the [[complement]] of what we want is exactly these strings. There are $2^n$ strings in all, so the answer is $2^n - a_n$, where $a_n$ is the number of strings of length $n$ with no two 1s next to each other.

To count $a_n$, look at the last digit. A good string of length $n \ge 3$ ends in 0 or in 01. If it ends in 0, removing the 0 gives any good string of length $n - 1$. If it ends in 01, removing the 01 gives any good string of length $n - 2$. So
$$ a_n = a_{n-1} + a_{n-2} , \qquad a_1 = 2 , \quad a_2 = 3 , $$
since 0 and 1 are good, and 00, 01 and 10 are good. These are the [[fibonacci-number|Fibonacci numbers]], shifted: $a_n = F_{n+2}$, with $F_1 = F_2 = 1$. The answer to the question is $2^n - F_{n+2}$. For $n = 10$ it is $1024 - 144 = 880$.

The complement helps when the bad objects have a simple description, as when "at least one" turns into "none".

## Translate the problem

::: proposition prop:atk-consecutive-product (Products of consecutive integers)
The product of $k$ consecutive integers is divisible by $k!$.
:::

As a statement about divisibility, this asks us to count the factors 2, 3, 5, ... in a product and in $k!$, and to compare the counts. That can be done, but it is work. Translate it into counting, and it becomes a known fact.

::: proof
Let the integers be $m + 1, m + 2, \dots, m + k$. If one of them is 0, the product is 0, which is divisible by $k!$. If all are positive, then $m \ge 0$ and
$$ (m + 1)(m + 2) \cdots (m + k) = k! \cdot \frac{(m + k)!}{m! \, k!} = k! \binom{m + k}{k} . $$
The [[binomial-coefficient|binomial coefficient]] $\binom{m+k}{k}$ counts the subsets of size $k$ of a set of $m + k$ elements, so it is an integer, and the product is divisible by $k!$. If all the integers are negative, the product is $(-1)^k$ times the product of their absolute values, which are $k$ consecutive positive integers.
:::

::: lean prop:atk-consecutive-product
:::

The translation turned a question about factors into the fact that a count is a whole number. The pattern recurs in Chapters 6 and 7: a number is an integer, or even, or divisible by $p$, because it counts objects that come in groups of 1, 2 or $p$.

## Add or drop a condition

Two more changes go in opposite directions.

**Add a condition.** Solve a special case first: small $n$, symmetric data, or an object in a convenient place. The handshake puzzle was solved first for one invited couple. The solution of a special case often works in general with small changes; if it does not, it shows where the general case is harder.

**Drop a condition.** Leave out one condition and see what changes. If the problem stays true, the proof should not use the condition. If it becomes false, the counterexample shows where the condition enters the proof. For the circle, the hexagon has 30 regions instead of 31, so the proof must use "no three chords through one point" at the crossing points, and Section 5 shows where.

::: example ex:atk-drop-condition (Weights that are not powers of 2)
In the balance problem, replace the weights $1, 2, 4$ by $1, 2, 3$. The weight 3 is not heavier than $1 + 2$, so @lem:atk-heaviest fails: the placement "1 left, 2 left, 3 right" is valid, since $3 \le 3$, although the heaviest weight is on the right. The proof of Section 3 rests on the lemma, so the count may change, and it does: the exercises find 17 placements, not 15.
:::

The proof of Section 3 used that each weight is heavier than all lighter ones together, and the new weights break exactly that. Dropping a condition showed where it was needed.

::: check chk:atk-change
1. In the game to 100, the opponent starts instead. You may still win if the opponent makes a mistake. On which totals should you jump in?
2. How many strings of length 5 of 0s and 1s contain two 1s next to each other? List the 13 strings that do not.
3. Show that the product of 4 consecutive integers is divisible by 24, using @prop:atk-consecutive-product, and check it for $5 \cdot 6 \cdot 7 \cdot 8$.
:::
