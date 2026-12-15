---
title: A bound and an example
---

A problem that asks for the largest number with some property has two halves. Suppose the answer is $N$. The bound shows that no object has more than $N$. The example is one object with exactly $N$. Neither half is enough without the other. A bound without an example may be too generous, and an example without a bound may be too small. The two halves often use different ideas, and an attempt can fail in either of them.

## Kings on a chessboard

::: example ex:cons-kings (Kings that do not attack)
A king attacks the eight cells around its own cell. How many kings can we put on an $8 \times 8$ board so that no king attacks another?

*The bound.* Cut the board into 16 blocks of $2 \times 2$ cells. Any two cells of one block touch, at a side or at a corner, so each block holds at most one king. So at most 16 kings fit.

*The example.* Put a king on each cell whose row and column are both odd, counting from 1. Two such cells differ by at least 2 in a row or in a column, so no two of these 16 kings attack each other.

The answer is 16. The bound and the example meet, and the blocks of the bound show what an example must look like: one king in each block.
:::

The example above was easy to guess. Most olympiad examples are not. A good method is to look at the bound and ask when it is exact. Each step of the bound that can lose something tells us what a good example must satisfy. Here no block may be empty.

## The rooks of 2014

A placement of $n$ rooks on an $n \times n$ board is peaceful when each row and each column holds exactly one rook. We number the rows from top to bottom and the columns from left to right.

::: proposition prop:cons-rooks (IMO 2014, Problem 2)
Let $n \ge 2$ be an integer. Consider an $n \times n$ chessboard consisting of $n^2$ unit squares. A configuration of $n$ rooks on this board is peaceful if every row and every column contains exactly one rook. Find the greatest positive integer $k$ such that, for each peaceful configuration of $n$ rooks, there is a $k \times k$ square which does not contain a rook on any of its $k^2$ unit squares.

This is Problem 2 of the olympiad held in Cape Town [@imo2014]. The answer is $k = \lfloor \sqrt{n - 1} \rfloor$.
:::

Before the proof we look at small cases. For $n = 2$ and $n = 3$ the answer is 1, and an empty cell always exists. For $n = 4$ the answer is 1 as well, so some placement of 4 rooks leaves no empty $2 \times 2$ square. For $n = 5$ the answer becomes 2. The jumps come at $n = 2, 5, 10, 17, \dots$, one more than the squares. So the answer is $k$ exactly when $k^2 + 1 \le n \le (k + 1)^2$.

::: proof
Let $k = \lfloor \sqrt{n - 1} \rfloor$, so $k \ge 1$, $k^2 \le n - 1$ and $(k + 1)^2 \ge n$.

*The bound: every peaceful placement leaves an empty $k \times k$ square.* Let the rook of column 1 stand in row $r$. Choose $k$ consecutive rows that contain row $r$. This is possible, since $k \le n$. These rows hold $k$ rooks. One of them is in column 1, and the other $k - 1$ rooks are in other columns. As $k^2 + 1 \le n$, the columns $2, 3, \dots, k^2 + 1$ exist. They form $k$ blocks of $k$ consecutive columns. The $k - 1$ rooks meet at most $k - 1$ of the blocks. So one block holds no rook in the chosen rows, and the chosen rows and this block form an empty $k \times k$ square. @fig:cons-opening shows this on the left.

*The example: some peaceful placement leaves no empty $(k + 1) \times (k + 1)$ square.* Write $m = k + 1$, so $m^2 \ge n$. First let $n = m^2$, and number the rows and columns from 0 to $m^2 - 1$ for this step. Each row has the form $im + j$ with $0 \le i, j \le m - 1$. Put the rook of row $im + j$ in column $jm + i$. The map from $(i, j)$ to $(j, i)$ is a bijection, so each column holds one rook.

Take $m$ consecutive rows. They are the rows $im + j$ for $j = j_0, \dots, m - 1$, followed by the rows $(i + 1)m + j$ for $j = 0, \dots, j_0 - 1$, for some $i$ and $j_0$. The rooks of these rows stand in the columns

$$
i + 1, \ m + i + 1, \ \dots, \ (j_0 - 1)m + i + 1, \quad j_0 m + i, \ \dots, \ (m - 1)m + i.
$$

Neighbours in this list differ by $m$ or by $m - 1$. The first column is at most $m - 1$. If $j_0 = 0$, it is $i \le m - 1$. If $j_0 \ge 1$, then the row $(i + 1)m$ exists, so $i \le m - 2$ and $i + 1 \le m - 1$. The last column is $(m - 1)m + i \ge m^2 - m$. Now take $m$ consecutive columns $c, c + 1, \dots, c + m - 1$ with $0 \le c \le m^2 - m$. The first rook column is at most $c + m - 1$ and the last is at least $c$. So if no rook column lay among these $m$ columns, two neighbours in the list would differ by more than $m$. This is impossible. So every $m \times m$ square holds a rook.

Now let $n < m^2$. Keep the top left $n \times n$ corner of the board for $m^2$, with its rooks. Some rows of the corner lose their rook, and so do some columns. The rooks of the corner number $n$ minus the number of empty rows, and also $n$ minus the number of empty columns. So the corner has as many empty rows as empty columns. Pair them up, and put a new rook at the crossing of each pair. The result is a peaceful placement of $n$ rooks. Each $m \times m$ square of it is an $m \times m$ square of the large board, and it holds a rook of the large board, which we kept. Here we need $m \le n$, which holds since $m - 1 = k \ge 1$ and $n > (m - 1)^2 \ge m - 1$.
:::

The right side of @fig:cons-opening shows the example for $m = 3$. The rooks climb in steps of three columns, and each group of three rows meets each block of three columns. The bound told us what to aim for: the $k$ blocks of the bound may never all be empty, so the rooks of any $m$ consecutive rows must be spread out.

The case $n = m^2$ also shows how to find an example. The proof of the bound used $k$ consecutive rows and blocks of $k$ columns. In an example where the bound is exact, every set of $m$ consecutive rows must meet every block of $m$ consecutive columns. Rows and columns play the same part, which suggests the swap of $i$ and $j$.

::: check chk:cons-bound-and-example
1. Show that 16 kings on an $8 \times 8$ board, no two attacking, must use each of the 16 blocks of @ex:cons-kings once.
2. What is $\lfloor \sqrt{n - 1} \rfloor$ for $n = 9$, $10$ and $17$?
3. For $m = 2$, write down the rook of each of the rows $0, 1, 2, 3$ in the example, and check that each $2 \times 2$ square holds a rook.
4. Where does the proof of the bound use $k^2 \le n - 1$ and not only $k^2 \le n$?
:::
