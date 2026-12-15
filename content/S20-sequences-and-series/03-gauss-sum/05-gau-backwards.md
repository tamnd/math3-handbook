---
title: "From the sum back to the number of terms"
---

So far we knew the number of terms and found the sum. Often the question runs the other way. How many terms of $1 + 2 + 3 + \dots$ do we need to pass 1000? How many people shook hands, if there were 66 handshakes? The sum of an arithmetic series is a quadratic expression in $n$, so these questions lead to a [[quadratic-equation]] for $n$.

## Solving for the number of terms

::: example ex:gau-reach (Passing 1000)
How many terms of $1 + 2 + 3 + \dots$ must we add to reach at least 1000?

We need $\frac{n(n + 1)}{2} \ge 1000$, so $n^2 + n - 2000 \ge 0$. The equation $n^2 + n - 2000 = 0$ has the positive root
$$ n = \frac{-1 + \sqrt{1 + 8000}}{2} = \frac{-1 + \sqrt{8001}}{2} \approx 44.2, $$
by the [[quadratic-formula]]. The sums grow with $n$, so the first whole number past the root is the answer: $n = 45$. Check: $T_{44} = 990$ is too small and $T_{45} = 1035$ is large enough.
:::

::: example ex:gau-exact (A sum with a known value)
How many terms of $3 + 7 + 11 + \dots$ add up to 820?

Here $a_1 = 3$ and $d = 4$, so by @thm:gau-sum
$$ S_n = \frac{n\left(6 + 4(n - 1)\right)}{2} = n(2n + 1). $$
We solve $2n^2 + n - 820 = 0$. The discriminant is $1 + 8 \cdot 820 = 6561 = 81^2$, so $n = \frac{-1 \pm 81}{4}$, which is 20 or $-20.5$. The number of terms is a whole number at least 1, so $n = 20$. Check: $a_{20} = 3 + 19 \cdot 4 = 79$ and $\frac{20(3 + 79)}{2} = 820$.
:::

::: pitfall pit:gau-roots (Not every root is an answer)
A root of the equation answers the question only if it is a whole number $n \ge 1$, and only if the terms make sense. If $1 + 2 + \dots + n = 100$, then $n^2 + n - 200 = 0$. Its discriminant 801 is not a square, so no whole number $n$ gives the sum 100. The sums jump from $T_{13} = 91$ to $T_{14} = 105$.
:::

::: example ex:gau-logs (A pile of logs)
Kenji stacks 200 logs in a pile. The bottom row has 20 logs, and each row has one log fewer than the row below it, as in @fig:gau-logs. How many rows are there?

The rows make an arithmetic sequence with $a_1 = 20$ and $d = -1$, so
$$ S_n = \frac{n\left(40 - (n - 1)\right)}{2} = \frac{n(41 - n)}{2}. $$
From $S_n = 200$ we get $n^2 - 41n + 400 = 0$, so $(n - 16)(n - 25) = 0$. Both roots are positive whole numbers. But a pile of 25 rows needs $20 - 24 = -4$ logs in its top row, which is not possible. So the pile has 16 rows, and the top row has $20 - 15 = 5$ logs.
:::

::: figure fig:gau-logs {fig=s20-gau-logs width=0.7}
A smaller pile of the same kind: 8 logs in the bottom row and one log fewer in each row above. Its 4 rows hold $8 + 7 + 6 + 5 = \frac{4(8 + 5)}{2} = 26$ logs.
:::

## Handshakes

Each person in a room shakes hands once with each other person. How many handshakes are there? @fig:gau-handshakes (a) shows 6 people as points on a circle, and each handshake as a segment between two points.

::: figure fig:gau-handshakes {fig=s20-gau-handshakes width=0.9}
(a) Six people and the 15 handshakes between them, with $5 + 4 + 3 + 2 + 1 = 15$. (b) The 6 sides and the 9 diagonals of a hexagon. The diagonals are the handshakes of (a) less the 6 sides.
:::

::: proposition prop:gau-handshakes (Handshakes)
If each of $n$ people shakes hands once with each other person, there are $\frac{n(n - 1)}{2}$ handshakes.
:::

::: proof
Put the people in a row. The first person shakes hands with the $n - 1$ people after her. The second person shakes hands with the $n - 2$ people after him, and so on. The last person has nobody after him. This counts each handshake once, with the person who comes first in the row. So the count is $(n - 1) + (n - 2) + \dots + 1 + 0 = T_{n - 1} = \frac{(n - 1)n}{2}$.
:::

There is a second proof. Each of the $n$ people shakes $n - 1$ hands, which makes $n(n - 1)$. But this counts each handshake twice, once for each of its two people.

If there were 66 handshakes, then $n(n - 1) = 132$. The equation $n^2 - n - 132 = 0$ factors as $(n - 12)(n + 11) = 0$, so there were 12 people.

## Diagonals of a polygon

A [[diagonal]] of a [[polygon]] joins two corners that are not neighbours. In @fig:gau-handshakes (b) the segments between the 6 corners of a hexagon are the 15 handshakes of (a). Six of them are sides, so the hexagon has $15 - 6 = 9$ diagonals. In the same way, a polygon with $n$ corners has
$$ \frac{n(n - 1)}{2} - n = \frac{n(n - 3)}{2} $$
diagonals. Which polygon has 35 diagonals? From $n(n - 3) = 70$ we get $n^2 - 3n - 70 = 0$, so $(n - 10)(n + 7) = 0$ and $n = 10$.

::: check chk:gau-backwards
1. How many terms of $1 + 2 + 3 + \dots$ must we add to reach at least 500?
2. How many terms of $5 + 7 + 9 + \dots$ add up to 192?
3. At a party there were 45 handshakes. How many people were there?
4. Is there a polygon with 30 diagonals?
:::
