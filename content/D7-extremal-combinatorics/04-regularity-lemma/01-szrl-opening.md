---
title: A graph from far away
---

Let us describe the graph of @fig:szrl-opening with numbers. Let $V_1, V_2, V_3$ be the three groups of 20 vertices. In the block with the rows of $V_i$ and the columns of $V_j$ we count the black cells and divide by the number $20 \cdot 20 = 400$ of all cells.

| | $V_1$ | $V_2$ | $V_3$ |
| --- | --- | --- | --- |
| $V_1$ | 344 of 400, 0.860 | 207 of 400, 0.518 | 43 of 400, 0.108 |
| $V_2$ | 207 of 400, 0.518 | 50 of 400, 0.125 | 326 of 400, 0.815 |
| $V_3$ | 43 of 400, 0.108 | 326 of 400, 0.815 | 154 of 400, 0.385 |

The black cells of the whole matrix are $344 + 50 + 154 + 2(207 + 43 + 326) = 1700 = 2 \cdot 850$, since each edge gives two cells. The table has six different numbers in place of the $\binom{60}{2} = 1770$ yes-or-no answers that fix the graph.

Take the first 10 vertices of $V_2$ and the first 10 vertices of $V_3$. If the block of $V_2$ and $V_3$ is an even gray, then about 81 or 82 of the 100 cells between these sets are black. We did not look at them. The table also predicts other numbers. Three random vertices, one from each group, form a triangle with a probability of about $\frac{207}{400} \cdot \frac{326}{400} \cdot \frac{43}{400} \approx 0.0453$. So there are about $0.0453 \cdot 20^3 \approx 363$ triangles with a vertex in each group.

These predictions can fail. Suppose that in a block of density $\frac{1}{2}$ the upper left quarter and the lower right quarter are black and the other two quarters are white. The number $\frac{1}{2}$ is right for the block and wrong for each quarter. Such a block is not an even gray. We can repair this and split the two groups into halves. Then all four new blocks have the density 0 or 1, and the description is perfect.

So there are three questions.

1. When is a block an even gray? The answer is a definition with one parameter $\varepsilon$, in @sec:szrl-regular-pairs.
2. If a description is bad, does a finer one help? Splitting can make new bad blocks at other places. We need a number that shows progress. This is the energy, in @sec:szrl-energy.
3. How many groups do we need? If each vertex is its own group, the description is perfect, but it is as long as the graph. The lemma of @sec:szrl-regularity says that a bounded number of groups is enough for all graphs.

The lemma allows some bad blocks, which cover a small part of the matrix. @sec:szrl-bounds shows that this exception is necessary.

::: check chk:szrl-opening
1. How many triangles with one vertex in each group would you expect in the graph of @fig:szrl-opening if all three numbers between different groups were 0.5?
2. A graph has 40 vertices and consists of two disjoint copies of $K_{20}$. Which table describes it with two groups? What does the table with one group say?
3. Can an entry on the diagonal of such a table be 1?
:::
