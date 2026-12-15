---
title: "Stairs, tiles and rhythms"
---

The Fibonacci numbers do not only count rabbits. They also count the ways to build a thing from parts of size 1 and size 2. The method is the same each time: look at the first part, and use the counts for the smaller things.

## Climbing a staircase

A staircase has $n$ steps. You climb it with strides of one step or two steps. How many ways are there to climb it? Let $c_n$ be the number of ways. For $n = 4$, @fig:rcs-stairs shows all five ways.

::: figure fig:rcs-stairs {fig=s20-rcs-stairs width=0.95}
The five ways to climb four steps with strides of 1 and 2: 1+1+1+1, 1+1+2, 1+2+1, 2+1+1 and 2+2. The arcs show the strides.
:::

::: proposition prop:rcs-stairs (Strides of one and two)
The number of ways to climb $n$ steps with strides of 1 and 2 is $c_n = F_{n+1}$.
:::

::: proof
One step has one way, so $c_1 = 1$. Two steps have two ways, 1+1 and 2, so $c_2 = 2$. Now take $n + 2$ steps and look at the first stride. If it is 1, then $n + 1$ steps are left, and there are $c_{n+1}$ ways to climb them. If it is 2, then $n$ steps are left, with $c_n$ ways. Each way has one first stride, so $c_{n+2} = c_{n+1} + c_n$. The sequence $(F_{n+1})$ starts with $F_2 = 1$ and $F_3 = 2$ and follows the same rule. By @prop:rcs-two-start, $c_n = F_{n+1}$ for every $n$.
:::

So a staircase of 10 steps has $F_{11} = 89$ ways, and a staircase of 20 steps has $F_{21} = 10\,946$ ways.

::: pitfall pit:rcs-order (The order counts)
The climbs 1+2 and 2+1 are two different ways, because the strides come in a different order. If you count only how many strides of each size there are, you get a different answer. For four steps there are three such choices (four 1s, two 1s and one 2, two 2s), not five.
:::

## Squares and dominoes

The same count appears in a tiling problem. A strip is 1 unit high and $n$ units long. You cover it with squares of size $1 \times 1$ and dominoes of size $1 \times 2$, with no gaps and no overlaps. Each tiling reads from left to right as a climb of $n$ steps: a square is a stride of 1 and a domino is a stride of 2. So there are $F_{n+1}$ tilings of the strip. @fig:rcs-tilings shows the eight tilings of a strip of length 5.

::: figure fig:rcs-tilings {fig=s20-rcs-tilings width=0.65}
The $F_6 = 8$ tilings of a $1 \times 5$ strip with squares and dominoes. The five on the left start with a square, and the three on the right start with a domino.
:::

Tilings make some identities easy to see. Cut a strip of length $m + n$ at the point $m$. Either the cut goes between two tiles, or it goes through the middle of a domino, as in @fig:rcs-split.

::: figure fig:rcs-split {fig=s20-rcs-split width=0.9}
A strip of length $m + n$, here with $m = 4$ and $n = 3$. Left: the cut at $m$ is between two tiles. Right: a domino covers the cells $m$ and $m + 1$.
:::

In the first case, the tiling is a tiling of length $m$ followed by a tiling of length $n$. There are $F_{m+1} F_{n+1}$ of them. In the second case, a domino covers the cells $m$ and $m + 1$, with a tiling of length $m - 1$ before it and a tiling of length $n - 1$ after it. There are $F_m F_n$ of them. All the tilings of length $m + n$ number $F_{m+n+1}$, so
$$ F_{m+n+1} = F_{m+1} F_{n+1} + F_m F_n. $$

::: example ex:rcs-split (Test the cut)
Take $m = 4$ and $n = 3$. The left side is $F_8 = 21$. The right side is $F_5 F_4 + F_4 F_3 = 5 \cdot 3 + 3 \cdot 2 = 15 + 6 = 21$. Take $m = n = 5$: then $F_{11} = 89$ and $F_6^2 + F_5^2 = 64 + 25 = 89$.
:::

With $m = n$ the identity says $F_{2n+1} = F_{n+1}^2 + F_n^2$. So the sum of the squares of two neighbour Fibonacci numbers is again a Fibonacci number.

## Long and short syllables

Poets in India counted these patterns long before Leonardo. In Sanskrit verse, a short syllable takes one beat and a long syllable takes two beats. How many rhythms fill a line of $n$ beats? This is the staircase count again, so the answer is $F_{n+1}$. The scholars Virahanka (between 600 and 800), Gopala (before 1135) and Hemacandra (about 1150) gave the rule that each count is the sum of the two before it [@singh1985]. The numbers that we call Fibonacci numbers are much older than Leonardo's book.

::: check chk:rcs-counting
1. How many ways are there to climb 6 steps with strides of 1 and 2?
2. List the three tilings of a $1 \times 3$ strip with squares and dominoes.
3. Use the cut identity with $m = 6$ and $n = 4$ to compute $F_{11}$ from smaller Fibonacci numbers.
4. In a staircase of 7 steps, how many climbs use exactly two strides of 2?
:::
