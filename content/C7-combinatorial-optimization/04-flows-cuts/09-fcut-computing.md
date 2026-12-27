---
title: Computing
---

A flow of value 3 and a cut of capacity 3 prove each other. The package `examples/C7/flows` returns such pairs, and small functions check them: a flow with a cut for the largest value, a flow with prices for the smallest cost. All numbers are integers.

| problem | certificate | steps |
| --- | --- | --- |
| largest flow, push and relabel | a cut | $O(n^2 m)$ |
| cheapest flow of value $k$ | prices | $O(k(n^2 + m))$, integral data |
| cheapest flow, smallest means | prices | $O(n^2 m^3 \log n)$ |
| Gomory-Hu tree | $n - 1$ flows | $n - 1$ flows |
| global minimum cut | none that is short | $O(n^3)$ |

For the last row the tests compare with a list of all cuts of small random graphs.

## Push and relabel against Dinitz

How do the bounds compare with real runs? We count how often a program looks at a residual arc. *Random networks* have five arcs out of each vertex. *Grids* have $k$ rows and $k$ columns, with arcs to the right, up and down, and lead from the first column to the last one. The capacities are random from 1 to 100. Each number is the sum over ten networks.

| network | vertices | Dinitz | first in, first out | highest | highest, gaps |
| --- | --- | --- | --- | --- | --- |
| random | 102 | 75977 | 436741 | 430644 | 58131 |
| random | 198 | 161733 | 6726362 | 6698917 | 160709 |
| random | 402 | 322881 | 18597587 | 18520774 | 360385 |
| grid | 102 | 110415 | 202561 | 178181 | 35310 |
| grid | 198 | 277203 | 1493563 | 1607523 | 122957 |
| grid | 402 | 933259 | 3992700 | 4155252 | 256831 |

Three things can be seen. All numbers are far below $n^2 m$. Without the rule for gaps, push and relabel loses to Dinitz everywhere, although its bound for the highest vertex is better. The water that cannot reach $t$ climbs step by step to the height $n$. With the rule for gaps it wins on the grids, and on random networks the two are about equal. *A bound for the worst case does not say which program is faster on your data.* The search for the highest vertex is not counted. With one list for each height it is cheap.

## A tree and many runs

The program for the tree of cuts makes seven flows for the map and returns the tree of @ex:fcut-seven-steps. On 100 random graphs with up to nine vertices the tests compare each pair and each edge of the tree with the list of all cuts.

For the contraction we made 100000 runs on the map. The best cut around D, F, G came out 27518 times, that is in $27.5$ percent of the runs. The bound of @thm:fcut-karger is $1/28$, or $3.6$ percent. On the cycle with eight vertices the bound is exact by @ex:fcut-cycle-cuts. There one fixed cut came out 3519 times, and $100000/28$ is about 3571.

## Nearly linear time

All bounds of this chapter are products such as $n^2 m$, far above the size of the input. In 2022 Chen, Kyng, Liu, Peng, Probst Gutenberg and Sachdeva gave an algorithm that finds an exact largest flow, and also an exact minimum cost flow, in $m^{1 + o(1)}$ steps [@chen2022; @chen2025]. The demands, costs and capacities must be integers that are bounded by a polynomial in the size of the network, and the algorithm uses random choices. A version without random choices followed in 2023 [@vandenbrand2023]. We state this and use it nowhere. As in @sec:fcut-mean-cycle, the flow is built from many good cycles, and a data structure finds each of them in $m^{o(1)}$ steps on average.

::: check chk:fcut-computing
1. A program returns a flow with costs, but no prices. How can you find prices for the test, and what does it cost?
2. On the grid with 402 vertices, how many times more arcs does Dinitz look at than push and relabel with the highest vertex and gaps?
3. Which two numbers must a checker compare to accept a largest flow?
:::
