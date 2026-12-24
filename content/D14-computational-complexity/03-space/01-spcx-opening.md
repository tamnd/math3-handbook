---
title: A maze with a million rooms
---

A maze has a million rooms. Some rooms have a door to other rooms, and some doors open in one direction only. Is there a way from the room $s$ to the room $t$?

A search that marks the rooms needs a mark for each room, so $10^6$ bits. Without marks, a search that turns left at each fork can go around in a circle for ever. Can we do it with about a thousand bits?

W. J. Savitch found a method in 1970 [@savitch1970]. The numbers of the rooms have $20$ binary digits, since $2^{20} = 1\,048\,576$. If there is a way, then there is one that enters no room twice, so it has fewer than $2^{20}$ steps. Such a way has a room in the middle, as in @fig:spcx-maze. So ask a smaller question for each room $w$:

- Is there a way from $s$ to $w$ with at most $2^{19}$ steps?
- And is there one from $w$ to $t$ with at most $2^{19}$ steps?

If both answers are yes for some $w$, there is a way from $s$ to $t$. If no room $w$ gives two answers yes, there is none. Each of the two questions has the same form as the first one, with half the length. After $20$ halvings the question is if one door leads from a room to another, and we look at the maze.

What must be in the memory? At each of the $20$ levels, the question that is open now: the two ends and the room in the middle that we try. When a question has its answer, we erase it and use the place again. So the memory holds
$$ 20 \cdot (20 + 20 + 20) = 1200 $$
bits, and a few more to know which half we are in.

The price is time. Each question asks up to $2 \cdot 10^6$ questions of the next level, so in the worst case there are more than $10^{126}$ questions at the lowest level. A search with marks needs a few million steps. We cannot use Savitch's method for a real maze with a million rooms, but it shows that a small memory is enough.

This chapter has three parts. @sec:spcx-classes to @sec:spcx-counting treat paths in directed graphs, because the computation of a machine is such a path. @sec:spcx-tqbf and @sec:spcx-games find the problems that are as hard as all problems with a polynomial amount of memory: formulas with quantifiers, and games. @sec:spcx-tree and @sec:spcx-williams turn to two theorems of 2024 and 2025. They show that a memory that is full of other data is still useful, and that a machine with time $T$ never needs much more than $\sqrt T$ cells.

::: check chk:spcx-opening
1. How many bits does the method need for a maze with $1000$ rooms?
2. Why may we suppose that the way has fewer than $2^{20}$ steps?
3. The method finds out that there is a way. How can it also print the rooms of a way, without much more memory?
:::
