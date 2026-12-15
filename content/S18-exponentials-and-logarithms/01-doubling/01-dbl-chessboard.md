---
title: "Grains on a chessboard"
---

Number the squares of the board from 1 to 64. Square 1 holds 1 grain, square 2 holds 2 grains, and each square holds twice as much as the square before it.

## The grains on one square

Each step from a square to the next multiplies the count by 2. From square 1 to square $n$ there are $n - 1$ steps, so square $n$ holds
$$ 1 \cdot \underbrace{2 \cdot 2 \cdots 2}_{n - 1 \text{ factors}} = 2^{n-1} \text{ grains}. $$
Square 1 fits the rule too, since $2^0 = 1$ ([[zero-exponent]]). The last square holds $2^{63}$ grains. The powers of 2 grow fast, and one fact helps to estimate them: $2^{10} = 1024$, which is close to $10^3$.

::: example ex:dbl-last-square
Estimate $2^{63}$, and the mass of the rice on the last square. A grain of rice has a mass of about 25 mg.

We write $2^{63} = 2^3 \cdot \left(2^{10}\right)^6 \approx 8 \cdot \left(10^3\right)^6 = 8 \times 10^{18}$. The true value is $2^{63} = 9\,223\,372\,036\,854\,775\,808 \approx 9.2 \times 10^{18}$. The estimate is a little low, because $1024$ is a little more than $1000$.

The mass is about $9.2 \times 10^{18} \cdot 25 \text{ mg} = 2.3 \times 10^{20} \text{ mg}$. One tonne is $10^9$ mg, so this is $2.3 \times 10^{11}$ tonnes. The whole world grows less than $10^9$ tonnes of rice in a year. The last square needs the harvest of more than 200 years.
:::

## The grains on the whole board

The first squares hold $1, 2, 4, 8, 16$ grains. Add them up row by row in a table:

| squares | 1 | 1 to 2 | 1 to 3 | 1 to 4 | 1 to 5 |
|---|---|---|---|---|---|
| grains in all | 1 | 3 | 7 | 15 | 31 |

Each total is one less than a power of 2: $3 = 4 - 1$, $7 = 8 - 1$, $15 = 16 - 1$. The total on the first $n$ squares seems to be one less than the count on square $n + 1$. Here is the proof.

::: proposition prop:dbl-sum (The doubling sum)
For every whole number $n \ge 1$,
$$ 1 + 2 + 4 + \dots + 2^{n-1} = 2^n - 1. $$
:::

::: proof
Call the sum $S$. Multiply it by 2. Each term moves one place up:
$$ 2S = 2 + 4 + 8 + \dots + 2^{n-1} + 2^n. $$
The sums $2S$ and $S$ share the terms $2, 4, \dots, 2^{n-1}$. When we subtract $S$ from $2S$, these terms cancel. Only $2^n$ from $2S$ and $1$ from $S$ are left:
$$ S = 2S - S = 2^n - 1. $$
:::

@fig:dbl-sum shows the same fact with strips. It also gives a second way to say the result: each square holds one grain more than all the squares before it together.

::: figure fig:dbl-sum {fig=s18-dbl-sum width=0.85}
The doubling sum as strips. The strips of length 1, 2, 4 and 8 fill a strip of length 16 except for one unit. In the same way, $1 + 2 + \dots + 2^{n-1}$ falls short of $2^n$ by 1.
:::

For the board, $n = 64$, and the total is
$$ 2^{64} - 1 = 18\,446\,744\,073\,709\,551\,615 \approx 1.8 \times 10^{19} \text{ grains}. $$
This is about $4.6 \times 10^{11}$ tonnes of rice, the harvest of more than 500 years. The king could not pay.

## Folding paper

Doubling is not only a story. Fold a sheet of paper in half, again and again. Each fold doubles the number of layers, so after $n$ folds the stack has $2^n$ layers (@fig:dbl-fold).

::: figure fig:dbl-fold {fig=s18-dbl-fold width=0.9}
A sheet folded in half again and again, seen from the side. After 0, 1, 2, 3 and 4 folds the stack has 1, 2, 4, 8 and 16 layers. The width halves at each fold, and the thickness doubles.
:::

::: example ex:dbl-paper-moon
A sheet of paper is 0.1 mm thick. How thick is the stack after 42 folds, if we could fold so often?

The stack has $2^{42}$ layers, and $2^{42} = 4\,398\,046\,511\,104 \approx 4.4 \times 10^{12}$. Its thickness is $4.4 \times 10^{12} \cdot 0.1 \text{ mm} = 4.4 \times 10^{11} \text{ mm}$. One kilometre is $10^6$ mm, so the stack is about $440\,000$ km thick. The Moon is about $384\,000$ km from the Earth. The stack would reach past the Moon.
:::

In practice, nobody folds a sheet more than about a dozen times, because the stack becomes too thick and too short. The numbers show why: after 12 folds the stack has 4096 layers.

::: check chk:dbl-chessboard
1. How many grains are on square 10 of the board? How many are on squares 1 to 10 together?
2. Use the doubling sum to compute $1 + 2 + 4 + \dots + 1024$.
3. Estimate $2^{30}$ with $2^{10} \approx 10^3$. Is the true value larger or smaller than the estimate?
4. Lan saves 1 coin on day 1, 2 coins on day 2, 4 coins on day 3, and so on. On which day does her total first pass 1000 coins?
:::
