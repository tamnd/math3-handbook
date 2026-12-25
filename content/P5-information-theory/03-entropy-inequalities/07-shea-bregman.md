---
title: Perfect matchings
---

Five persons sit in a row, and each one moves by at most one seat or stays. In how many ways can they sit again, one person on each seat? The persons at the ends have 2 choices, the others have 3. The product $2 \cdot 3 \cdot 3 \cdot 3 \cdot 2 = 108$ counts all choices, but most of them put two persons on one seat. A program finds 8 ways.

This is a question about a bipartite graph. On one side are the persons, which we call the *rows*, and on the other side the seats, the *columns*. Row $i$ is joined to the $r_i$ columns that it may use. The solutions are the perfect matchings of the graph (@def:perfect-matching). Such a matching is a bijection $\sigma$ from the rows to the columns such that row $i$ and column $\sigma(i)$ are always adjacent.

::: theorem thm:shea-bregman (Brègman's theorem) {lean="none: not in Mathlib, which has the permanent as Matrix.permanent"}
Let $G$ be a bipartite graph with $n$ rows and $n$ columns, and let $r_1, \ldots, r_n \ge 1$ be the degrees of the rows. Then $G$ has at most
$$ \prod_{i=1}^n (r_i!)^{1/r_i} $$
perfect matchings.
:::

This is **Brègman's theorem**. In the example the bound is $2^{1/2} \cdot 6^{1/3} \cdot 6^{1/3} \cdot 6^{1/3} \cdot 2^{1/2} = 12$, far below 108. If a row has the degree 0, there is no perfect matching, and the formula has no meaning.

The number of perfect matchings is also the *permanent* $\sum_\sigma \prod_i a_{i \sigma(i)}$ of the matrix with $a_{ij} = 1$ if row $i$ and column $j$ are adjacent, and $a_{ij} = 0$ if they are not. It is the formula of the determinant without the signs.

## A random order of the rows

Let $\sigma$ be a uniform random perfect matching. If $M$ is their number, then $\log M = H(\sigma)$. The chain rule in the natural order gives $H(\sigma) \le \sum_i \log r_i$, and this is only the product of the choices. We must use that some columns of row $i$ are already taken when its turn comes. How many are taken depends on the order of the rows. The idea of Radhakrishnan is to choose the order at random [@radhakrishnan1997].

Let $\tau$ be an order of the rows, so row $i$ has the turn $\tau(i) \in \{1, \ldots, n\}$. We say that a column is *free* at the turn of row $i$ if it is not $\sigma(k)$ for a row $k$ with $\tau(k) < \tau(i)$. Let $N_i(\sigma, \tau)$ be the number of free columns that are adjacent to row $i$. The column $\sigma(i)$ is always one of them, so $1 \le N_i(\sigma, \tau) \le r_i$. @fig:shea-bregman shows an example.

::: figure fig:shea-bregman {fig=p5-shea-bregman width=1.0 panels=2}
Left: the five persons and the five seats with one perfect matching (thick lines). Right: the turns of the three rows that own a seat of row 3 in this matching, in the $3! = 6$ possible orders. The number of free seats of row 3 is 3 if row 3 comes first, 2 if it comes second and 1 if it comes last.
:::

::: proof
If there is no perfect matching, the claim holds, since the product is positive. Let $M \ge 1$.

*A fixed order.* Fix $\tau$. The matching $\sigma$ is the list of the variables $\sigma(1), \ldots, \sigma(n)$. We expand $H(\sigma)$ with the chain rule in the order $\tau$. The term of row $i$ is the entropy of $\sigma(i)$ under the condition $W_i$, the list of the columns $\sigma(k)$ of the rows $k$ with $\tau(k) < \tau(i)$. A value of $W_i$ determines the free columns, so $N_i$ is a function of $W_i$. Under this value, $\sigma(i)$ is one of the $N_i$ free columns of row $i$, and its entropy is at most $\log N_i$. The conditional entropy is the mean over the values of $W_i$. So
$$ \log M = H(\sigma) \le \sum_{i=1}^n \mathbb{E}_\sigma \log N_i(\sigma, \tau) . $$ {#eq:shea-fixed-order}

*The mean over the orders.* The left side of @eq:shea-fixed-order does not depend on $\tau$. Take the mean over all $n!$ orders. All sums are finite, so we can exchange them:
$$ \log M \le \sum_{i=1}^n \frac1M \sum_\sigma \left( \frac1{n!} \sum_\tau \log N_i(\sigma, \tau) \right) . $$ {#eq:shea-mean-order}

*One matching and one row.* Now fix $\sigma$ and $i$, and look at the bracket. Each of the $r_i$ columns that are adjacent to row $i$ belongs to one row in the matching $\sigma$. Let $R$ be the set of these $r_i$ rows. It contains $i$. A column of row $i$ is free at the turn of $i$ exactly if its row in $R$ does not come before $i$. So $N_i(\sigma, \tau)$ is the number of rows in $R$ that do not come before $i$, with $i$ included. In a random order $\tau$ the row $i$ is the first of $R$, the second of $R$, and so on up to the last, each with the chance $\frac1{r_i}$. Hence $N_i(\sigma, \tau)$ takes each of the values $r_i, r_i - 1, \ldots, 1$ with the chance $\frac1{r_i}$. The bracket is
$$ \frac1{r_i} \sum_{k=1}^{r_i} \log k = \frac{\log(r_i!)}{r_i} . $$
This number does not depend on $\sigma$. So the mean over $\sigma$ in @eq:shea-mean-order changes nothing, and $\log M \le \sum_i \frac1{r_i} \log(r_i!)$.
:::

The order of the steps matters. For a fixed order $\tau$ and a random $\sigma$ we do not know the law of $N_i$. It depends on the graph. For a fixed $\sigma$ and a random order it depends on $r_i$ only.

::: example ex:shea-blocks (Blocks)
Let $G$ be two disjoint copies of $K_{3,3}$, so $n = 6$ and all $r_i = 3$. Each block has $3! = 6$ perfect matchings, and $G$ has 36. The bound is $6^{6/3} = 36$. In general, disjoint copies of $K_{r,r}$ give equality. The 6-cycle has 2 perfect matchings, and there the bound is $2^{3/2} = 2.83$.

If all degrees are $r$, the bound says $M \le (r!)^{n/r}$. By Stirling's formula $(r!)^{1/r}$ is about $\frac re$ for large $r$. So each row has on average $\frac re$ choices instead of $r$. This is the factor that we lose because other rows take columns.
:::

The five persons show what a fixed order can do. In the natural order the rows before row $i$ have taken all but one of the first $i$ seats. So row $i \le 4$ always has two free seats, one of the first $i$ and the seat $i + 1$, and row 5 has one. Then @eq:shea-fixed-order gives $M \le 2^4 = 16$. The program tries all 120 orders, and the best one gives 10.09. The random order gives 12 for this graph and for every other graph with the same degrees.

::: check chk:shea-bregman
1. Compute the bound for the graph with $n = 3$ in which row 1 is adjacent to all columns, row 2 to the columns 1 and 2, and row 3 to column 3. How many perfect matchings are there?
2. Why is $N_i(\sigma, \tau)$ never 0?
3. Where would the proof fail if we fixed $\tau$ and claimed that $N_i$ is uniform on $\{1, \ldots, r_i\}$?
:::
