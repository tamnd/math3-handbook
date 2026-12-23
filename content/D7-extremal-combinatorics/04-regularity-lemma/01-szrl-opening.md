---
title: A graph from far away
---

Let us describe the graph of @fig:szrl-opening with numbers. Let $V_1, V_2, V_3$ be the three groups of 20 vertices. For two groups $V_i$ and $V_j$ we count the black cells in the block with the rows of $V_i$ and the columns of $V_j$, and divide by the number $20 \cdot 20 = 400$ of all its cells. The table shows the results.

| | $V_1$ | $V_2$ | $V_3$ |
| --- | --- | --- | --- |
| $V_1$ | 344 of 400, 0.860 | 207 of 400, 0.518 | 43 of 400, 0.108 |
| $V_2$ | 207 of 400, 0.518 | 50 of 400, 0.125 | 326 of 400, 0.815 |
| $V_3$ | 43 of 400, 0.108 | 326 of 400, 0.815 | 154 of 400, 0.385 |

The black cells of the whole matrix are $344 + 50 + 154 + 2(207 + 43 + 326) = 1700 = 2 \cdot 850$, since each edge gives two cells. The table has six different numbers in place of the $\binom{60}{2} = 1770$ yes-or-no answers that fix the graph.

## What the description can tell

How much does the table say about the graph? Take the 10 vertices of $V_2$ and the 10 vertices of $V_3$ that come first in the picture. If the block of $V_2$ and $V_3$ is an even gray, then about 81 or 82 of the 100 cells between these sets are black. We did not look at them. The table predicts the number of edges between all large sets of vertices, and with it many other numbers. For example, take a random vertex from each group. The three vertices form a triangle with a probability of about $0.518 \cdot 0.815 \cdot 0.108 \approx 0.045$. So there are about $0.045 \cdot 20^3 = 360$ triangles with a vertex in each group.

These predictions can fail. Suppose that in a block of density $\frac{1}{2}$ the upper left quarter and the lower right quarter are black and the other two quarters are white. The number $\frac{1}{2}$ is right for the block and wrong for each quarter. Such a block is not an even gray, and its number does not describe it. We can repair this and split the two groups into halves. Then all four new blocks have the density 0 or 1, and the description is perfect.

So there are three questions.

1. When is a block an even gray? The answer is a definition with one parameter $\varepsilon$, in @sec:szrl-regular-pairs.
2. If a description is bad, does a finer one help? Splitting repaired the block above, but it can make new bad blocks at other places. We need a number that shows that we make progress. This is the energy, in @sec:szrl-energy.
3. How many groups do we need? If each vertex is its own group, all blocks have one cell and the description is perfect, but it is as long as the graph. The lemma of @sec:szrl-regularity says that a bounded number of groups is enough for all graphs, however many vertices they have.

Two groups are allowed to have a bad block. We will see in @sec:szrl-bounds that this exception is necessary: there are graphs for which every description with few groups has some bad blocks. But the bad blocks cover only a small part of the matrix.

::: check chk:szrl-opening
1. How many triangles with one vertex in each group would you expect in the graph of @fig:szrl-opening if all three numbers between different groups were 0.5?
2. A graph has 40 vertices and consists of two disjoint copies of $K_{20}$. Which table describes it with two groups? What does the table with one group say?
3. Can an entry on the diagonal of such a table be 1?
:::
