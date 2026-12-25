---
title: A maze with a million rooms
---

Let the maze have a million rooms, and let some doors open in one direction only. Is there a way from the room $s$ to the room $t$? The marks now take $10^6$ bits. Without marks, a search that turns left at each fork can go around in a circle for ever. Can we do it with about a thousand bits?

W. J. Savitch found a method in 1970 [@savitch1970]. The numbers of the rooms have $20$ binary digits, since $2^{20} = 1\,048\,576$. If there is a way, then there is one that enters no room twice, so it has fewer than $2^{20}$ steps. Such a way has a room in the middle, as in @fig:spcx-maze. So ask a smaller question for each room $w$:

- Is there a way from $s$ to $w$ with at most $2^{19}$ steps?
- And is there one from $w$ to $t$ with at most $2^{19}$ steps?

If both answers are yes for some $w$, there is a way from $s$ to $t$. If no room $w$ gives two answers yes, there is none. Each of the two questions has the same form as the first one, with half the length. After $20$ halvings the question is if the two rooms are the same or if a door leads from the first to the second, and we look at the maze.

What must be in the memory? At each of the $20$ levels, the question that is open now: the two ends and the room in the middle that we try. When a question has its answer, we erase it and use the place again. So the memory holds
$$ 20 \cdot (20 + 20 + 20) = 1200 $$
bits, and a few more to know which half we are in.

The price is time. If a question has the answer no, then for each of the $10^6$ rooms $w$ at least one of the two smaller questions has the answer no. So if there is no way from $s$ to $t$, there are at least $(10^6)^{20} = 10^{120}$ questions at the lowest level. A search with marks needs a few million steps. We cannot use Savitch's method for a real maze with a million rooms, but it shows that a small memory is enough.

First we treat paths in directed graphs (@sec:spcx-classes to @sec:spcx-counting), because the computation of a machine is such a path. Then come the hardest problems for a polynomial amount of memory, formulas with quantifiers and games (@sec:spcx-tqbf, @sec:spcx-games). The last two sections prove theorems of 2024 and 2025. A memory that is full of other data is still useful, and time $T$ never needs much more than $\sqrt T$ cells.

::: check chk:spcx-opening
1. How many bits does the method need for a maze with $1000$ rooms?
2. Why may we suppose that the way has fewer than $2^{20}$ steps?
3. The method finds out that there is a way. How can it also print the rooms of a way, without much more memory?
:::
