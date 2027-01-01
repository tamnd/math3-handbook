---
title: Row insertion
---

This section states the rule of the game exactly and proves its two basic properties. The cards become letters, which are positive integers, and the table becomes a semistandard tableau (@def:lgv-semistandard-tableau). We write $(i, j)$ for the cell in row $i$ and column $j$, and $T(i, j)$ for the entry of $T$ in this cell. A *corner* of a tableau is a cell with no cell of the tableau to its right and no cell below it. If we remove a corner from a diagram of a partition, the rest is again the diagram of a partition.

## The rule

::: definition def:rskc-row-insertion (Row insertion) {lean="none: Mathlib has SemistandardYoungTableau but no insertion into it"}
Let $T$ be a semistandard tableau with positive integer entries, and let $x$ be a positive integer. The **row insertion** of $x$ into $T$ makes a new tableau $T \leftarrow x$ in steps $r = 1, 2, \dots$. Step $r$ starts with a letter $x_r$, where $x_1 = x$.

1. If no entry of row $r$ is greater than $x_r$, put $x_r$ into a new cell at the end of row $r$ and stop. If row $r$ is empty, this new cell is $(r, 1)$.
2. Otherwise let $T(r, c_r)$ be the leftmost entry of row $r$ that is greater than $x_r$. Put $x_r$ into the cell $(r, c_r)$ in its place, let $x_{r+1} = T(r, c_r)$, and go to step $r + 1$.

The cells $(r, c_r)$ of the steps, with the new cell last, form the *bumping path* of $x$. The new cell is the last cell of the path. We say that $x_r$ *bumps* $x_{r+1}$ out of row $r$.
:::

The procedure stops, because each step goes down one row and a new row at the bottom is empty. So $T \leftarrow x$ has one cell more than $T$, and its entries are those of $T$ together with $x$. In the game of @sec:rskc-opening, the rows after the $k$-th card are $(\cdots((\varnothing \leftarrow w_1) \leftarrow w_2) \cdots) \leftarrow w_k$, where $w_1 w_2 \cdots$ is the sequence of cards.

Take the tableau $T$ with the rows $1\,1\,3\,3\,5 \mid 2\,4\,4\,6 \mid 5\,6$ and insert $x = 2$. In row $1$ the leftmost entry greater than $2$ is the $3$ in column $3$. The $2$ takes its place, and $3$ goes to row $2$. There the leftmost entry greater than $3$ is the $4$ in column $2$, so $3$ takes its place and $4$ goes to row $3$. In row $3$ the entry $5$ in column $1$ is greater than $4$, so $4$ takes its place. Then $5$ starts a new row $4$. So $T \leftarrow 2$ has the rows $1\,1\,2\,3\,5 \mid 2\,3\,4\,6 \mid 4\,6 \mid 5$. The bumping path is $(1, 3), (2, 2), (3, 1), (4, 1)$, and it moves weakly to the left as it goes down.

In a row that increases weakly, the entries greater than $x$ form a final segment of the row. So the leftmost one can be found by binary search. Our program in `examples/D6/rsk` does so with `sort.Search`. The same loop also does the dual insertion of @sec:rskc-dual, where the test is $\ge$ in place of $>$.

```go file=examples/D6/rsk/rsk.go region=row-insert
for r := 0; ; r++ {
    if r == len(u) {
        return append(u, []int{x}), r, 0
    }
    row := u[r]
    c := sort.Search(len(row), func(k int) bool {
        if dual {
            return row[k] >= x
        }
        return row[k] > x
    })
    if c == len(row) {
        u[r] = append(row, x)
        return u, r, c
    }
    row[c], x = x, row[c]
}
```

## The result is a tableau, and the step can be undone

The reverse of one step is as follows. Suppose that a letter $z$ comes up from row $r + 1$ into row $r$. Then $z$ takes the place of the rightmost entry of row $r$ that is less than $z$. That entry goes up to row $r - 1$. The letter that leaves row $1$ is the result. For the proof, *reverse bumping* from a corner $c = (s, d)$ of a semistandard tableau $U$ means the following. Remove the cell $c$ and let $y_s = U(s, d)$. For $r = s - 1, s - 2, \dots, 1$, let $y_r$ be the rightmost entry of row $r$ that is less than $y_{r+1}$, and put $y_{r+1}$ in its place. The output is the new tableau and the letter $y_1$.

::: proposition prop:rskc-insertion (Row insertion gives a tableau and can be undone) {lean="none: Mathlib has no row insertion"}
Let $T$ be a semistandard tableau of shape $\lambda$, and let $x$ be a positive integer.

1. The bumping path $(1, c_1), (2, c_2), \dots, (s, c_s)$ of $x$ moves weakly to the left: $c_1 \ge c_2 \ge \dots \ge c_s$.
2. $T \leftarrow x$ is a semistandard tableau. Its shape is $\lambda$ with one more cell, and the new cell $(s, c_s)$ is a corner of $T \leftarrow x$.
3. The map $(T, x) \mapsto (T \leftarrow x, c)$, with $c$ the new cell, is a bijection. Its domain is the set of pairs of a semistandard tableau and a positive integer. Its image is the set of pairs of a semistandard tableau with at least one cell and a corner of it. The inverse map is reverse bumping.
:::

::: proof
Part 1. Let $1 \le r < s$. Step $r$ bumps $x_{r+1} = T(r, c_r)$ into row $r + 1$. If $T$ has the cell $(r + 1, c_r)$, its entry is greater than $T(r, c_r) = x_{r+1}$, because the columns of $T$ increase strictly. So the leftmost entry of row $r + 1$ that is greater than $x_{r+1}$ is in a column $c_{r+1} \le c_r$. If $T$ does not have the cell $(r + 1, c_r)$, row $r + 1$ has fewer than $c_r$ cells. Then $c_{r+1} \le c_r$ in both cases of step $r + 1$.

Part 2. Each row increases weakly after its step. If $x_r$ goes to the end of the row, no entry of the row is greater than $x_r$. Otherwise $T(r, c_r)$ is the leftmost entry greater than $x_r$. So the entry to the left of $(r, c_r)$ is at most $x_r$, and the entries to the right are at least $T(r, c_r) > x_r$.

The shape is a partition. The new cell $(s, c_s)$ ends row $s$. If $s > 1$, part 1 gives $c_s \le c_{s-1}$, and $c_{s-1}$ is at most the length of row $s - 1$. So the cell $(s - 1, c_s)$ exists. Row $s + 1$ of $T$ is shorter than $c_s$, since row $s$ of $T$ has $c_s - 1$ cells. So the new cell is a corner.

The columns increase strictly. Only the cells of the path change, and each new entry is less than the old one or fills a new cell. Fix $r \le s$ and look at the cell $(r, c_r)$, which now holds $x_r$. First look above it, at row $r - 1$ with $r \ge 2$. If $c_{r-1} = c_r$, the entry above is now $x_{r-1}$, and $x_{r-1} < T(r - 1, c_{r-1}) = x_r$. If $c_{r-1} > c_r$, the entry above is still $T(r - 1, c_r)$. It lies left of the leftmost entry greater than $x_{r-1}$, so $T(r - 1, c_r) \le x_{r-1} < x_r$. Now let $r < s$ and look below, at the cell $(r + 1, c_r)$ if it exists. Its old entry is greater than $T(r, c_r) = x_{r+1} > x_r$. If the path goes through this cell, its new entry is $x_{r+1} > x_r$. So in both cases the entry below is greater than $x_r$. For $r = s$ no cell lies below.

Part 3. First, reverse bumping is defined on each pair $(U, c)$. Suppose that $y_{r+1}$ comes from the cell $(r + 1, d_{r+1})$. Then $U(r, d_{r+1}) < y_{r+1}$, because the columns of $U$ increase strictly. So row $r$ has an entry less than $y_{r+1}$, and the rightmost one is in a column $d_r \ge d_{r+1}$. The reverse path moves weakly to the right as it goes up.

Next, reverse bumping undoes insertion. Let $U = T \leftarrow x$ and $1 \le r < s$. In row $r$ of $U$, the entries left of $c_r$ are at most $x_r$, and $U(r, c_r) = x_r$. Both are less than $x_{r+1}$. The entries right of $c_r$ are entries of $T$ that are at least $T(r, c_r) = x_{r+1}$. So the rightmost entry of row $r$ that is less than $x_{r+1}$ is $x_r$ in the cell $(r, c_r)$. Reverse bumping from $(s, c_s)$ starts with $y_s = x_s$. By induction from $r = s - 1$ down to $r = 1$, it finds $y_r = x_r$ and puts back $T(r, c_r)$. So it ends with the letter $x_1 = x$ and the tableau $T$.

Last, insertion undoes reverse bumping. Let $(U, c)$ be given with $c = (s, d_s)$, and let $T$ and $y_1$ be the output. The shape of $T$ is a partition, since $c$ is a corner. The rows of $T$ increase weakly. Here $y_{r+1}$ replaces $y_r$. The entry to its left is at most $y_r < y_{r+1}$, and the entry to its right is at least $y_{r+1}$ by the choice of $y_r$. The columns of $T$ increase strictly. Below the cell $(r, d_r)$, which now holds $y_{r+1}$, there are two cases. If $d_{r+1} = d_r$, the entry below is now $y_{r+2}$, or the cell is gone when $r + 1 = s$, and $y_{r+2} > y_{r+1}$. If $d_{r+1} < d_r$, the entry below is the old $U(r + 1, d_r)$, right of $d_{r+1}$, so it is at least $y_{r+2} > y_{r+1}$. For $r + 1 = s$ there is no cell $(s, d_r)$ with $d_r > d_s$, since $c$ ends its row. Above the cell $(r, d_r)$ there are two cases too. If $d_{r-1} = d_r$, the entry above is now $y_r < y_{r+1}$. If $d_{r-1} > d_r$, it is $U(r - 1, d_r) < U(r, d_r) = y_r < y_{r+1}$. So $T$ is semistandard. Now insert $y_1$ into $T$. Let $r < s$. In row $r$ of $T$, the entries left of $d_r$ are at most $y_r$, and the entry in column $d_r$ is $y_{r+1} > y_r$. The entries right of $d_r$ are at least $y_{r+1}$. So $y_r$ bumps $y_{r+1}$ from the cell $(r, d_r)$ and row $r$ of $U$ comes back. No entry of row $s$ of $T$ is greater than $y_s$. So $y_s$ goes to the end of row $s$, into the cell $c$. Hence $T \leftarrow y_1 = U$ with the new cell $c$.
:::

In the opening game the rows after the last card are $1\,1\,2\,6 \mid 3\,4\,5\,9$, and the last card created the corner $(2, 4)$. Reverse bumping takes $9$ out of this cell. The rightmost entry of row $1$ that is less than $9$ is $6$. So $9$ takes its place, and $6$ leaves the tableau. This is the computation at the end of @sec:rskc-opening.

## Two letters in a row

What happens when we insert two letters, one after the other? Their new cells lie in a fixed position relative to each other, and the position depends only on the order of the two letters. @fig:rskc-bumping shows both cases for the tableau $T$ of the example above.

::: figure fig:rskc-bumping {fig=d6-rskc-bumping width=0.97}
Two bumping paths in the tableau with the rows $1\,1\,3\,3\,5 \mid 2\,4\,4\,6 \mid 5\,6$. Left, with the title $x = 2,\ y = 3$: the dark cells are the path of $x$, and it ends in the new cell $c$ in row $4$. The light cells are the path of $y$. It stays strictly to the right and ends in the new cell $c'$ in row $3$. Right, with the title $x = 3,\ y = 2$: the path of $x$ ends in $c$ in row $3$. The path of $y$ stays weakly to the left and ends in $c'$ in row $4$. Both cases give the same final tableau.
:::

::: lemma lem:rskc-row-bumping (The row bumping lemma) {lean="none: Mathlib has no row insertion"}
Let $T$ be a semistandard tableau and let $x$ and $y$ be positive integers. Let $c = (r, j)$ be the new cell of $T \leftarrow x$, and let $c' = (r', j')$ be the new cell of $(T \leftarrow x) \leftarrow y$.

1. If $x \le y$, then $j' > j$ and $r' \le r$: the cell $c'$ lies strictly to the right of $c$ and weakly above it.
2. If $x > y$, then $r' > r$ and $j' \le j$: the cell $c'$ lies strictly below $c$ and weakly to the left of it.
:::

::: proof
Let $x_1 = x, x_2, \dots$ be the letters of the insertion of $x$, and let $(k, c_k)$ be its path, so that $c_r = j$. Let $U = T \leftarrow x$. Let $y_1 = y, y_2, \dots$ be the letters of the insertion of $y$ into $U$, and let $(k, e_k)$ be its path. In row $k \le r$ of $U$, the entries in the columns $1, \dots, c_k$ are at most $x_k$. Those left of $c_k$ are at most $x_k$ by the choice of $c_k$, and $U(k, c_k) = x_k$.

Part 1. We show that $y_k \ge x_k$ and $e_k > c_k$ for each row $k \le r$ that the path of $y$ reaches. For $k = 1$, $y_1 \ge x_1$. Suppose that $y_k \ge x_k$ with $k \le r$. The entries of row $k$ of $U$ in the columns up to $c_k$ are at most $x_k \le y_k$, so $e_k > c_k$. If $k = r$, the cell $(r, c_r)$ ends row $r$ of $U$. Then $y_r$ goes to the end of row $r$, and the path of $y$ stops there. If $k < r$ and $y_k$ bumps a letter, this letter is $y_{k+1} = U(k, e_k) = T(k, e_k)$. It is at least $T(k, c_k) = x_{k+1}$, since $e_k > c_k$. So the path of $y$ stops in a row $r' \le r$, and $j' = e_{r'} > c_{r'} \ge c_r = j$ by part 1 of @prop:rskc-insertion.

Part 2. We show for each $k \le r$ that $y_k < x_k$, that $e_k \le c_k$ and that $y_k$ bumps a letter out of row $k$. For $k = 1$, $y_1 < x_1$. Suppose that $y_k < x_k$ with $k \le r$. The entry $U(k, c_k) = x_k$ is greater than $y_k$. So the leftmost entry greater than $y_k$ is in a column $e_k \le c_k$, and $y_k$ bumps the letter $y_{k+1} = U(k, e_k)$. If $k < r$, then $y_{k+1} \le U(k, c_k) = x_k < T(k, c_k) = x_{k+1}$. So the path of $y$ goes through all rows $1, \dots, r$ and bumps a letter out of row $r$. It ends in a row $r' > r$. Its columns decrease weakly, so $j' \le e_r \le c_r = j$.
:::

Part 1 has a consequence that @sec:rskc-rsk needs. Insert a weakly increasing sequence $x_1 \le x_2 \le \dots \le x_m$, one letter after the other. Each new cell lies strictly to the right of the one before it. So no two of the new cells lie in one column, and the new cells form a horizontal strip (@def:ptab-skew-diagram). In the same way, by part 2, a strictly decreasing sequence gives new cells that lie strictly below each other, and these form a vertical strip.

::: check chk:rskc-insertion
1. Insert $2$ into the tableau with the rows $1\,2\,2\,4 \mid 3\,3 \mid 4$. Give the result and the bumping path.
2. Use reverse bumping from the corner $(3, 1)$ of the result of item 1. Which tableau and which letter do you get?
3. Insert $3$ and then $1$ into the tableau with the single row $2\,4$. Check part 2 of @lem:rskc-row-bumping.
:::
