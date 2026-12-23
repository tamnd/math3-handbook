---
title: Ones without a rectangle
---

We begin with the table of @fig:zara-opening. A *matrix of zeros and ones* with $m$ rows and $n$ columns is such a table in general. Two rows and two columns form a rectangle if the four places where they meet all hold a one.

## The table with 7 rows

Why are 22 ones too many? Let $c_j$ be the number of ones in the column $j$. The column $j$ contains $\binom{c_j}{2}$ pairs of ones, and each pair lies in a pair of rows. If a pair of rows occurs twice, then two columns have ones in the same two rows, and this is a rectangle. So without a rectangle
$$ \sum_{j=1}^{7} \binom{c_j}{2} \le \binom{7}{2} = 21 . $$ {#eq:zara-seven}
Now let $\sum_j c_j = 22$. The sum on the left is smallest when the $c_j$ are as equal as possible. If two of them differ by 2 or more, move a one from the larger column to the smaller one, and the sum gets smaller. So the least value belongs to six columns with 3 ones and one column with 4 ones, and it is $6 \cdot 3 + 6 = 24$. This is more than 21. A table with more than 22 ones contains a table with 22 ones, so 21 is the largest number.

The table with 21 ones comes from the seven points and seven lines in @fig:zara-opening. Each line has 3 points, each point is on 3 lines, and every two points are on exactly one line. This system is the [Fano plane]{.idx}. With 21 ones the bound @eq:zara-seven is met with equality: each pair of rows shares exactly one column.

## The function of Zarankiewicz

In 1951 K. Zarankiewicz asked such a question for blocks with 3 rows and 3 columns. We allow blocks of every size.

::: definition def:zara-function (Zarankiewicz function)
Let $m, n, s, t \ge 1$ be whole numbers. Take a matrix of zeros and ones with $m$ rows and $n$ columns. Suppose that there are $s$ different rows and $t$ different columns such that all $st$ places where they meet hold a one. Then the matrix contains an $s$ by $t$ *block of ones*. The rows and the columns need not be next to each other. The **Zarankiewicz function** $z(m, n; s, t)$ is the largest number of ones in a matrix with $m$ rows and $n$ columns that contains no $s$ by $t$ block of ones.
:::

So $z(7, 7; 2, 2) = 21$. Some authors use the least number that forces a block, which is larger by one if $s \le m$ and $t \le n$. If $s > m$ or $t > n$, then no block is possible, and $z(m, n; s, t) = mn$. If we exchange the rows and the columns, we get $z(m, n; s, t) = z(n, m; t, s)$.

A matrix with $m$ rows and $n$ columns is the same thing as a [[bipartite-graph|bipartite graph]] whose classes are the set of rows and the set of columns. The ones are the edges. An $s$ by $t$ block is a [[complete-bipartite-graph|complete bipartite graph]] $K_{s,t}$ with its class of size $s$ among the rows. So $z(m, n; t, t)$ is the largest number of edges of a $K_{t,t}$-free bipartite graph with classes of sizes $m$ and $n$.

::: pitfall pit:zara-order (The order of s and t matters)
A matrix without a 1 by 2 block has at most one one in each row, so $z(2, 3; 1, 2) = 2$. A matrix without a 2 by 1 block has at most one one in each column, so $z(2, 3; 2, 1) = 3$. In the graph both blocks are a path with two edges. So for $s \ne t$ the function $z(m, n; s, t)$ does not forbid every copy of $K_{s,t}$, only the copies with $s$ vertices among the rows.
:::

::: example ex:zara-small (Seven values)
For $n = 1, \dots, 7$ the values of $z(n, n; 2, 2)$ are
$$ 1, \quad 3, \quad 6, \quad 9, \quad 12, \quad 16, \quad 21 . $$
For $n = 1$ take a single one, and for $n = 2$ take three ones. The other lower bounds all come from the matrix with 21 ones. Remove $j$ rows and $j$ columns. Each row and each column has 3 ones, so $6j$ ones go, but the ones in both a removed row and a removed column are counted twice. If there are $r$ such ones, then $21 - 6j + r$ ones stay. To keep many ones we want many of them in the removed part, and this part has no rectangle either.

- For $j = 2$ take the points 1 and 2 and the lines 123 and 145. They hold $r = 3$ ones, and $21 - 12 + 3 = 12$ ones stay in 5 rows and 5 columns.
- For $j = 3$ take the points 1, 2, 4 and the lines 123, 145, 246. They hold $r = 6$ ones, and $21 - 18 + 6 = 9$ ones stay in 4 rows and 4 columns.
- For $j = 4$ take for the removed part a part with 4 points, 4 lines and 9 ones, from the case $j = 3$. Then $21 - 24 + 9 = 6$ ones stay in 3 rows and 3 columns.

The case $n = 6$ is @exr:zara-six. For the upper bounds use the argument above. For $n = 5$, thirteen ones in 5 columns give at least $3 \cdot 3 + 2 \cdot 1 = 11$ pairs, and only $\binom{5}{2} = 10$ are allowed. For $n = 4$, ten ones give at least $1 + 1 + 3 + 3 = 8 > 6$ pairs. For $n = 3$, seven ones give at least $1 + 1 + 3 = 5 > 3$ pairs. For $n = 2$ four ones are a rectangle.
:::

One count is exact for matrices that are much wider than high.

::: proposition prop:zara-wide (Wide matrices)
If $m \ge 2$ and $n \ge \binom{m}{2}$, then $z(m, n; 2, 2) = n + \binom{m}{2}$.
:::

::: proof
Let a matrix without a rectangle have $c_j$ ones in the column $j$. For every whole number $c \ge 0$ we have $c - 1 \le \binom{c}{2}$. The sum over all columns gives $\sum_j c_j \le n + \sum_j \binom{c_j}{2} \le n + \binom{m}{2}$, since each pair of rows occurs in at most one column. For equality, give each pair of rows its own column with exactly these two ones, and put a single one into each of the other $n - \binom{m}{2}$ columns.
:::

::: check chk:zara-opening
1. A matrix with 7 rows and 7 columns has 21 ones and no rectangle. Show that every column has exactly 3 ones.
2. What is $z(3, 10; 2, 2)$?
3. Which graph question does $z(5, 5; 3, 3)$ answer?
:::
