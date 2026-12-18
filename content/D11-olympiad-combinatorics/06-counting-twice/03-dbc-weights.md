---
title: Weights and averages
---

A table of 0s and 1s is a special case. Put any numbers $w(a, b)$ in the cells of a table with rows $a \in A$ and columns $b \in B$. The sum of all the cells is the sum of the row sums, and it is also the sum of the column sums:
$$ \sum_{a \in A} \sum_{b \in B} w(a, b) = \sum_{b \in B} \sum_{a \in A} w(a, b) . $$ {#eq:dbc-swap}
This is no more than a change of the order of a finite sum. It is useful when the rows are hard to add and the columns are easy. The fixed points of permutations are the standard example.

## Fixed points

A fixed point of a permutation $\sigma$ of $\{1, \dots, n\}$ is a number $i$ with $\sigma(i) = i$. Let $p_n(k)$ be the number of permutations of $\{1, \dots, n\}$ with exactly $k$ fixed points. For $n = 3$ the six permutations, written as the lists $\sigma(1), \sigma(2), \sigma(3)$, are in @fig:dbc-fixed-points. The identity has 3 fixed points, the three transpositions have 1 each, and the two cycles of length 3 have none. So $p_3(0), p_3(1), p_3(2), p_3(3)$ are $2, 3, 0, 1$.

::: figure fig:dbc-fixed-points {fig=d11-dbc-fixed-points}
The six permutations of $1, 2, 3$, one in each row, with a shaded cell in column $i$ when $\sigma(i) = i$. The row sums are the numbers of fixed points, $3, 1, 1, 1, 0, 0$. Each column sum is $2! = 2$, the number of permutations that fix $i$. Both ways give $6 = 3!$ shaded cells.
:::

There is no simple formula for $p_n(k)$. The case $k = 0$ is the number $D_n$ of derangements of D1 Chapter 5, and a permutation with $k$ fixed points is a choice of the $k$ points and a derangement of the others, so $p_n(k) = \binom{n}{k} D_{n-k}$. Yet a weighted sum of the $p_n(k)$ has a clean value.

::: proposition prop:dbc-fixed-points (IMO 1987, Problem 1)
For $n \ge 1$,
$$ \sum_{k=0}^{n} k \, p_n(k) = n! $$
[@imo1987].
:::

::: proof
Count the pairs $(\sigma, i)$, where $\sigma$ is a permutation of $\{1, \dots, n\}$ and $i$ is a fixed point of $\sigma$. These pairs are the shaded cells of a table like @fig:dbc-fixed-points, with $n!$ rows and $n$ columns.

By rows: a permutation with $k$ fixed points gives $k$ pairs, and $p_n(k)$ permutations have $k$ fixed points. So the number of pairs is $\sum_k k \, p_n(k)$.

By columns: the permutations that fix $i$ are the permutations of the other $n - 1$ numbers, with $i$ kept in its place. There are $(n - 1)!$ of them. So the number of pairs is $n \cdot (n - 1)! = n!$.
:::

::: lean prop:dbc-fixed-points
:::

With $p_n(k) = \binom{n}{k} D_{n-k}$, the proposition is the identity $\sum_k k \binom{n}{k} D_{n-k} = n!$. A proof from a formula for $D_n$ is possible, but it is longer, and it hides why the answer is $n!$.

## The same count as an expectation

Choose a permutation $\sigma$ of $\{1, \dots, n\}$ at random, each with probability $1/n!$, and let $X(\sigma)$ be its number of fixed points. Divide the proposition by $n!$:
$$ \mathbb{E}[X] = \sum_{k=0}^{n} k \, \frac{p_n(k)}{n!} = 1 . $$
On average, a random permutation has exactly one fixed point, for every $n$. For $n = 3$ the six permutations have $3 + 1 + 1 + 1 + 0 + 0 = 6$ fixed points, one each on average.

The proof is the linearity of expectation of D1 Chapter 15 (@thm:linearity-expectation-finite). Let $I_i$ be the indicator variable of the event $\sigma(i) = i$ (@def:indicator-variable). Then $X = I_1 + \dots + I_n$, and
$$ \mathbb{E}[X] = \sum_{i=1}^{n} \mathbb{E}[I_i] = \sum_{i=1}^{n} \frac{(n - 1)!}{n!} = n \cdot \frac{1}{n} = 1 . $$
The sum $\sum_\sigma X(\sigma)$ adds the rows of the table, and the sum $\sum_i \mathbb{E}[I_i]$ adds the columns. So linearity of expectation for a uniform choice is @eq:dbc-swap, divided by the number of rows. Many olympiad problems that ask for a sum over all permutations, all subsets or all colourings become short when you read the sum as an expectation and split the quantity into indicators.

The same idea counts pairs of fixed points. The number $X(X - 1)$ counts the ordered pairs $(i, j)$ of different fixed points, and a pair of columns gives the permutations that fix both $i$ and $j$. @exr:dbc-second-moment carries this out, and finds that $X$ has the variance 1 for every $n \ge 2$.

## Cycles

The weights may be more interesting than fixed points. A permutation splits $\{1, \dots, n\}$ into cycles, by the [[cycle-decomposition|cycle decomposition]] of D1 Chapter 8. For example, the permutation $2, 3, 1, 5, 4$ of $\{1, \dots, 5\}$ has the cycles $(1\,2\,3)$ and $(4\,5)$.

::: example ex:dbc-cycles (The average number of cycles)
Let $c(\sigma)$ be the number of cycles of $\sigma$. We count the pairs $(\sigma, C)$ where $C$ is a cycle of $\sigma$. Fix a set $S$ of $k$ numbers. The permutations that have $S$ as one cycle are a cyclic order of $S$, in $(k - 1)!$ ways, and any permutation of the other $n - k$ numbers. So $S$ is a cycle of exactly $(k - 1)! \, (n - k)!$ permutations. Sum over the $\binom{n}{k}$ sets of size $k$, and then over $k$:
$$ \sum_{\sigma} c(\sigma) = \sum_{k=1}^{n} \binom{n}{k} (k - 1)! \, (n - k)! = \sum_{k=1}^{n} \frac{n!}{k} = n! \Bigl( 1 + \frac12 + \dots + \frac1n \Bigr) . $$
So a random permutation has on average $1 + \frac12 + \dots + \frac1n$ cycles, about $\ln n$. For $n = 3$ the cycles number $3 + 2 + 2 + 2 + 1 + 1 = 11 = 6 \cdot \frac{11}{6}$.
:::

In the terms of @eq:dbc-swap, the rows are the permutations and the columns are the nonempty subsets $S$, with the weight 1 when $S$ is a cycle of $\sigma$. The rows are hard to add, and each column is a single product.

::: check chk:dbc-weights
1. List the 24 permutations of $\{1, 2, 3, 4\}$ by their numbers of fixed points, and check that $p_4(0), \dots, p_4(4)$ are $9, 8, 6, 0, 1$. Then check @prop:dbc-fixed-points for $n = 4$.
2. Use $p_n(k) = \binom{n}{k} D_{n-k}$ to compute $p_4(2)$ again.
3. How many permutations of $\{1, \dots, 6\}$ have the set $\{1, 2, 3\}$ as one of their cycles?
:::
