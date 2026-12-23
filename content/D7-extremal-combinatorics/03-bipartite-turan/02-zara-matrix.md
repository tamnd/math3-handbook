---
title: The bound for matrices
---

The count of pairs in a column works for all $s$ and $t$. We count sets of $s$ ones in a column. @fig:zara-double-count shows the case $s = 2$.

::: figure fig:zara-double-count {fig=d7-zara-double-count width=1}
The double count for $s = 2$. (a) A matrix with 4 rows and 5 columns. The columns have 3, 2, 2, 2, 2 ones. (b) The pairs of ones in each column, as arcs between the rows. (c) The pairs of rows, and the number of columns that contain each pair. The totals are $3 + 1 + 1 + 1 + 1 = 7$ in (b) and $2 + 1 + 1 + 1 + 1 + 1 = 7$ in (c). The pair 12 occurs twice, so there is a rectangle in the rows 1 and 2.
:::

::: theorem thm:zara-kst-matrix (Kővári, Sós and Turán)
For all whole numbers $m, n, s, t \ge 1$
$$ z(m, n; s, t) \le (t - 1)^{1/s} \, m \, n^{1 - 1/s} + (s - 1) \, n . $$ {#eq:zara-kst}
:::

This is the matrix form of the **Kővári-Sós-Turán theorem** [@kovari1954]. The proof has two steps. First we count the pairs that consist of a column and $s$ of its ones. Then we use that the sum of $s$-th powers is smallest when all terms are equal.

::: proof
Take a matrix without an $s$ by $t$ block of ones, and let $c_j$ be the number of ones in the column $j$. Count the pairs $(S, j)$ such that $S$ is a set of $s$ rows and the column $j$ has ones in all rows of $S$. The column $j$ is in $\binom{c_j}{s}$ pairs. A set $S$ is in at most $t - 1$ pairs, since $t$ columns would give a block. So
$$ \sum_{j=1}^{n} \binom{c_j}{s} \le (t - 1) \binom{m}{s} \le \frac{(t - 1) \, m^s}{s!} . $$ {#eq:zara-count}
Let $y_j = \max(c_j - s + 1, 0)$. If $c_j \ge s$, then each of the $s$ factors of $c_j (c_j - 1) \cdots (c_j - s + 1)$ is at least $y_j$. If $c_j < s$, then $y_j = 0$. So $\binom{c_j}{s} \ge y_j^s/s!$ in both cases, and @eq:zara-count gives $\sum_j y_j^s \le (t - 1) \, m^s$.

Let $\bar y$ be the mean of the $n$ numbers $y_j$. The function $y \mapsto y^s$ is convex for $y \ge 0$, so $\bar y^s \le \frac{1}{n} \sum_j y_j^s$. Hence
$$ \bar y \le \left( \frac{(t - 1) \, m^s}{n} \right)^{1/s} = (t - 1)^{1/s} \, m \, n^{-1/s} . $$
Finally $c_j \le y_j + s - 1$ for each $j$. So the number of ones is $\sum_j c_j \le n \bar y + (s - 1) n$, and this is at most the right side of @eq:zara-kst.
:::

::: example ex:zara-kst-numbers (How good is the bound?)
For $s = t = 2$ and $m = n$ the bound is $n^{3/2} + n$. For $n = 7$ it is $7 \sqrt 7 + 7 \approx 25.52$, so it allows 25 ones. The truth is 21. The loss comes from the step $\binom{m}{s} \le m^s/s!$ and from the numbers $y_j$. The next section avoids both for $s = 2$.

The two sides of the matrix play different roles. For $m = 3$ and $n = 12$ the bound gives $3 \sqrt{12} + 12 \approx 22.39$, so 22. By $z(3, 12; 2, 2) = z(12, 3; 2, 2)$ we may also use it with 12 rows and 3 columns. This gives $12 \sqrt 3 + 3 \approx 23.78$, so 23. By @prop:zara-wide the exact value is $12 + 3 = 15$.

For $s = 1$ the bound is $(t - 1) m$, and for $t \le n + 1$ it is exact: put $t - 1$ ones into each row.
:::

## What it says for graphs

Let $G$ be a graph with vertices $v_1, \dots, v_n$. Its [[adjacency-matrix|adjacency matrix]] has a one in the row $i$ and the column $j$ if $v_i v_j$ is an edge. The matrix is symmetric, it has zeros on the diagonal, and it has $2 e(G)$ ones.

::: proposition prop:zara-graphs (Graphs and matrices)
Let $n, s, t \ge 1$. Then $2 \operatorname{ex}(n, K_{s,t}) \le z(n, n; s, t)$ and $z(n, n; t, t) \le \operatorname{ex}(2n, K_{t,t})$.
:::

::: proof
Let $G$ be a $K_{s,t}$-free graph with $n$ vertices and the largest number of edges. Suppose that its adjacency matrix has a block of ones in the rows of a set $S$ and the columns of a set $T$, with $\lvert S \rvert = s$ and $\lvert T \rvert = t$. The diagonal is zero, so no index is in both $S$ and $T$. Then the vertices of $S$ and $T$ form a $K_{s,t}$ in $G$, against the choice of $G$. So the matrix has at most $z(n, n; s, t)$ ones. For the second claim, a matrix with $z(n, n; t, t)$ ones and no $t$ by $t$ block is a bipartite graph with $2n$ vertices and no $K_{t,t}$.
:::

With $m = n$ the first inequality and @thm:zara-kst-matrix give exactly the bound of @thm:tur-kst for $\operatorname{ex}(n, K_{s,t})$. In that theorem $s \le t$ is assumed. For a matrix we do not need this, but for a square matrix we may choose which side is called $s$. For fixed $s < t$ and large $n$, the exponent $2 - 1/s$ is better than $2 - 1/t$.

::: example ex:zara-seven-graph (Seven vertices)
For $n = 7$ and $s = t = 2$ the proposition gives $\operatorname{ex}(7, C_4) \le 21/2$, so at most 10. The true value is 9 (@exr:esst-c4-quotient). The adjacency matrix of a graph is a special matrix: it is symmetric and has no ones on the diagonal. @exr:zara-equality-graph shows that a graph reaches the best bound for matrices only for $n = 3$.
:::

Each bipartite graph $H$ with classes of sizes $s \le t$ is a subgraph of $K_{s,t}$. So $\operatorname{ex}(n, H) \le \operatorname{ex}(n, K_{s,t}) \le c \, n^{2 - 1/s}$ with a constant $c$ that depends on $s$ and $t$. By @thm:drch-turan-bipartite the exponent $2 - 1/r$ holds as soon as all vertices of one class have at most $r$ neighbors. For example, the cube graph has classes of size 4, but all degrees are 3, so its exponent is at most $5/3$ and not $7/4$.

::: check chk:zara-matrix
1. What does @thm:zara-kst-matrix give for $z(16, 16; 2, 2)$?
2. In which step of the proof do we use that there is no $s$ by $t$ block?
3. Compare the bounds for $z(100, 100; 2, 3)$ and $z(100, 100; 3, 2)$. Which is smaller? How large is $z(100, 100; 3, 2)$ at most?
:::
