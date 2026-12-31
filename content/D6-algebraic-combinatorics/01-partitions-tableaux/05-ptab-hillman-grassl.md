---
title: Reverse plane partitions
---

Standard tableaux are hard to build: a change of one entry forces changes elsewhere. We loosen the rules now. The entries may be any integers $\geq 0$, and equal entries may stand side by side and one above the other. For these fillings there is a product formula with a proof that shows its factors.

## The generating function

::: definition def:ptab-reverse-plane-partition (Reverse plane partition) {lean="none: Mathlib has no plane partitions"}
A **reverse plane partition** of shape $\lambda$ is a filling $\pi$ of the cells of $\lambda$ with integers $\geq 0$ that increase weakly along each row and down each column. Its size $\lvert \pi \rvert$ is the sum of its entries.
:::

The entries of a [[plane-partition|plane partition]] in D2 decrease weakly in both directions; here they increase, and hence the word "reverse". For the shape $(n)$ a reverse plane partition is a row $0 \leq a_1 \leq \cdots \leq a_n$. Without the zeros it is a partition with at most $n$ parts, written from the smallest part to the largest. So the [[ordinary-generating-function|generating function]] of the sizes is $\prod_{i=1}^n \frac{1}{1 - q^i}$. The numbers $n, n - 1, \dots, 1$ are the hook lengths of the shape $(n)$. This is the first case of the theorem.

::: theorem thm:ptab-hillman-grassl (Hillman and Grassl) {lean="none: Mathlib has no plane partitions; the proof is a long bijection"}
Let $\lambda$ be a partition. In the ring $\mathbb{Z}[\![q]\!]$ of power series

$$
\sum_{\pi} q^{\lvert \pi \rvert} = \prod_{c \in \lambda} \frac{1}{1 - q^{h(c)}} ,
$$ {#eq:ptab-hillman-grassl}

where the sum runs over all reverse plane partitions $\pi$ of shape $\lambda$, and $h(c)$ is the hook length of the cell $c$.
:::

The right side is a product of geometric series. Its coefficient of $q^m$ is the number of ways to choose an integer $m(c) \geq 0$ for each cell $c$ with $\sum_c h(c)\, m(c) = m$. So we need a bijection from the reverse plane partitions to the tables of free numbers $m(c)$, with $\lvert \pi \rvert = \sum_c h(c)\, m(c)$. The plan has four steps:

1. Find a path in $\pi$ that has as many cells as some hook of $\lambda$, and take 1 from each entry on it.
2. Repeat this until all entries are 0, and record the hooks that occur.
3. Reverse one step: from a hook, find the path and add 1 along it.
4. Show that the hooks occur in a fixed order, so the numbers of times $m(c)$ tell the whole story.

## Taking away a path

Let $\pi \neq 0$ be a reverse plane partition of shape $\lambda$. Let $s$ be the first column that is not all 0. The path $p(\pi)$ starts at the lowest cell $(\lambda'_s, s)$ of this column. From a cell $(i, j)$ it goes on by the following rule:

- if $i > 1$ and $\pi(i - 1, j) = \pi(i, j)$, go up to $(i - 1, j)$;
- otherwise go right to $(i, j + 1)$ if this cell lies in $\lambda$, and stop if it does not.

The path ends at the last cell $(r, \lambda_r)$ of some row $r$. We record the cell $(r, s)$ in the row of the end and the column of the start. Since $r \leq \lambda'_s$, it is a cell of $\lambda$. Each step goes up by 1 or right by 1, so the number of cells on the path is $(\lambda'_s - r) + (\lambda_r - s) + 1$. By @eq:ptab-hook this is the hook length $h(r, s)$. The path starts and ends where the hook of $(r, s)$ ends, but it takes another way between.

::: example ex:ptab-paths (Three paths in one filling) {lean="none: a worked example"}
Let $\lambda = (3, 2)$, with the hook lengths $4, 3, 1$ and $2, 1$. Let $\pi$ have the rows $0\,1\,2$ and $1\,2$, so $\lvert \pi \rvert = 6$. @fig:ptab-paths shows the three steps.

1. The first column that is not 0 is $s = 1$. The path is $(2, 1), (2, 2)$ and ends in row 2. We record $(2, 1)$, with $h(2, 1) = 2$. The rows $0\,1\,2$ and $0\,1$ remain.
2. Now $s = 2$. The path starts at $(2, 2)$, goes up to the equal entry in $(1, 2)$, and then right to $(1, 3)$. We record $(1, 2)$, with $h(1, 2) = 3$. The rows $0\,0\,1$ and $0\,0$ remain.
3. The last path is the cell $(1, 3)$. We record $(1, 3)$, with $h(1, 3) = 1$.

The table of free numbers has the rows $0\,1\,1$ and $1\,0$, and $6 = 2 + 3 + 1$.
:::

::: figure fig:ptab-paths {fig=d6-ptab-paths width=1.0}
The bijection of Hillman and Grassl on the filling with the rows $0\,1\,2$ and $1\,2$. In each step the colored path loses 1 in each cell, and the ring marks the recorded cell. The table on the right counts how often each cell was recorded.
:::

::: lemma lem:ptab-remove (Taking away a path) {lean="none: Mathlib has no plane partitions"}
All entries of $\pi$ on the path $p(\pi)$ are positive. If each of them gets smaller by 1, the result is again a reverse plane partition. All its columns before $s$ are 0.
:::

::: proof
The lowest entry of a column is its largest, so the path starts at a positive entry. Along the path the entries stay equal or increase. So all of them are positive. The columns before $s$ do not change.

Suppose that the new filling breaks a rule. Then there are two neighbor cells $x$ and $y$ with $\pi(x) = \pi(y)$, where $x$ is to the left of $y$ or above $y$. The path contains $y$ and does not contain $x$. If $x$ is above $y$, the path goes from $y$ to $x$ by its rule, a contradiction. So $y = (i, j)$ and $x = (i, j - 1)$. Let $v = \pi(x) = \pi(y)$, and let $(t, j)$ with $t \geq i$ be the first cell of the path in column $j$. The path goes up from $(t, j)$ to $(i, j)$, so all entries of column $j$ from row $i$ to row $t$ are $v$. The entries in column $j - 1$ in these rows are at least $\pi(x) = v$, and at most the entries to their right. So they are $v$ too.

If $(t, j)$ is the start of the path, then $j = s$, and column $j - 1$ is 0. But $v > 0$, a contradiction. Otherwise the path came from $(t, j - 1)$. This cell is on the path and $x$ is not, so $t > i$. Then the entry above $(t, j - 1)$ is also $v$, and the path would go up from $(t, j - 1)$ and not right. This is a contradiction again.
:::

So we can repeat the step. The size drops by $h(r, s)$ each time, and after finitely many steps the filling is 0.

```go file=examples/D6/tableaux/tableaux.go region=remove
s := 0
for a[conj[s]-1][s] == 0 { // the first column that is not all 0
    s++
}
i, j := conj[s]-1, s // its lowest cell
for {
    v := a[i][j]
    a[i][j]--
    if i > 0 && a[i-1][j] == v {
        i-- // up to an equal entry
    } else if j+1 < shape[i] {
        j++ // right
    } else {
        break // the end of row i
    }
}
return Cell{i, s}
```

## Putting a path back

Now let $\rho$ be a reverse plane partition of shape $\lambda$ and $(r, s)$ a cell of $\lambda$, such that all columns of $\rho$ before $s$ are 0. The reverse path $p^*(\rho; r, s)$ starts at the last cell $(r, \lambda_r)$ of row $r$. From a cell $(i, j)$ it goes down to $(i + 1, j)$ if this cell lies in $\lambda$ and $\rho(i + 1, j) = \rho(i, j)$. Otherwise it goes left to $(i, j - 1)$ if $j > s$, and it stops if $j = s$. We say that $(r, s)$ is allowed for $\rho$ if the reverse path stops at the lowest cell of column $s$.

::: lemma lem:ptab-insert (The two steps are inverse) {lean="none: Mathlib has no plane partitions"}

1. Let $(r, s)$ be allowed for $\rho$, and let $\pi$ arise from $\rho$ by adding 1 to each entry on $p^*(\rho; r, s)$. Then $\pi$ is a reverse plane partition, and the removal step for $\pi$ takes away the same path and records $(r, s)$.
2. Let the removal step turn $\pi$ into $\rho$ and record $(r, s)$. Then $(r, s)$ is allowed for $\rho$, and $p^*(\rho; r, s)$ is the path $p(\pi)$.
:::

::: proof
*Part 1, the filling.* Suppose that $\pi$ breaks a rule. Then there are neighbor cells $x$ and $y$ with $\rho(x) = \rho(y)$, where $x$ is to the left of $y$ or above $y$. The reverse path contains $x$ and does not contain $y$. If $y$ is below $x$, the reverse path goes from $x$ to $y$, a contradiction. So $x = (i, j)$ and $y = (i, j + 1)$. Let $(t, j)$ with $t \leq i$ be the first cell of the reverse path in column $j$. The entries of column $j$ from row $t$ to row $i$ are all equal to $\rho(x)$.

If $(t, j)$ is the start of the reverse path, then $j = \lambda_t \geq \lambda_i$, so $y$ is not a cell of $\lambda$. Otherwise the reverse path came from $(t, j + 1)$ by a step to the left, and $t < i$ because $y$ is not on it. The cell $(t + 1, j + 1)$ lies in $\lambda$, because $y$ does. So by the rule $\rho(t + 1, j + 1) > \rho(t, j + 1)$. This gives

$$ \rho(y) \geq \rho(t + 1, j + 1) > \rho(t, j + 1) \geq \rho(t, j) = \rho(x) , $$

a contradiction.

*Part 1, the path.* Column $s$ is the first column of $\pi$ that is not 0, so $p(\pi)$ starts at the lowest cell of column $s$. There the reverse path stops. Follow the reverse path backward from this cell. Suppose that it came to a cell $x$ from the cell above. Then the two entries are equal in $\rho$ and in $\pi$, and $p(\pi)$ goes up. Suppose that it came to $x$ from the right, or that $x$ is its first cell. Then the cell above $x$, if there is one, is not on the reverse path. Its entry is at most $\rho(x) = \pi(x) - 1$, so $p(\pi)$ does not go up. It goes right, or it stops at the end of row $r$. So the two paths have the same cells, and the step records $(r, s)$.

*Part 2.* Follow $p(\pi)$ backward from its end $(r, \lambda_r)$. Suppose that it came to a cell $x$ from below. Then the two entries are equal in $\pi$ and in $\rho$, and the reverse path goes down. Suppose that it came to $x$ from the left, or that $x$ is its start. Then the cell below $x$, if there is one, is not on $p(\pi)$. Its entry in $\rho$ is at least $\pi(x) = \rho(x) + 1$, so the reverse path does not go down. It goes left, or it stops at the start of $p(\pi)$. That is the lowest cell of column $s$.
:::

## The order of the hooks

One question is left. A table of numbers $m(c)$ says how often to use each cell, but not in which order. The next lemma shows that there is only one possible order, and that it always works. It compares two paths that follow each other. @fig:ptab-paths shows the pattern: the recorded cells move to the right, and inside one column they move up.

::: lemma lem:ptab-order (Two paths in a row) {lean="none: Mathlib has no plane partitions"}

1. Let two removal steps that follow each other record $(r, s)$ and then $(r', s')$. Then $s' > s$, or $s' = s$ and $r' \leq r$.
2. Let $(r, s)$ be allowed for $\rho$, and let $\pi$ arise from $\rho$ by adding 1 along the reverse path. If $r' \geq r$ and $(r', s)$ is a cell of $\lambda$, then $(r', s)$ is allowed for $\pi$.
:::

::: proof
*Part 1.* The columns before $s$ stay 0, so $s' \geq s$. Let $s' = s$. We write $p$ and $p'$ for the two paths and compare them column by column. In a column $j$ of $p$, let $b(j)$ be the row of its lowest cell and $a(j)$ the row of its highest cell. We use $b'(j)$ and $a'(j)$ for $p'$. We claim that $p'$ meets each column $j$ of $p$, with $b'(j) \leq b(j)$ and $a'(j) \leq a(j)$.

For $j = s$ both paths start at the lowest cell, so $b'(s) = b(s)$. Now let $b'(j) \leq b(j)$. After the first step, the entries of column $j$ in the rows $a(j), \dots, b(j)$ are still equal to each other. If $b'(j) > a(j)$, then $p'$ goes up through these equal entries at least to row $a(j)$. If $b'(j) \leq a(j)$, there is nothing to show. So $a'(j) \leq a(j)$ in both cases. If $p$ goes on to column $j + 1$, then $\lambda_{a'(j)} \geq \lambda_{a(j)} \geq j + 1$. So $p'$ goes on too, and $b'(j + 1) = a'(j) \leq a(j) = b(j + 1)$. This proves the claim. In the last column of $p$ it gives $r' \leq a'(\lambda_r) \leq a(\lambda_r) = r$.

*Part 2.* Let $p$ be the reverse path of $(r, s)$ in $\rho$, and $p'$ the reverse path of $(r', s)$ in $\pi$. Again $a(j)$ and $b(j)$ are the highest and the lowest row of $p$ in column $j$. We claim that $b'(j) \geq b(j)$ in each column $j$ of $p'$. Then $b'(s) \geq b(s) = \lambda'_s$, so $p'$ stops at the lowest cell of column $s$.

First we show $a'(j) \geq a(j)$ for the first column $j = \lambda_{r'}$ of $p'$, where $a'(j) = r'$. Since $r' \geq r$, we have $j \leq \lambda_r$, and $p$ meets column $j$. If $j = \lambda_r$, then $a(j) = r \leq r'$. If $j < \lambda_r$, then $p$ came to $(a(j), j)$ from the right. So row $a(j)$ has more than $j = \lambda_{r'}$ cells, and $a(j) < r'$.

Now let $a'(j) \geq a(j)$ in a column $j$ of $p'$. The entries of $\pi$ in column $j$ in the rows $a(j), \dots, b(j)$ are equal to each other. If $a'(j) < b(j)$, then $p'$ goes down through them at least to row $b(j)$. So $b'(j) \geq b(j)$ in all cases. If $j > s$, then $a'(j - 1) = b'(j) \geq b(j) = a(j - 1)$, and we go on with column $j - 1$.
:::

We can now prove @thm:ptab-hillman-grassl.

::: proof
For a reverse plane partition $\pi$ let $m_\pi(c)$ be the number of removal steps that record the cell $c$. Each step lowers the size by the hook length of its cell, so $\lvert \pi \rvert = \sum_c h(c)\, m_\pi(c)$. We show that $\pi \mapsto m_\pi$ is a bijection onto the set of all tables $m$ of integers $m(c) \geq 0$, one for each cell of $\lambda$.

Order the cells by columns from left to right, and inside a column from the bottom to the top. By part 1 of @lem:ptab-order the steps record the cells in this order, with repetitions side by side. So the table $m_\pi$ gives the whole list of recorded cells.

*One to one.* From the list we get $\pi$ back. Start with the filling 0 and go through the list from the end to the beginning. By part 2 of @lem:ptab-insert each removal step is undone by adding 1 along the reverse path of its cell. So $\pi$ is determined by $m_\pi$.

*Onto.* Let a table $m$ be given. List the cells in the order above, each cell $c$ repeated $m(c)$ times. Start with 0, go through the list from the end to the beginning, and add 1 along the reverse path each time. We must show that each cell $(r, s)$ is allowed when its turn comes. The cells before it had columns $\geq s$, so the columns before $s$ are 0. If $(r, s)$ is the first cell of column $s$ in this process, column $s$ is also 0. Then the reverse path, once it is in column $s$, goes down to the lowest cell. If not, the cell before it in the process was $(r_0, s)$ with $r_0 \leq r$, and it was allowed. By part 2 of @lem:ptab-order the cell $(r, s)$ is allowed too. By part 1 of @lem:ptab-insert the removal steps of the final filling $\pi$ record the cells of the list in its order. So $m_\pi = m$.

The bijection gives

$$ \sum_\pi q^{\lvert \pi \rvert} = \sum_m q^{\sum_c h(c)\, m(c)} = \prod_{c \in \lambda} \sum_{k \geq 0} q^{h(c)\, k} = \prod_{c \in \lambda} \frac{1}{1 - q^{h(c)}} . $$
:::

This bijection is the **Hillman-Grassl correspondence**. For the shape $(3, 2)$ the theorem says

$$ \sum_\pi q^{\lvert \pi \rvert} = \frac{1}{(1 - q)^2 (1 - q^2)(1 - q^3)(1 - q^4)} = 1 + 2q + 4q^2 + \cdots . $$

The two fillings of size 1 have their 1 in one of the two corners $(1, 3)$ and $(2, 2)$.

::: check chk:ptab-hillman-grassl
1. Carry out the bijection for the shape $(2, 2)$ and the filling with the rows $0\,1$ and $1\,1$.
2. List the four reverse plane partitions of shape $(3, 2)$ and size 2.
3. In which step of the proof of @lem:ptab-remove does it matter that the path starts in the first column that is not 0?
:::
