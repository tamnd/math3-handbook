---
title: Partitions in a box
---

D1 Chapter 3 drew the words of $W(n, k)$ as lattice paths, and D1 Chapter 7 drew partitions as Ferrers diagrams. This section puts the two pictures together. The inversions of a word become the cells of a Ferrers diagram, and a Gaussian binomial coefficient counts the partitions that fit in a rectangle.

## Words, paths and diagrams

Read a word $u \in W(n, k)$ from left to right and draw a [lattice path]{.idx} from $(0, 0)$: a 1 is a step E, to the right, and a 0 is a step N, up. The path ends at $(k, n - k)$. It stays in the rectangle with the corners $(0, 0)$ and $(k, n - k)$, which has $n - k$ rows and $k$ columns of unit cells. We call this rectangle the box.

The path cuts the box into two parts. Look at the cells above the path. In the column of the $j$-th step E, the cells above the path are those above the height of that step, and the height is the number of zeros before that 1. So the column has one cell above the path for each 0 after the 1, and the number of cells above the path is the number of pairs of a 1 before a 0:
$$ \#\{\text{cells above the path of } u\} = \operatorname{inv}(u) . $$ {#eq:qan-area}
@fig:qan-box-paths shows the word $u = 010011010$ with 9 inversions and the 9 cells above its path.

::: figure fig:qan-box-paths {fig=d2-qan-box-paths width=1.0}
(a) The word $u = 010011010$ as a path in a box with 5 rows and 4 columns. The 9 cells above the path are coloured; their rows have $4, 3, 1, 1$ cells from the top. (b) The paths to the corner, sorted by their last step, which is coloured. A last step E leaves a path in a box with one column less. A last step N puts the whole top row above the path, which gives the factor $q^k$ in @eq:qan-pascal-1.
:::

Read the cells above the path row by row from the top. A row of the box at a greater height lies above more of the path, so the rows of cells above the path grow from the bottom to the top. Each row starts at the left edge of the box. So the cells form the Ferrers diagram of a partition $\lambda$ in the upper left corner, with the longest row on top. The partition has at most $n - k$ parts, one for each row, and each part is at most $k$, the width of the box. We say that $\lambda$ [fits in the box]{.idx} $a \times b$ when it has at most $a$ parts and each part is at most $b$.

Conversely, a partition $\lambda$ that fits in the box $(n - k) \times k$ has a unique path along the lower right edge of its diagram, from $(0, 0)$ to $(k, n - k)$. So words, paths and partitions in the box are three views of one family.

::: theorem thm:qan-partitions-in-box (Partitions in a box) {lean="none: needs the bijection of partitions in a box with words; long"}
For integers $a, b \ge 0$,
$$ \sum_{\lambda \text{ fits in the box } a \times b} q^{|\lambda|} = \binom{a + b}{a}_q , $$ {#eq:qan-box}
where $|\lambda|$ is the sum of the parts of $\lambda$. So the coefficient of $q^m$ in $\binom{a + b}{a}_q$ is the number of partitions of $m$ into at most $a$ parts, each at most $b$.
:::

::: proof
Take $n = a + b$ and $k = b$. The map from a word to the partition above its path is a bijection from $W(n, k)$ to the partitions that fit in the box $a \times b$, and by @eq:qan-area it takes $\operatorname{inv}(u)$ to $|\lambda|$. So the left side of @eq:qan-box equals the left side of @eq:qan-words, which is $\binom{a + b}{b}_q = \binom{a + b}{a}_q$.
:::

The symmetries of the box give the symmetries of @prop:qan-symmetry again. Conjugation of partitions, @def:conjugate-partition, reflects the diagram in its diagonal and maps the box $a \times b$ to the box $b \times a$. The complement of the diagram in the box, turned by a half turn, is the diagram of another partition in the box, with $ab - |\lambda|$ cells.

## The last step and the size of the box

The proof of @thm:qan-pascal sorted the words by their last letter. In the box, the last letter is the last step of the path, as in @fig:qan-box-paths (b). A last step E means that the last column holds no cell above the path, so $\lambda$ fits in a box with one column less. A last step N means that the top row is full, so $\lambda$ has a first part equal to $k$, and removing that row leaves a partition in a box with one row less.

Let the width $b$ of the box grow. A partition of $m$ with at most $a$ parts fits in the box $a \times b$ once $b \ge m$. So for each $m$ the coefficient of $q^m$ in $\binom{a + b}{a}_q$ is the number of partitions of $m$ into at most $a$ parts, once $b \ge m$. By conjugation this is also the number of partitions of $m$ with parts at most $a$, and D1 counted these by the product @eq:gf-partitions-at-most. This proves the next corollary.

::: corollary cor:qan-box-limit (The box without a right side) {lean="none: rests on thm:qan-partitions-in-box"}
For each $a \ge 0$, as formal power series in $q$,
$$ \lim_{b \to \infty} \binom{a + b}{a}_q = \sum_{\lambda \text{ has at most } a \text{ parts}} q^{|\lambda|} = \frac{1}{(1 - q)(1 - q^2) \cdots (1 - q^a)} . $$ {#eq:qan-box-limit}
The limit means that for each $m$ the coefficient of $q^m$ is the same for all $b \ge m$.
:::

## The q-Vandermonde identity

Vandermonde's identity (@thm:vandermonde) chooses $k$ elements from a set of $m + n$ by choosing $j$ from the first $m$ and $k - j$ from the last $n$. Its $q$-analogue cuts a word after its $m$-th letter.

::: theorem thm:qan-q-vandermonde (The q-Vandermonde identity)
For integers $m, n, k \ge 0$,
$$ \binom{m + n}{k}_q = \sum_{j} q^{j (n - k + j)} \binom{m}{j}_q \binom{n}{k - j}_q . $$ {#eq:qan-q-vandermonde}
The sum is over the $j$ with $0 \le j \le m$ and $0 \le k - j \le n$.
:::

::: proof
Let $u \in W(m + n, k)$, and cut it into the first part $u'$ of length $m$ and the second part $u''$ of length $n$. If $u'$ has $j$ ones, then $u' \in W(m, j)$ and $u'' \in W(n, k - j)$, and each such pair of words gives one $u$. An inversion of $u$ is a 1 before a 0. Both letters lie in $u'$, or both lie in $u''$, or the 1 lies in $u'$ and the 0 in $u''$. There are $j$ ones in $u'$ and $n - (k - j)$ zeros in $u''$, so
$$ \operatorname{inv}(u) = \operatorname{inv}(u') + \operatorname{inv}(u'') + j (n - k + j) . $$
Sum $q^{\operatorname{inv}(u)}$ over the words with a given $j$. By @thm:qan-inversions-of-words this gives the term $j$ of the right side of @eq:qan-q-vandermonde. Add the terms over $j$.
:::

::: lean thm:qan-q-vandermonde
:::

In the box, the cut is a diagonal line. The path of $u$ crosses the line $x + y = m$ at the point $(j, m - j)$ after $m$ steps. @fig:qan-q-vandermonde shows the three parts of the cells above the path. The cells above the first part of the path form a partition in a box $(m - j) \times j$, and those above the second part form a partition in a box $(n - k + j) \times (k - j)$. Between them lies a rectangle of $j$ columns and $n - k + j$ rows, all above the path. Its $j (n - k + j)$ cells give the power of $q$.

::: figure fig:qan-q-vandermonde {fig=d2-qan-q-vandermonde width=0.6}
The word $01001010$ with $m = n = 4$ and $k = 3$. The path crosses the dashed line $x + y = 4$ at $(1, 3)$, so $j = 1$. The dark rectangle of $1 \times 2$ cells lies above the path in any case. The light cells above the two parts of the path count $\operatorname{inv}(0100) = 2$ and $\operatorname{inv}(1010) = 3$.
:::

At $q = 1$, @eq:qan-q-vandermonde becomes Vandermonde's identity. The power of $q$ depends on the order of the two parts. If you cut the word into a last part of length $m$ and a first part of length $n$, you get the same sum with $q^{(m - j)(k - j)}$ in place of $q^{j (n - k + j)}$ (@exr:qan-vandermonde-proof).

::: check chk:qan-partitions-in-box
1. Draw the path of the word $1100101$ and find the partition above it. Check that its size is the number of inversions.
2. List the partitions that fit in the box $2 \times 3$ and compare with $\binom{5}{2}_q$.
3. Check @eq:qan-q-vandermonde for $m = n = 2$ and $k = 2$.
:::
