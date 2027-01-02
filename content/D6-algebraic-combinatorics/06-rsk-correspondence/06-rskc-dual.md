---
title: Dual insertion
---

Change one word in the rule of the game. A letter now replaces the leftmost entry of the row that is *at least* as large as the letter, not the leftmost entry that is greater. Then equal letters can no longer stand side by side in a row, and they pile up in a column instead. This dual insertion works on matrices with entries $0$ and $1$, and its count gives the dual Cauchy identity of Chapter 4.

## The dual rule

A *row-strict tableau* of shape $\lambda$ is a filling of the diagram of $\lambda$ with positive integers. They increase strictly along each row and weakly down each column. So $P$ is row-strict if and only if its transpose $P^{\mathsf{T}}$, of shape $\lambda'$, is a semistandard tableau. The *dual row insertion* $T \Leftarrow x$ of a letter $x$ into a row-strict tableau $T$ follows @def:rskc-row-insertion with one change. In step $r$, the letter $x_r$ looks for the leftmost entry of row $r$ that is *at least* $x_r$. If there is none, $x_r$ goes into a new cell at the end of row $r$. Otherwise it takes the place of this entry $T(r, c_r)$, and $x_{r+1} = T(r, c_r)$ goes on to row $r + 1$. Our program does both insertions with the same loop (@sec:rskc-insertion). *Reverse dual bumping* from a corner $(s, d)$ removes the cell and starts with its entry $y_s$. For $r = s - 1, \dots, 1$, the letter $y_{r+1}$ takes the place of the rightmost entry $y_r$ of row $r$ that is *at most* $y_{r+1}$. The output is the new tableau and the letter $y_1$.

Take the row-strict tableau with the rows $1\,2 \mid 1\,3$ and insert $2$. In row $1$ the leftmost entry that is at least $2$ is the $2$ itself. The new $2$ takes its place, and the old $2$ goes to row $2$. There it replaces $3$, and $3$ starts row $3$. So $(1\,2 \mid 1\,3) \Leftarrow 2$ has the rows $1\,2 \mid 1\,2 \mid 3$. The two letters $2$ now stand in one column.

::: lemma lem:rskc-dual-insertion (Dual insertion) {lean="none: Mathlib has no row insertion"}
Let $T$ be a row-strict tableau of shape $\lambda$, and let $x$ be a positive integer.

1. The path of $x$ moves weakly to the left. $T \Leftarrow x$ is a row-strict tableau, its shape is $\lambda$ with one more cell, and the new cell is a corner.
2. Let $c$ be the new cell of $T \Leftarrow x$. The map $(T, x) \mapsto (T \Leftarrow x, c)$ is a bijection onto the pairs of a row-strict tableau with at least one cell and a corner of it. The inverse map is reverse dual bumping.
3. Let $c = (r, j)$ be the new cell of $T \Leftarrow x$, and let $c' = (r', j')$ be the new cell of $(T \Leftarrow x) \Leftarrow y$. If $x < y$, then $j' > j$ and $r' \le r$. If $x \ge y$, then $r' > r$ and $j' \le j$.
:::

::: proof
The proofs of @prop:rskc-insertion and @lem:rskc-row-bumping go through with the following changes in the inequalities. Let $x_1 = x, x_2, \dots$ be the moving letters and $(r, c_r)$ the path, with the new cell $(s, c_s)$. Now $x_{r+1} = T(r, c_r) \ge x_r$.

Part 1. If $T$ has the cell $(r + 1, c_r)$, its entry is at least $T(r, c_r) = x_{r+1}$, since the columns increase weakly. If $T$ does not have this cell, row $r + 1$ has fewer than $c_r$ cells. In both cases $c_{r+1} \le c_r$. The rows stay strict. The entry left of $(r, c_r)$ is less than $x_r$ by the choice of $c_r$. The entries right of it are greater than $T(r, c_r) \ge x_r$. The columns stay weak. Above the cell $(r, c_r)$, the entry is now $x_{r-1} \le x_r$ if $c_{r-1} = c_r$. If $c_{r-1} > c_r$, it is $T(r - 1, c_r) < x_{r-1} \le x_r$. Below $(r, c_r)$, the entry is the old one, at least $x_{r+1} \ge x_r$, or the new one $x_{r+1} \ge x_r$. The new cell is a corner by the argument of @prop:rskc-insertion, which uses only part 1.

Part 2. Reverse dual bumping is defined: if $y_{r+1}$ comes from the cell $(r + 1, d_{r+1})$, then $U(r, d_{r+1}) \le y_{r+1}$. So the rightmost entry of row $r$ that is at most $y_{r+1}$ is in a column $d_r \ge d_{r+1}$. It undoes insertion. Let $U = T \Leftarrow x$ and $r < s$. In row $r$ of $U$, the entries left of $c_r$ are less than $x_r$, and $U(r, c_r) = x_r \le x_{r+1}$. The entries right of $c_r$ are greater than $x_{r+1}$. So the rightmost entry that is at most $x_{r+1}$ is $x_r$ in the cell $(r, c_r)$. Insertion undoes it: let $T'$ and $y_1$ come from $(U, c)$ with the path $(r, d_r)$. In $T'$ the letter $y_{r+1}$ sits in $(r, d_r)$. The entry to its left is less than $y_r \le y_{r+1}$, and the entry to its right is greater than $y_{r+1}$. If $d_{r+1} = d_r$, the entry below is $y_{r+2} \ge y_{r+1}$, or the cell is gone when $r + 1 = s$. If $d_{r+1} < d_r$ and $r + 1 < s$, it is $U(r + 1, d_r) > U(r + 1, d_{r+1}) = y_{r+1}$, if this cell exists. If $r + 1 = s$ and $d_s < d_r$, no cell lies below, since $c$ ends its row. The entry above is $y_r \le y_{r+1}$ if $d_{r-1} = d_r$. If $d_{r-1} > d_r$, it is $U(r - 1, d_r) \le U(r, d_r) = y_r$. So $T'$ is row-strict. Insert $y_1$ into $T'$. In row $r < s$ the entries left of $d_r$ are less than $y_r$, and the entry in column $d_r$ is $y_{r+1} \ge y_r$. So $y_r$ bumps $y_{r+1}$. In row $s$ all entries are less than $y_s$, so $y_s$ goes into the cell $c$.

Part 3. Let $U = T \Leftarrow x$, and let $y_1 = y, y_2, \dots$ and $(k, e_k)$ be the letters and the path of the insertion of $y$ into $U$. In row $k \le r$ of $U$, the entries in the columns $1, \dots, c_k$ are at most $x_k$. Let $x < y$. We show $y_k > x_k$ and $e_k > c_k$ for each row $k \le r$ that the path of $y$ reaches. If $y_k > x_k$, then $e_k > c_k$. For $k = r$ the letter $y_r$ goes to the end of row $r$. For $k < r$ a bumped letter is $y_{k+1} = T(k, e_k) > T(k, c_k) = x_{k+1}$, since row $k$ of $T$ increases strictly. So $r' \le r$ and $j' = e_{r'} > c_{r'} \ge c_r = j$. Let $x \ge y$. We show $y_k \le x_k$, $e_k \le c_k$, and that $y_k$ bumps a letter, for each $k \le r$. If $y_k \le x_k$, then $U(k, c_k) = x_k \ge y_k$, so $e_k \le c_k$. If $k < r$, the bumped letter is $y_{k+1} = U(k, e_k) \le U(k, c_k) = x_k \le x_{k+1}$. So the path of $y$ passes row $r$ and ends in a row $r' > r$, and $j' \le e_r \le c_r = j$ by part 1.
:::

So a strictly increasing sequence of letters makes new cells that lie strictly to the right of each other, and these form a horizontal strip. A weakly decreasing sequence makes new cells that lie strictly below each other, and these form a vertical strip. The two cases of part 3 are those of @lem:rskc-row-bumping, with the case of equal letters moved to the other side. Our test program checked part 3 for all row-strict tableaux with at most $5$ cells and entries at most $4$, and all letters $x, y \le 5$.

## Matrices with entries 0 and 1

Let $A$ be a matrix with entries $0$ and $1$, with finitely many entries $1$. Its two-line array is defined as in @sec:rskc-rsk. Now no column occurs twice, so the bottom entries under equal top entries increase strictly. Insert the bottom line by dual row insertion and record the top line, as in @sec:rskc-rsk. This gives a pair $(P, Q)$.

::: theorem thm:rskc-dual (The dual RSK correspondence) {lean="none: Mathlib has no row insertion"}
Consider the matrices with entries $0$ and $1$ and finitely many entries $1$. The map $A \mapsto (P, Q)$ is a bijection from these matrices to the pairs $(P, Q)$ of the same shape in which $P$ is row-strict and $Q$ is semistandard. The number of entries $j$ in $P$ is the column sum $c_j$ of $A$. The number of entries $i$ in $Q$ is the row sum $r_i$.

This bijection is the **dual RSK correspondence**.
:::

::: proof
We follow the four steps of the proof of @thm:rskc-rsk. @lem:rskc-dual-insertion takes the place of @prop:rskc-insertion and @lem:rskc-row-bumping.

Step 1. $P$ is row-strict by part 1 of @lem:rskc-dual-insertion, and the weights are as stated. The columns with top entry $i$ have strictly increasing bottom entries. By part 3 of the lemma, their new cells lie strictly to the right of each other. So they form a horizontal strip, and $Q$ is semistandard by @lem:ptab-strips.

Step 2. The map $\Phi$ takes the rightmost cell $c$ with the greatest entry $i$ of $Q$. This cell is a corner, as before. Reverse dual bumping from $c$ in $P$ gives $P'$ and a letter $j$, and $\Phi$ splits off the column $(i, j)$.

Step 3. $\Phi$ undoes the last insertion, by part 2 of the lemma and the argument of @thm:rskc-rsk.

Step 4. Let $\Phi(P, Q)$ split off $(i, j)$ with the cell $c$, and let the next step split off $(i', j')$ with the cell $c'$. Then $i' \le i$. If $i' = i$, then $c'$ lies strictly left of $c$ and weakly below it, as in the proof of @thm:rskc-rsk. If $j' \ge j$, part 3 of the lemma puts $c$ strictly below $c'$, which is false. So $j' < j$. Hence the columns come out in lexicographic order, and no column occurs twice. They form the array of a matrix with entries $0$ and $1$, and its pair is $(P, Q)$ by induction on the number of cells.
:::

For the matrix $A$ of @fig:rskc-array, with the rows $1\;0\;1$, $1\;1\;0$ and $0\;1\;1$, all entries are $0$ or $1$. The bottom line $1, 3, 1, 2, 2, 3$ gives the following steps.

1. Insert $1$: $P = 1$, and $Q = 1$.
2. Insert $3$: $P = 1\,3$, and $Q = 1\,1$.
3. Insert $1$: it replaces the $1$ in row $1$, and the old $1$ starts row $2$. So $P = 1\,3 \mid 1$ and $Q = 1\,1 \mid 2$.
4. Insert $2$: it replaces $3$, and $3$ goes to the end of row $2$. So $P = 1\,2 \mid 1\,3$ and $Q = 1\,1 \mid 2\,2$.
5. Insert $2$: it replaces $2$ in row $1$. The old $2$ replaces $3$ in row $2$, and $3$ starts row $3$. So $P = 1\,2 \mid 1\,2 \mid 3$ and $Q = 1\,1 \mid 2\,2 \mid 3$.
6. Insert $3$: it goes to the end of row $1$. So $P = 1\,2\,3 \mid 1\,2 \mid 3$ and $Q = 1\,1\,3 \mid 2\,2 \mid 3$.

The shape is $(3, 2, 1)$, while the RSK correspondence gave the shape $(5, 1)$ for the same matrix. The transpose $P^{\mathsf{T}}$ has the rows $1\,1\,3 \mid 2\,2 \mid 3$, a semistandard tableau. Our test program checked the bijection in both directions. It took all pairs of one shape with at most $5$ cells and entries at most $3$, where $P$ is row-strict and $Q$ is semistandard. It also took $1500$ random matrices with entries $0$ and $1$ of size at most $4 \times 4$.

## The dual Cauchy identity

::: corollary cor:rskc-dual-cauchy (The dual Cauchy identity by counting) {lean="none: Mathlib has no ring of symmetric functions in infinitely many variables"}
In $\mathbb{Z}[\![x, y]\!]$,

$$ \prod_{i, j \ge 1} (1 + x_i y_j) = \sum_\lambda s_\lambda(x) \, s_{\lambda'}(y) . $$
:::

::: proof
Expand each factor as $1 + x_i y_j$. A term of the product picks $a_{ij} \in \{0, 1\}$ for each pair $(i, j)$, with finitely many $a_{ij} = 1$. It is the monomial $x^{r(A)} y^{c(A)}$ of the matrix $A = (a_{ij})$. By @thm:rskc-dual,

$$ \prod_{i, j \ge 1} (1 + x_i y_j) = \sum_A x^{r(A)} y^{c(A)} = \sum_\lambda \Bigl( \sum_Q x^Q \Bigr) \Bigl( \sum_P y^P \Bigr) , $$

where $Q$ runs over the semistandard tableaux and $P$ over the row-strict tableaux of shape $\lambda$. The map $P \mapsto P^{\mathsf{T}}$ is a bijection from the row-strict tableaux of shape $\lambda$ to the semistandard tableaux of shape $\lambda'$, and it keeps the entries. So $\sum_P y^P = s_{\lambda'}(y)$, and $\sum_Q x^Q = s_\lambda(x)$.
:::

This is @eq:schf-dual-cauchy. Chapter 4 derived it from the kernel $\prod (1 + x_i y_j)$ of @thm:hinn-cauchy-kernel and the expansion of $e_\mu$ in Schur functions. Here each side counts the same matrices. For the matrix above, the term $x_1^2 x_2^2 x_3^2 \, y_1^2 y_2^2 y_3^2$ on the left matches the term $x^Q y^P$ of $s_{321}(x) \, s_{321}(y)$. The shape $(3, 2, 1)$ is its own conjugate.

::: check chk:rskc-dual
1. Insert $1, 1, 1$ by dual row insertion into the empty tableau. Then do the same by row insertion, and compare the shapes.
2. Compute the pair $(P, Q)$ of the dual RSK correspondence for the matrix with the rows $1\;1$ and $1\;0$.
3. Check the dual Cauchy identity in the coefficient of $x_1 x_2 y_1 y_2$. Which matrices and which pairs $(P, Q)$ give this coefficient?
:::
