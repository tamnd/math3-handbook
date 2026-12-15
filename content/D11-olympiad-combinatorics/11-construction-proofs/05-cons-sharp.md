---
title: When the bound and the example meet
---

Most problems that ask for a greatest or a least value have the form of @sec:cons-bound-and-example: an argument that no object does better than some value, and an example that reaches it. In the problems of this section both halves are hard, and the example tells us which argument to look for. The construction shows where the slack is zero, and the proof of the bound must be exact at those places.

## Ninja paths

::: proposition prop:cons-japanese (IMO 2023, Problem 5)
Let $n$ be a positive integer. A Japanese triangle consists of $1 + 2 + \dots + n$ circles arranged in an equilateral triangular shape such that for each $i = 1, 2, \dots, n$, the $i$th row contains exactly $i$ circles, exactly one of which is coloured red. A ninja path in a Japanese triangle is a sequence of $n$ circles obtained by starting in the top row, then repeatedly going from a circle to one of the two circles immediately below it and finishing in the bottom row.

In terms of $n$, find the greatest $k$ such that in each Japanese triangle there is a ninja path containing at least $k$ red circles.

This is Problem 5 of the olympiad held in Chiba [@imo2023]; the official paper also shows an example with $n = 6$. The answer is $k = \lfloor \log_2 n \rfloor + 1$.
:::

Number the circles of row $i$ from 1 to $i$, from the left. From circle $j$ of row $i$ a path goes to circle $j$ or circle $j + 1$ of row $i + 1$. So along a path, the place of the circle goes up by 0 or 1 from each row to the next.

*The example.* Each row number $i$ has one form $i = 2^t + s$ with $0 \le s < 2^t$. Put the red circle of row $2^t + s$ in place $2s + 1$. This place exists, since $2s + 1 \le s + 2^t$. The rows $2^t$ to $2^{t+1} - 1$ form a group, and the red circles of a group lie on a line that falls two places for each row, as on the left of @fig:cons-japanese.

::: figure fig:cons-japanese {fig=d11-cons-japanese}
Left: the example for $n = 7$. Row $2^t + s$ has its red circle (a filled dot) in place $2s + 1$. Dashed lines cut the rows into the groups 1, then 2 to 3, then 4 to 7. A best path (heavy) meets one red circle in each group, 3 in all. Right: the same triangle, with the number $f$ in each circle: the largest number of red circles on a path from the top to that circle.
:::

::: lemma lem:cons-japanese-group (One red circle per group)
In the example, a ninja path contains at most one red circle from each group.
:::

::: proof
Suppose a path contains the red circle of row $2^t + s_1$, in place $2 s_1 + 1$. Let $s_1 < s_2 < 2^t$. From row $2^t + s_1$ to row $2^t + s_2$ the place goes up by at most $s_2 - s_1$. So at row $2^t + s_2$ the path is at a place at most $2 s_1 + 1 + s_2 - s_1 = s_1 + s_2 + 1$. This is less than $2 s_2 + 1$, the place of the red circle in that row.
:::

The rows 1 to $n$ meet the groups with $t = 0, 1, \dots, \lfloor \log_2 n \rfloor$. So in the example no path has more than $\lfloor \log_2 n \rfloor + 1$ red circles, and $k \le \lfloor \log_2 n \rfloor + 1$.

*The bound.* Now take any Japanese triangle. For circle $j$ of row $i$, let $f(i, j)$ be the largest number of red circles on a path from the top to that circle. Then $f(1, 1) = 1$, and

$$
f(i + 1, j) = \max\bigl(f(i, j - 1), f(i, j)\bigr) + \varepsilon(i + 1, j),
$$ {#eq:cons-ninja}

where a term with a place outside the row is left out, and $\varepsilon(i + 1, j)$ is 1 when the circle is red and 0 when it is not. The right of @fig:cons-japanese shows these numbers. Let $S_i$ be the sum and $M_i$ the largest of the numbers $f(i, 1), \dots, f(i, i)$. We want $M_n \ge \lfloor \log_2 n \rfloor + 1$. A single row gives no good lower bound for $M_i$, so we follow the sums, a proof that E. Chen's notes credit to H. Ng [@chen2023].

::: lemma lem:cons-ninja-sum (The sums grow)
For each $i \ge 1$, $S_{i+1} \ge S_i + M_i + 1$, and $M_i \ge S_i / i$.
:::

::: proof
The second claim holds because the largest of $i$ numbers is at least their mean. For the first, let $f(i, m) = M_i$. By @eq:cons-ninja, $f(i + 1, j) \ge f(i, j)$ for $j \le m$, and $f(i + 1, j) \ge f(i, j - 1)$ for $j \ge m + 1$. Add these $i + 1$ inequalities. The values $f(i, 1), \dots, f(i, m)$ occur on the right once, and $f(i, m), \dots, f(i, i)$ occur once. So the right side is $S_i + f(i, m) = S_i + M_i$. The red circle of row $i + 1$ adds 1 more.
:::

::: proof (Proof of @prop:cons-japanese)
The example gives $k \le \lfloor \log_2 n \rfloor + 1$. For the other direction, write $n = 2^c + r$ with $0 \le r < 2^c$, so $c = \lfloor \log_2 n \rfloor$. We prove by induction on $n$ that

$$
S_n \ge c n + 2 r + 1.
$$

For $n = 1$ we have $c = r = 0$ and $S_1 = 1$. Suppose the claim holds for $n$. By @lem:cons-ninja-sum, $M_n \ge S_n / n \ge c + (2r + 1)/n$. Here $2r + 1 > 0$, and $M_n$ is an integer, so $M_n \ge c + 1$. Then

$$
S_{n+1} \ge S_n + M_n + 1 \ge c n + 2r + 1 + c + 2 = c(n + 1) + 2(r + 1) + 1.
$$

If $r + 1 < 2^c$, then $n + 1 = 2^c + (r + 1)$ and this is the claim for $n + 1$. If $r + 1 = 2^c$, then $n + 1 = 2^{c+1}$, and the claim for $n + 1$ reads $S_{n+1} \ge (c + 1)(n + 1) + 1$. This is the same number, since $2(r + 1) = 2^{c+1} = n + 1$.

The step above also showed $M_n \ge c + 1$ for every $n$. The largest number in the last row is the most red circles on a ninja path, so some path has at least $\lfloor \log_2 n \rfloor + 1$ red circles.
:::

The example and the bound fit together with no room to spare. For the example, a short computation gives $S_n = c n + 2r + 1$ with equality for each $n$ up to 40. So each inequality in the proof is an equality for the example. The case $n = 4$ in @exr:cons-japanese-four is a small test of both halves.

## Stones at distance root 5

::: proposition prop:cons-stones (IMO 2018, Problem 4)
A site is any point $(x, y)$ in the plane such that $x$ and $y$ are both positive integers less than or equal to 20.

Initially, each of the 400 sites is unoccupied. Amy and Ben take turns placing stones with Amy going first. On her turn, Amy places a new red stone on an unoccupied site such that the distance between any two sites occupied by red stones is not equal to $\sqrt{5}$. On his turn, Ben places a new blue stone on any unoccupied site. (A site occupied by a blue stone is allowed to be at any distance from any other occupied site.) They stop as soon as a player cannot place a stone.

Find the greatest $K$ such that Amy can ensure that she places at least $K$ red stones, no matter how Ben places his blue stones.

This is Problem 4 of the olympiad held in Cluj-Napoca [@imo2018]. The answer is $K = 100$.
:::

Two sites are at distance $\sqrt{5}$ exactly when they differ by 1 in one coordinate and by 2 in the other, as for a knight on a chessboard. Here each player has a strategy, and each strategy is a construction: Amy's gives the bound $K \ge 100$, and Ben's gives $K \le 100$. @fig:cons-stones shows the two strategies.

::: figure fig:cons-stones {fig=d11-cons-stones}
Left: the sites of a 6 by 6 corner, with filled dots where $x + y$ is even. The eight steps of length $\sqrt{5}$ from one filled dot all end at hollow dots. Right: a 4 by 4 block of sites cut into four cycles of four sites, drawn with four kinds of line. Each step of a cycle has length $\sqrt{5}$.
:::

::: proof (Proof of @prop:cons-stones)
*Amy can place 100 stones.* A step of length $\sqrt{5}$ changes $x + y$ by 1 or 3, an odd number. So two sites with $x + y$ even are never at distance $\sqrt{5}$, as on the left of @fig:cons-stones. There are 200 such sites. Amy places each stone on a free site with $x + y$ even, and the distance rule always holds. Before her $i$th turn, the players have placed $2(i - 1)$ stones. For $i \le 100$ this is at most 198, so some site with $x + y$ even is still free.

*Ben can stop Amy at 100.* Cut the board into 25 blocks of 4 by 4 sites. Cut each block into four cycles, as on the right of @fig:cons-stones. With the sites of a block numbered $(0, 0)$ to $(3, 3)$, the cycles are

- $(0, 0), (1, 2), (3, 3), (2, 1)$;
- $(0, 1), (2, 0), (3, 2), (1, 3)$;
- $(0, 2), (1, 0), (3, 1), (2, 3)$;
- $(0, 3), (2, 2), (3, 0), (1, 1)$.

In each cycle, consecutive sites, and also the last and the first, are at distance $\sqrt{5}$. This gives 100 cycles that cover the board. When Amy places a stone, Ben places his stone on the opposite site of the same cycle, two steps away.

We show that this is always possible and that each cycle gets at most one red stone. Ben places a stone only in the cycle of the red stone of the turn before. So a cycle with no red stone is empty. When Amy places the first red stone in a cycle, the opposite site is free, and Ben takes it. After that, the two sites left in the cycle are at distance $\sqrt{5}$ from the red stone, so Amy can never use them. So Amy places at most one stone in each of the 100 cycles.
:::

The two halves of the proof meet the same number in different ways. Amy uses half of the board, and Ben makes each red stone cost four sites. In @exr:cons-stones-small the same two strategies work on a smaller board.

::: check chk:cons-sharp
1. In the example of @prop:cons-japanese for $n = 12$, where is the red circle of row 12?
2. Why does the example show that $k \le \lfloor \log_2 n \rfloor + 1$, and not the other inequality?
3. Compute $S_1, S_2, S_3$ for the triangle on the left of @fig:cons-japanese, and compare them with the bound $c n + 2r + 1$.
4. In Ben's strategy, why can a cycle never hold two red stones?
:::
