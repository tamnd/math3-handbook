---
title: Hanoi, lines and rabbits
---

This section sets up recurrences for four problems. In each, we cut an object of size $n$ into an object of a smaller size and a small extra part. The count for size $n$ then comes from the counts for the smaller sizes. Then we solve the recurrence: here by a guess and induction, and from Section 2 on by a method.

## The towers of Hanoi

Let $T_n$ be the least number of moves that carry a tower of $n$ discs from one peg to another, with the rules of the chapter opening. One disc needs one move, so $T_1 = 1$, and $T_0 = 0$. @fig:rec-hanoi shows that 7 moves are enough for three discs.

::: proposition prop:hanoi-moves (The towers of Hanoi)
For each $n \ge 1$, $T_n = 2 T_{n-1} + 1$. So $T_n = 2^n - 1$ for each $n \ge 0$.
:::

::: proof
First, $2T_{n-1} + 1$ moves are enough. Move the top $n - 1$ discs to the third peg in $T_{n-1}$ moves; the largest disc stays still and does not block a move, since every disc may sit on it. Then move the largest disc, and then move the $n - 1$ discs onto it in $T_{n-1}$ moves.

Next, fewer moves are not enough. The largest disc must move at least once. When it first moves, it leaves its peg empty and goes to an empty peg, so the other $n - 1$ discs are all on the third peg. To get them there took at least $T_{n-1}$ moves. When the largest disc moves for the last time, it goes to its final peg, and after that the $n - 1$ discs must come onto it from another peg, which takes at least $T_{n-1}$ further moves. So each solution has at least $T_{n-1} + 1 + T_{n-1}$ moves.

The formula follows by induction: $T_0 = 2^0 - 1$, and if $T_{n-1} = 2^{n-1} - 1$, then $T_n = 2(2^{n-1} - 1) + 1 = 2^n - 1$.
:::

::: lean prop:hanoi-moves
:::

So 64 discs need $2^{64} - 1 \approx 1.8 \cdot 10^{19}$ moves. At one move each second, that is more than $5 \cdot 10^{11}$ years. The proof also gives the algorithm that @fig:rec-hanoi follows: a function that moves $n$ discs calls itself twice for $n - 1$ discs.

## Lines in the plane

Draw $n$ straight lines in the plane. Into how many regions do they cut it? The answer depends on the lines. We say that the lines are in general position when no two are parallel and no three pass through one point. Let $L_n$ be the number of regions for $n$ lines in general position. With no line there is one region, so $L_0 = 1$. @fig:rec-lines shows the first four cases.

::: figure fig:rec-lines {fig=d1-lines-regions width=0.9}
One, two, three and four lines in general position cut the plane into 2, 4, 7 and 11 regions. Each window contains all the crossing points, so each region of the plane meets the window.
:::

::: proposition prop:lines-regions (Lines in the plane) {lean="none: this library has only the numbers given by the recurrence, not the regions of the plane"}
For each $n \ge 1$, $L_n = L_{n-1} + n$. So $L_n = 1 + \frac{n(n+1)}{2}$ for each $n \ge 0$.
:::

::: proof
Take $n$ lines in general position, and remove the last one. The other $n - 1$ lines are in general position and make $L_{n-1}$ regions. Now draw the last line again. It meets each of the other lines in one point, and these $n - 1$ points are distinct, since no three lines pass through one point. The points cut the last line into $n$ pieces: two half lines and $n - 2$ segments. Each piece runs through one region of the $n - 1$ lines and cuts it into two. So the last line adds exactly $n$ regions. The formula follows by induction, since $1 + \frac{(n-1)n}{2} + n = 1 + \frac{n(n+1)}{2}$.
:::

The count does not depend on the choice of the lines, as long as they are in general position. Two parallel lines, or three lines through one point, give fewer regions (@chk:rec-first-examples).

## Rabbits

In F1 Chapter 7 we met the rabbits of Leonardo of Pisa. A pair of newborn rabbits is put in a field in month 1. A pair breeds from its second month on: a pair that is in the field in month $m$ gives one new pair in month $m + 2$ and in each later month. No rabbit dies. @fig:rec-rabbits follows the pairs.

::: figure fig:rec-rabbits {fig=d1-fibonacci-rabbits width=0.85}
The pairs of rabbits in months 1 to 6. Hollow dots are young pairs, and filled dots are pairs old enough to breed. A grey line joins a pair to itself one month later. An accent line joins a filled pair to the new pair that it has in the next month.
:::

Let $R_n$ be the number of pairs in month $n$. The pairs of month $n$ are the pairs of month $n - 1$ and the newborn pairs. A pair breeds in month $n$ exactly when it was in the field in month $n - 2$. So for $n \ge 3$,
$$ R_n = R_{n-1} + R_{n-2} , \qquad R_1 = R_2 = 1 , $$
and $R_n = F_n$ by the definition of the Fibonacci numbers (@def:fibonacci). In month 12 there are $F_{12} = 144$ pairs. The rabbits are not a good model of a real field, but the same recurrence comes up in many counts.

## Tilings with squares and dominoes

A strip of $1 \times n$ cells is to be covered with squares, which fill one cell, and dominoes, which fill two neighbouring cells. Let $t_n$ be the number of tilings. A tiling of a strip is the same as a way to write $n$ as an ordered sum of 1s and 2s: read the sizes of the pieces from left to right. So $t_3 = 3$, from $1 + 1 + 1$, $1 + 2$ and $2 + 1$.

::: proposition prop:rec-square-domino (Tilings of a strip)
For each $n \ge 0$, the strip of $1 \times n$ cells has $t_n = F_{n+1}$ tilings by squares and dominoes.
:::

::: proof
The empty strip has one tiling, with no piece, so $t_0 = 1 = F_1$, and $t_1 = 1 = F_2$. Let $n \ge 2$. The tilings of the strip fall into two classes by their first piece. If it is a square, the rest is a tiling of the strip of $n - 1$ cells, and each such tiling occurs once. If it is a domino, the rest is a tiling of $n - 2$ cells. By the [[sum-rule|sum rule]], $t_n = t_{n-1} + t_{n-2}$. The sequences $(t_n)$ and $(F_{n+1})$ obey the same rule and agree for $n = 0$ and $n = 1$, so they agree for all $n$ by strong induction.
:::

::: lean prop:rec-square-domino
:::

The proof has the pattern of this whole section. We split the objects of size $n$ by their first piece, or by their largest disc or their last line, and the rest is an object of a smaller size. @fig:rec-dominoes shows another problem with the same counts. @exr:rec-domino-strip asks for the proof, and @exr:rec-no-adjacent-ones gives a third one.

::: figure fig:rec-dominoes {fig=d1-domino-tilings width=0.85}
All tilings of a strip of $2 \times n$ cells by dominoes, for $n = 1, 2, 3, 4$. There are 1, 2, 3 and 5 of them. Upright dominoes are darker. Each tiling starts with one upright domino or with two flat dominoes on top of each other.
:::

::: check chk:rec-first-examples
1. How many moves does the solution of @prop:hanoi-moves need for 10 discs?
2. Into how many regions do 3 lines cut the plane when two of them are parallel? And when all three pass through one point?
3. List the 5 tilings of a strip of $1 \times 4$ cells as sums of 1s and 2s.
:::
